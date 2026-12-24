# 🤖 RAG Chatbot with Human-Feedback Learning

**Developed by Likhitha Bollu**

A **Retrieval-Augmented Generation (RAG)** chatbot that answers questions about a PDF and cites the page each answer came from. It has a **human-in-the-loop feedback memory**: when an answer misses something, you tell it what to change, it regenerates the answer, and it reuses that instruction for the same or similar questions later.

The sample document is India's Union Budget 2026-27 speech (`budget_speech.pdf`, 65 pages). Point `PDF_PATH` at any other PDF to use your own.

---

## 🚀 Features

* **RAG pipeline:** the PDF is split into overlapping chunks, stored in **ChromaDB**, and the top matches are passed to **Google Gemini** with their page numbers.
* **Page citations:** every answer is grounded in the retrieved pages.
* **Feedback memory:** corrections are saved to `data/feedback_history.json` and matched to new questions by exact and fuzzy word overlap, so the bot follows your earlier instruction without being told again.
* **Table formatting:** list and comparison questions are answered as Markdown tables.
* **Two interfaces:** a Streamlit web app for chatting and teaching, and a small CLI for building the index.

---

## 🛠️ Setup

Requires Python 3.10+ and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/Likhitha733/Chatbot_RL_RAG.git
cd Chatbot_RL_RAG
pip install -r requirements.txt
cp .env.example .env   # then put your GOOGLE_API_KEY in .env
```

`.env` settings:

| Variable | Default | Purpose |
|---|---|---|
| `GOOGLE_API_KEY` | (required) | Gemini API key |
| `MODEL_NAME` | `gemini-3.8-flash` | Gemini model to use |
| `PDF_PATH` | `./budget_speech.pdf` | The document to answer questions about |

---

## ⚡ Run

Build the vector index once (and again whenever you change the PDF):

```bash
python main.py --init
```

Start the chat app:

```bash
python -m streamlit run app.py
```

It opens at `http://localhost:8501`. The sidebar also has a **Re-Index Database** button.

---

## 🧠 Teaching the bot

1. Ask a question, for example *"List the major announcements for agriculture."*
2. If the answer is right, click **✅ Perfect**.
3. If not, open **🛠️ Teach & Improve**, write what to change (for example *"Show this as a table with the scheme name and the amount"*), and click **Teach & Regenerate**.
4. The answer is regenerated with your instruction, and the instruction is saved. The sidebar's **Feedback Memory** shows every rule learned so far.

This is prompt-level learning from human feedback: the model itself is not retrained.

---

## 📂 Project Structure

| File | Role |
|---|---|
| `app.py` | Streamlit chat UI and feedback panel |
| `main.py` | CLI: `--init` builds the index |
| `rag_engine.py` | Chunking, retrieval and Gemini prompting |
| `vector_store.py` | ChromaDB storage and search |
| `feedback_manager.py` | Saves corrections and matches them to new questions |
| `table_parser.py` | Helpers for table-style answers |
| `config.py` | Settings read from `.env` |

---

## 📝 License

MIT. See [LICENSE](LICENSE).
