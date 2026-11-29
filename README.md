# CrewAI Order Ticket Resolution Agent

A multi-agent AI app. A customer ticket about an order goes in; four CrewAI agents work together to classify it, check the order, apply company policy, and write a reply. It is served by FastAPI, has a web UI, and can email the result.

**Flow:** Web UI -> FastAPI -> 4 agents (Groq via LiteLLM) -> result -> optional email via SMTP

## Documentation

| Doc | Description |
|-----|-------------|
| [docs/SETUP.md](docs/SETUP.md) | Install, `.env`, run, Docker, troubleshooting |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | System design and module map |
| [docs/API.md](docs/API.md) | HTTP endpoints |
| [docs/AGENTS.md](docs/AGENTS.md) | Agents, tools, mock orders, policy |
| [CHANGELOG.md](CHANGELOG.md) | Release notes |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute |
| [SECURITY.md](SECURITY.md) | Vulnerability reporting |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community standards |

## The 4 agents

| # | Agent | Job | Tool |
|---|---|---|---|
| 1 | Ticket Triage Agent | Classify category, priority, sentiment | none |
| 2 | Order Investigator | Get real order and shipment facts | `order_lookup` |
| 3 | Resolution Policy Agent | Decide refund / replace / credit / decline per policy | `policy_lookup` |
| 4 | Customer Response Writer | Write the customer email | none |

They run sequentially; each agent receives the earlier agents' output as context.

Order and policy data are **mock data** in `app/tools.py` (orders `A-1001`–`A-1010`).

## Project structure

```
crewai-fde-agent/
  app/
    crew.py      # the 4 agents, tasks and crew
    tools.py     # mock orders and policy tools
    llm.py       # Groq model setup (CrewAI + LiteLLM)
    emailer.py   # SMTP email sender
    main.py      # FastAPI app (UI, /triage, /health)
  docs/          # architecture, API, setup, agents
  index.html     # web UI
  requirements.txt
  .env.example   # template for secrets (copy to .env)
  .env           # your secrets (you create this, never share it)
```

## Prerequisites

- Python 3.10 - 3.13 (check with `python --version`)
- A free Groq API key
- A Gmail account (only needed for the email feature)

---

## Step 1: Get a Groq API key

1. Go to https://console.groq.com/keys and sign in.
2. Click **Create API Key**, give it a name, and copy it. It starts with `gsk_`.

## Step 2: Set up the project

Open a terminal (PowerShell or Command Prompt) in the project folder:

```
cd crewai-fde-agent
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate`.

`requirements.txt` installs `crewai[litellm]` so Groq model IDs work with current CrewAI.

## Step 3: Create the `.env` file

Copy the example and edit:

```
copy .env.example .env
```

On macOS/Linux: `cp .env.example .env`.

Minimum contents:

```
GROQ_API_KEY=gsk_your_key_here
MODEL=groq/qwen/qwen3-32b
```

Rules: no quotes, no spaces around `=`. Save the file.

## Step 4: Run the app

```
python -m uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000** in your browser.

If you see `Uvicorn running on http://127.0.0.1:8000`, it works. (A 404 means you opened the wrong address; use the one above.)

## Step 5: Try it

1. Choose an **Order ID** and type a ticket.
2. Click **Resolve ticket** and wait 30 - 60 seconds. Four agents run one after another.
3. The result appears below the button.

### Test cases

| Order ID | Ticket example | Expected outcome |
|---|---|---|
| `A-1001` | "My earbuds stopped working after 3 days. I want a refund." | Refund over $50, **human approval required** |
| `A-1002` | "My package is very late!" | Delayed more than 5 days: 10% credit or free cancellation |
| `A-1003` | "I want to return this phone case." | 45 days, outside the 30-day window: declined, 5% coupon |
| `A-1005` | "Tracking says delivered but I never got it." | Carrier investigation / replacement path |
| `A-1008` | "The monitor arrived cracked." | High-value damage; refund likely needs human approval |

See [docs/AGENTS.md](docs/AGENTS.md) for the full mock catalog (`A-1001`–`A-1010`).

Interactive API docs are at **http://127.0.0.1:8000/docs**.

---

## Step 6 (optional): Email the result to yourself

### 6a. Create a Gmail App Password

SMTP is the standard way programs send email. Your app logs into Gmail's mail server and sends the message. Google blocks normal passwords for apps, so you need an **App Password**.

