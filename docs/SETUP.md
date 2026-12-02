# Setup and runbook

## Prerequisites

- Python **3.10–3.13** (3.12 recommended)
- A Groq API key from https://console.groq.com/keys
- Optional: Gmail account + App Password for email
- Optional: Docker Desktop

## Local setup

```bash
cd crewai-fde-agent
python -m venv .venv
```

Activate:

```bash
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

Install dependencies (includes LiteLLM via `crewai[litellm]`):

```bash
pip install -r requirements.txt
```

## Environment

Copy the example file and edit:

```bash
cp .env.example .env
```

| Variable | Required | Purpose |
|----------|----------|---------|
| `GROQ_API_KEY` | yes | Groq API key (`gsk_...`) |
| `MODEL` | no | Default `groq/qwen/qwen3.8-27b` |
| `DATABASE_URL` | no | Default SQLite under `data/store_maintenance.db` |
| `SMTP_USER` | for email | From address |
| `SMTP_PASSWORD` | for email | App password (no spaces) |
| `SMTP_HOST` | no | Default `smtp.gmail.com` |
| `SMTP_PORT` | no | Default `587` |
| `TWILIO_ACCOUNT_SID` | for WhatsApp | Twilio Account SID |
| `TWILIO_AUTH_TOKEN` | for WhatsApp | Twilio Auth Token |
| `TWILIO_WHATSAPP_FROM` | no | Default sandbox `whatsapp:+14155238886` |

Rules: no quotes around values, no spaces around `=`. Restart uvicorn after changing `.env`.

## Run

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

- UI: http://127.0.0.1:8001  
- Health: http://127.0.0.1:8001/health  
- OpenAPI: http://127.0.0.1:8001/docs  

## Docker

```bash
docker build -t crewai-agent .
docker run --rm -p 8000:8000 --env-file .env crewai-agent
```

Open http://localhost:8000. Secrets are passed at runtime; `.env` is not copied into the image.

## Jupyter (crew only)

```python
import sys
sys.path.append(r"/path/to/StoreMaintenanceAgent")
from dotenv import load_dotenv
load_dotenv(r"/path/to/StoreMaintenanceAgent/.env")
from app.crew import run_ticket
print(run_ticket("ST-1001", "Freezer aisle 3 (RF-01) is warming up."))
```

## Common failures

| Symptom | Fix |
|---------|-----|
| `Unable to initialize LLM` / Groq model | Ensure `crewai[litellm]` is installed and restart |
| Invalid API key | Check `GROQ_API_KEY`, restart server |
| SMTP auth rejected | Use a Gmail App Password, not the account password |
| WhatsApp failed / Twilio auth | Set `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`; join Twilio WhatsApp sandbox first |
| Port 8000 in use | Stop the other process or use another host port with Docker `-p 8080:8000` |
| Python too new (3.14+) | Use 3.10–3.13 |

## Smoke test

```bash
curl http://127.0.0.1:8001/health
curl -X POST http://127.0.0.1:8001/triage ^
  -H "Content-Type: application/json" ^
  -d "{\"store_id\":\"ST-1001\",\"ticket\":\"Freezer aisle 3 (RF-01) is warming up.\"}"
```

On macOS/Linux use `\` line continuations instead of `^`.
