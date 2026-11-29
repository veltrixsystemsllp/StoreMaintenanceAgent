# API Reference

Base URL (local): `http://127.0.0.1:8000`

Interactive OpenAPI UI: `http://127.0.0.1:8000/docs`

## `GET /`

Serves the web UI (`index.html`). Not included in the OpenAPI schema.

**Response:** `text/html`

## `GET /health`

Liveness check.

**Response `200`**

```json
{"status": "ok"}
```

## `POST /triage`

Runs the four-agent crew for an order ticket. Optionally emails the result.

### Request body

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `order_id` | string | yes | Mock order ID (e.g. `A-1001`) |
| `ticket` | string | yes | Customer message |
| `email` | string or null | no | If set, send the agent result to this address |

Example:

```json
{
  "order_id": "A-1002",
  "ticket": "My package is very late",
  "email": "you@example.com"
}
```

### Response `200`

```json
{
  "result": "...agent-written customer email / resolution text...",
  "email_status": "Email sent to you@example.com"
}
```

| Field | Description |
|-------|-------------|
| `result` | String output from the crew |
| `email_status` | `null` if no email requested; success or failure message if requested |

### Errors

| Status | When |
|--------|------|
| `422` | Invalid body (Pydantic validation) |
| `500` | Crew/LLM failure; `detail` contains the error string |

Email failures do **not** fail the HTTP request; they appear in `email_status` (e.g. `Email failed: ...`).

### Notes

- First request can take 30–60 seconds while four agents run.
- SMTP must be configured in the environment for successful email delivery; see [SETUP.md](SETUP.md).