1. Open https://myaccount.google.com and sign in.
2. Click **Security**.
3. Turn on **2-Step Verification** and finish the phone verification.
4. Open https://myaccount.google.com/apppasswords (or search "App passwords" in the account search bar).
5. Enter an app name such as `crewai-agent` and click **Create**.
6. Copy the 16-character code (for example `abcd efgh ijkl mnop`). It is shown **only once**.

### 6b. Add it to `.env`

Add two lines (remove the spaces from the password):

```
SMTP_USER=yourname@gmail.com
SMTP_PASSWORD=abcdefghijklmnop
```

- `SMTP_USER`: the Gmail address the email is sent **from**.
- `SMTP_PASSWORD`: the App Password, **not** your normal Gmail password.

### 6c. Restart and test

1. Stop the server with `Ctrl+C`, then start it again (the `.env` file is read only at startup):
   ```
   python -m uvicorn app.main:app --reload
   ```
2. In the UI, type your email in **Send result to email** and click **Resolve ticket**.
3. The page shows `Email sent to ...`. Check your inbox (and Spam).

---

## API usage

`POST /triage`

```json
{
  "order_id": "A-1002",
  "ticket": "My package is very late",
  "email": "you@example.com"
}
```

`email` is optional. Response:

```json
{"result": "...agent output...", "email_status": "Email sent to you@example.com"}
```

Full reference: [docs/API.md](docs/API.md).

## Run the crew in a Jupyter notebook (no FastAPI)

```python
import sys; sys.path.append(r"C:\path\to\crewai-fde-agent")
from dotenv import load_dotenv; load_dotenv(r"C:\path\to\crewai-fde-agent\.env")
from app.crew import run_ticket
print(run_ticket("A-1001", "My earbuds stopped working after 3 days. I want a refund."))
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `404 Not Found` at `/` | Use `http://127.0.0.1:8000` and make sure you are on the latest code. |
| `Unable to initialize LLM` / Groq | Install with `pip install -r requirements.txt` (`crewai[litellm]`), then restart. |
| `Invalid API Key` | Check `GROQ_API_KEY` in `.env` (starts with `gsk_`, no quotes), then restart the server. |
| `.env` changes ignored | Restart uvicorn. It reads `.env` only at startup. |
| `.env` not found | Copy `.env.example` to `.env`. Check that Windows did not save it as `.env.txt`. |
| `Username and Password not accepted` | Use the 16-character App Password with no spaces, not your Gmail password. |
| No "App passwords" option | Turn on 2-Step Verification first. |
| `SMTP_USER and SMTP_PASSWORD must be set` | Add both lines to `.env` and restart. |
| Email in Spam | Mark it "Not spam"; this is common for new senders. |
| `pip install` fails | Use Python 3.10 - 3.13 and an activated virtual environment. |
| First request is slow | Normal: 4 agents run in sequence (30 - 60 s). |

## Security

- Never share or commit `.env`. It is listed in `.gitignore`.
- If a key leaks, revoke it and create a new one.
- See [SECURITY.md](SECURITY.md) for reporting vulnerabilities.

## Run with Docker

### Install Docker

Install **Docker Desktop** from https://www.docker.com/products/docker-desktop, start it, and check with `docker --version`.

### Build the image

From the project folder:

```
docker build -t crewai-agent .
```

### Run the container

Secrets are passed at run time from your `.env`; they are **not** baked into the image (`.dockerignore` excludes `.env`).

```
docker run --rm -p 8000:8000 --env-file .env crewai-agent
```

Open **http://localhost:8000**. Stop with `Ctrl+C`.

Docker troubleshooting:

| Problem | Fix |
|---|---|
| `docker` not recognized | Install Docker Desktop and reopen the terminal. |
| `Cannot connect to the Docker daemon` | Start Docker Desktop and wait until it says running. |
| Port 8000 already in use | Stop the local uvicorn, or use `-p 8080:8000` and open port 8080. |
| Invalid API key / email fails | Check `.env`: no quotes around values. `--env-file` keeps quotes literally. |
| Build is slow the first time | Normal: CrewAI has many dependencies. |

## License

MIT — see [LICENSE](LICENSE).

## Next steps

- Deploy to Azure Container Apps (store secrets as app secrets, not in the image).
