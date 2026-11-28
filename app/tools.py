from crewai.tools import tool

ORDERS = {
    "A-1001": {"item": "Wireless Earbuds", "price": 59.99, "status": "Delivered", "delivered_days_ago": 3, "carrier": "BlueDart", "tracking": "BD123456"},
    "A-1002": {"item": "Laptop Stand", "price": 34.50, "status": "In Transit", "delivered_days_ago": None, "carrier": "Delhivery", "tracking": "DL998877", "delay_days": 6},
    "A-1003": {"item": "Phone Case", "price": 12.00, "status": "Delivered", "delivered_days_ago": 45, "carrier": "EcomExpress", "tracking": "EE554433"},
}

POLICY = (
    "Returns: allowed within 30 days of delivery for any reason. "
    "Late delivery: if delayed more than 5 days, offer a 10% refund credit or free cancellation. "
    "Not received but marked Delivered: open a carrier investigation and offer replacement after 48h. "
    "Refunds over $50 require human approval. Beyond 30 days: decline politely, offer a 5% coupon."
)


@tool("Order Lookup")
def order_lookup(order_id: str) -> str:
    """Look up an order by ID (e.g. A-1001) and return its status, item, price and tracking."""
    order = ORDERS.get(order_id.strip().upper())
    return str(order) if order else f"Order {order_id} not found."


@tool("Policy Lookup")
def policy_lookup(query: str) -> str:
    """Return the company returns, refund and delivery policy."""
    return POLICY
