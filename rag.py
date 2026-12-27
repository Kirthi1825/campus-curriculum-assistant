"""On-device question answering over one PDF, with page citations."""
import math, re, sys
from collections import Counter
import requests
from pypdf import PdfReader

SERVER = "http://localhost:8080"   # llama.cpp's llama-server
MODEL = "Qwen2.5 Instruct (GGUF, under 4B parameters)"
PDF = "document.pdf"
NOT_FOUND = "Not found in the document."
SETTINGS = {"before": (180, 40, 4), "after": (90, 20, 8)}   # chunk words, overlap, chunks used


def post(path, payload):
    r = requests.post(SERVER + path, json=payload, timeout=600)
    r.raise_for_status()
    return r.json()


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def load_chunks(pdf=PDF, size=180, overlap=40):
    """Split each page into overlapping word chunks, remembering the page number."""
    chunks = []
    for page_no, page in enumerate(PdfReader(pdf).pages, start=1):
        words = (page.extract_text() or "").split()
        for i in range(0, len(words), size - overlap):
            chunks.append({"page": page_no, "text": " ".join(words[i:i + size])})
            if i + size >= len(words):
                break
    if not chunks:
        sys.exit("No text found. The PDF may be scanned images; use a text PDF.")
    return chunks


class Assistant:
    def __init__(self, pdf=PDF, setting="after"):
        size, overlap, self.top_k = SETTINGS[setting]
        self.chunks = load_chunks(pdf, size, overlap)
        self.tf = [Counter(tokens(c["text"])) for c in self.chunks]
        self.avg_len = sum(sum(t.values()) for t in self.tf) / len(self.tf)
        self.df = Counter(w for t in self.tf for w in t)

    def _bm25(self, question):
        n, scores = len(self.chunks), []
        for t in self.tf:
            length, s = sum(t.values()), 0.0
            for w in set(tokens(question)):
                if w in t:
                    idf = math.log(1 + (n - self.df[w] + 0.5) / (self.df[w] + 0.5))
                    s += idf * t[w] * 2.5 / (t[w] + 1.5 * (0.25 + 0.75 * length / self.avg_len))
            scores.append(s)
        return scores

    def retrieve(self, question):
        scores = self._bm25(question)
        best = sorted(range(len(scores)), key=lambda i: -scores[i])[:self.top_k]
        return [self.chunks[i] for i in best]

    def ask(self, question):
        passages = self.retrieve(question)
        context = "\n\n".join(f"[Page {p['page']}] {p['text']}" for p in passages)
        system = ("Answer using ONLY the passages given. Be short and exact. "
                  "End with the page you used, like (Page 12). "
                  f"If the passages do not contain the answer, reply exactly: {NOT_FOUND}")
        reply = post("/v1/chat/completions", {
            "temperature": 0, "max_tokens": 250,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": f"Passages:\n{context}\n\nQuestion: {question}"},
            ],
        })
        return reply["choices"][0]["message"]["content"].strip(), passages


if __name__ == "__main__":
    bot = Assistant()
    while True:
        q = input("\nQuestion (blank to quit): ").strip()
        if not q:
            break
        answer, passages = bot.ask(q)
        print("\n" + answer)
        print("Passages used: pages", [p["page"] for p in passages])
