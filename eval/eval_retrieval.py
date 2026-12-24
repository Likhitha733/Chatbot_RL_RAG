"""Checks whether retrieval finds the right page of the budget speech for known questions.

Needs no API key: it only builds the vector index and searches it.
Run from the repo root: python eval/eval_retrieval.py
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

from config import Config  # noqa: E402

Config.CHROMA_PATH = tempfile.mkdtemp()

from rag_engine import RAGEngine  # noqa: E402


def norm(t):
    return re.sub(r"\s+", " ", t).lower()


def main():
    questions = json.loads((ROOT / "eval" / "retrieval_questions.json").read_text())
    engine = RAGEngine()
    engine.initialize_database(Config.PDF_PATH, force=True)
    for k in (5, Config.TOP_K_RESULTS):
        page_hits = phrase_hits = 0
        for q in questions:
            chunks = engine.vector_store.search(q["question"], top_k=k)
            pages = {c["page"] for c in chunks}
            text = norm(" ".join(c["text"] for c in chunks))
            page_ok = q["page"] in pages
            phrase_ok = norm(q["phrase"]) in text
            page_hits += page_ok
            phrase_hits += phrase_ok
            if k == 5:
                mark = "ok " if phrase_ok else "MISS"
                print(f"{mark} p{q['page']:>2} {q['question']}")
        n = len(questions)
        print(f"top-{k}: right page {page_hits}/{n}, answer text found {phrase_hits}/{n}")


if __name__ == "__main__":
    main()
