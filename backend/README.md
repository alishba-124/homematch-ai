# HomeMatch AI — Backend

FastAPI backend for HomeMatch AI. See the [project root README](../README.md)
for full setup instructions, and [`../docs`](../docs) for API and architecture
docs.

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
cp .env.example .env          # optionally add OPENAI_API_KEY
python -m app.seed
uvicorn app.main:app --reload --port 8000
```

Interactive API docs: `http://localhost:8000/docs`
