# API Reference

Base URL (local): `http://127.0.0.1:8001`

Interactive OpenAPI UI: `http://127.0.0.1:8001/docs`

## `GET /health`

```json
{"status": "ok", "database": "up"}
```

## `GET /stores`

Lists seeded stores and assets.

## `GET /stores/{store_id}`

Returns one store. `404` if missing.

## `POST /triage`

Validated request body (`TicketCreate`):

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| `store_id` | string | yes | `ST-####` |
| `ticket` | string | yes | 5–4000 chars |
| `email` | email or null | no | valid email |
| `whatsapp` | string or null | no | `+` and 10–15 digits |

Example:

```json
{
  "store_id": "ST-1001",
  "ticket": "Freezer aisle 3 (RF-01) is warming up and alarms are sounding.",
  "email": "you@example.com",
  "whatsapp": "+919876543210"
}
```

Response:

```json
{
  "ticket_id": 1,
  "store_id": "ST-1001",
  "status": "completed",
  "result": "...",
  "email_status": null,
  "whatsapp_status": null
}
```

## `GET /tickets`

Recent persisted tickets.

## `GET /tickets/{ticket_id}`

One ticket by id.
