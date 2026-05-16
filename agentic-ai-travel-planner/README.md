# Agentic AI Travel Planner

## Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Rename:
`.env.example` → `.env`

Add your OpenAI API key.

Run backend:

```bash
uvicorn main:app --reload
```

Backend runs on:
http://localhost:8000

---

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on:
http://localhost:5173