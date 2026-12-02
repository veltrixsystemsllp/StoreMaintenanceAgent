# Agents, tools, and mock data

## The four agents

Agents are defined in `app/crew.py` and run with `Process.sequential`.

| # | Role | Job | Tool |
|---|------|-----|------|
| 1 | Maintenance Ticket Triage Agent | Classify category, priority, urgency, safety flags | none |
| 2 | Store Asset Investigator | Summarize store/asset facts | none (facts injected in Python) |
| 3 | Maintenance Policy Agent | Decide SLA, dispatch, temporary controls, approval | none (policy injected in Python) |
| 4 | Store Response Writer | Write store-manager reply | none |

## Data helpers

Defined in `app/tools.py` (looked up in Python before the crew runs — no LLM tool calls):

- **`get_store_facts(store_id)`** — store profile and assets
- **`get_policy()`** — full maintenance dispatch / SLA policy

## Policy (summary)

- Life safety → emergency within **2 hours**
- Food-safety refrigeration → emergency within **4 hours**; approval if repair over **£500**
- Safety hazards / hygiene → high priority (**4–8 hours**)
- Trade operations impact → medium (**24 hours**)
- Comfort / cosmetic → low (**72 hours** or planned visit)
- Jobs over **£2,000** need facilities manager approval

## Mock stores

| Store ID | Name | Useful scenarios |
|----------|------|------------------|
| `ST-1001` | Manchester Trafford Extra | Freezer RF-01 fault |
| `ST-1002` | Birmingham New Street | Car park lights, loading door |
| `ST-1003` | Canary Wharf Express | Plumbing leak, POS offline |
| `ST-1004` | Leeds White Rose | Trip hazard, dairy temp alarm |
| `ST-1005` | Bristol Cribbs Extra | Fire panel fault |
| `ST-1006` | Glasgow Silverburn | Cafe AC, cosmetic shelving |
| `ST-1007` | Cardiff Bay Express | Electrics, hygiene dispenser |
| `ST-1008` | Newcastle Metrocentre | Frozen island compressor |
| `ST-1009` | Belfast Knocknagoney | Entrance doors, lighting |
| `ST-1010` | Reading Oracle | Roof water ingress |
