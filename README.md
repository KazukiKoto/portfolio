# Portfolio Backend

FastAPI backend for personal portfolio.

## Routes

- `/projects` → GET list of projects
- `/contact` → POST contact form (supports optional reCAPTCHA)

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
