"""python evaluate.py run before | run after | report"""
import csv, sys, time, threading
import psutil
from rag import Assistant

peak_mb = 0


def watch_memory(stop):
    global peak_mb
    while not stop.is_set():
        total = psutil.Process().memory_info().rss
        for p in psutil.process_iter(["name", "memory_info"]):
            name = (p.info["name"] or "").lower()
            if "llama" in name and p.info["memory_info"]:
                total += p.info["memory_info"].rss
        peak_mb = max(peak_mb, total / 1024 ** 2)
        time.sleep(0.5)


def run(setting):
    with open("questions.csv", encoding="utf-8-sig") as f:
        questions = [q for q in csv.DictReader(f) if q["question"].strip()]
    bot = Assistant(setting=setting)
    bot.ask("What is this document about?")          # warm-up, not timed
    stop = threading.Event()
    watcher = threading.Thread(target=watch_memory, args=(stop,))
    watcher.start()
    rows = []
    for q in questions:
        start = time.time()
        answer, passages = bot.ask(q["question"])
        rows.append({**q, "answer": answer,
                     "pages_retrieved": " ".join(str(p["page"]) for p in passages),
                     "seconds": round(time.time() - start, 1),
                     "correct_1_or_0": "", "made_up_1_or_0": ""})
        print(f"{len(rows)}/{len(questions)} done")
    stop.set()
    watcher.join()
    for r in rows:
        r["peak_memory_mb"] = round(peak_mb)
    with open(f"results_{setting}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print(f"Saved results_{setting}.csv. Now fill in the two score columns.")


def report():
    print("| Run | Accuracy | Avg time (s) | Peak memory (MB) | Made up |")
    print("|---|---|---|---|---|")
    for setting in ("before", "after"):
        with open(f"results_{setting}.csv", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        if any(r["correct_1_or_0"] not in ("0", "1") or r["made_up_1_or_0"] not in ("0", "1")
               for r in rows):
            sys.exit(f"Fill every score cell in results_{setting}.csv with 1 or 0 first.")
        n = len(rows)
        correct = sum(int(r["correct_1_or_0"]) for r in rows)
        made_up = sum(int(r["made_up_1_or_0"]) for r in rows)
        avg = sum(float(r["seconds"]) for r in rows) / n
        print(f"| {setting} | {correct}/{n} | {avg:.1f} | {rows[0]['peak_memory_mb']} | {made_up}/{n} |")


if __name__ == "__main__":
    if sys.argv[1:] == ["report"]:
        report()
    elif len(sys.argv) == 3 and sys.argv[1] == "run" and sys.argv[2] in ("before", "after"):
        run(sys.argv[2])
    else:
        sys.exit(__doc__)
