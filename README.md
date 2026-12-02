# Store Maintenance Agent

A multi-agent AI app for **store maintenance tickets**. A store raises a facilities issue; four CrewAI agents classify it, look up store/asset facts, apply maintenance SLA policy, and write a reply to the store manager. Served by FastAPI with a web UI and optional email.

**Flow:** Web UI → FastAPI → 4 agents (Groq via LiteLLM) → result → optional email via SMTP

## Documentation

| Doc | Description |
|-----|-------------|
| [docs/SETUP.md](docs/SETUP.md) | Install, `.env`, run, Docker, troubleshooting |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | System design and module map |
| [docs/API.md](docs/API.md) | HTTP endpoints |
| [docs/AGENTS.md](docs/AGENTS.md) | Agents, tools, mock stores, policy |

## The 4 agents

| # | Agent | Job | Tool |
|---|---|---|---|
| 1 | Maintenance Ticket Triage | Classify category, priority, safety flags | none |
| 2 | Store Asset Investigator | Get store and asset register facts | `store_lookup`, `asset_lookup` |
| 3 | Maintenance Policy Agent | Decide SLA / dispatch / approval per policy | `policy_lookup` |
| 4 | Store Response Writer | Write the store-manager reply | none |

They run sequentially; each agent receives earlier output as context.

Store and asset data are **mock data** in `app/tools.py` (stores `ST-1001`–`ST-1010`).

## Prerequisites

- Python 3.10–3.13
- Groq API key
- Optional: Gmail App Password for email

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# set GROQ_API_KEY in .env
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Open **http://127.0.0.1:8001**

### Test cases

| Store | Ticket example | Expected direction |
|---|---|---|
| `ST-1001` | "Freezer aisle 3 (RF-01) is warming up" | Food-safety emergency, ~4h engineer |
| `ST-1004` | "Chilled dairy cabinet RF-04 temp alarm 8C" | Food-safety emergency + stock protection |
| `ST-1005` | "Fire alarm panel FA-12 fault" | Life-safety emergency within 2h |
| `ST-1002` | "Car park lighting bank B is out" | Safety / high priority |
| `ST-1006` | "Shelving endcap panel damaged" | Low / cosmetic, 72h or planned visit |

## License

MIT — see [LICENSE](LICENSE).
