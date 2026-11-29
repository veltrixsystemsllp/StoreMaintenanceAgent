# Agents, tools, and mock data

## The four agents

Agents are defined in `app/crew.py` and run with `Process.sequential`. Each task after the first receives prior task output as context.

| # | Role | Job | Tool |
|---|------|-----|------|
| 1 | Ticket Triage Agent | Classify category, priority, sentiment | none |
| 2 | Order Investigator | Retrieve order/shipment facts | `order_lookup` |
| 3 | Resolution Policy Agent | Decide refund / replace / credit / decline; flag human approval | `policy_lookup` |
| 4 | Customer Response Writer | Write a clear customer email within the decision | none |

## Tools

Defined in `app/tools.py`:

- **`order_lookup(order_id)`** — returns the mock order dict or “not found”.
- **`policy_lookup(query)`** — returns the company policy string (query is ignored; full policy is returned).

## Company policy (summary)

- Returns within **30 days** of delivery for any reason.
- Late delivery **> 5 days**: 10% refund credit or free cancellation.
- Marked delivered but not received: carrier investigation; replacement after 48h.
- Refunds **over $50** require human approval.
- Beyond 30 days: decline politely; offer a **5%** coupon.

## Mock orders

| Order ID | Item | Price | Useful scenario |
|----------|------|-------|-----------------|
| `A-1001` | Wireless Earbuds | $59.99 | Recent delivery; refund over $50 → human approval |
| `A-1002` | Laptop Stand | $34.50 | In transit, delayed 6 days → late credit |
| `A-1003` | Phone Case | $12.00 | Delivered 45 days ago → outside window |
| `A-1004` | Mechanical Keyboard | $89.00 | In-window return; refund needs approval |
| `A-1005` | USB-C Hub | $29.99 | Marked delivered; customer says not received |
| `A-1006` | Running Shoes | $74.50 | In transit, delayed 9 days; high-value late credit |
| `A-1007` | Water Bottle | $18.00 | Normal return within 30 days |
| `A-1008` | 4K Monitor | $249.00 | Damaged on arrival; high-value refund |
| `A-1009` | Desk Lamp | $22.50 | Cancelled; refund pending |
| `A-1010` | Bluetooth Speaker | $45.00 | Delivered 60 days ago → outside window |

## Example tickets

| Order | Ticket | Expected direction |
|-------|--------|--------------------|
| `A-1001` | "My earbuds stopped working after 3 days. I want a refund." | Refund over $50, human approval |
| `A-1002` | "My package is very late!" | 10% credit or free cancellation |
| `A-1003` | "I want to return this phone case." | Decline + 5% coupon |
| `A-1005` | "Tracking says delivered but I never got it." | Investigation / replacement path |
| `A-1008` | "The monitor arrived with a cracked screen." | Replace/refund with approval over $50 |

Actual wording varies by model; decisions should stay within the policy and order facts.
