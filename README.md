# Campus Curriculum Assistant (on-device)

Question answering over one PDF, running fully on a laptop, with page citations.
No paid API and no cloud model.

## Run it
1. Install Python 3.10+
2. Download the Windows CPU x64 zip from https://github.com/ggml-org/llama.cpp/releases and unzip it
3. Download a Qwen2.5 Instruct GGUF file (Q4_K_M) from Hugging Face, e.g.
   https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF, and save it as `model.gguf`
4. Start the model in its own terminal:
   `llama-server.exe -m path\to\model.gguf -c 4096 --port 8080`
5. `pip install -r requirements.txt`
6. Put your PDF in this folder as `document.pdf`
7. `python -m streamlit run app.py`

## Measure it
    python evaluate.py run before    # 180-word chunks, top 4
    python evaluate.py run after     # 90-word chunks, top 8 (same context size)
    python evaluate.py report        # after scoring the two results files

The one change tested is chunk size. Retrieval is BM25 keyword search.

## Test machine
Intel Core i7-1165G7, 16 GB RAM, integrated graphics

## Document used
AICTE Model Curriculum, B.Tech CSE (AI & Data Science):
https://www.aicte.gov.in/sites/default/files/CS%20(AIDS).pdf
Save it in this folder as document.pdf
