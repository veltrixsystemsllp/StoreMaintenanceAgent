from crewai.tools import tool

ORDERS = {
    "A-1001": {"item": "Wireless Earbuds", "price": 59.99, "status": "Delivered", "delivered_days_ago": 3, "carrier": "BlueDart", "tracking": "BD123456"},
    "A-1002": {"item": "Laptop Stand", "price": 34.50, "status": "In Transit", "delivered_days_ago": None, "carrier": "Delhivery", "tracking": "DL998877", "delay_days": 6},
    "A-1003": {"item": "Phone Case", "price": 12.00, "status": "Delivered", "delivered_days_ago": 45, "carrier": "EcomExpress", "tracking": "EE554433"},
    "A-1004": {"item": "Mechanical Keyboard", "price": 89.00, "status": "Delivered", "delivered_days_ago": 10, "carrier": "BlueDart", "tracking": "BD778899"},
    "A-1005": {"item": "USB-C Hub", "price": 29.99, "status": "Delivered", "delivered_days_ago": 2, "carrier": "Delhivery", "tracking": "DL112233", "customer_notes": "Marked delivered but customer says not received"},
    "A-1006": {"item": "Running Shoes", "price": 74.50, "status": "In Transit", "delivered_days_ago": None, "carrier": "EcomExpress", "tracking": "EE667788", "delay_days": 9},
    "A-1007": {"item": "Water Bottle", "price": 18.00, "status": "Delivered", "delivered_days_ago": 14, "carrier": "BlueDart", "tracking": "BD445566"},
    "A-1008": {"item": "4K Monitor", "price": 249.00, "status": "Delivered", "delivered_days_ago": 5, "carrier": "Delhivery", "tracking": "DL334455", "condition": "Damaged on arrival"},
    "A-1009": {"item": "Desk Lamp", "price": 22.50, "status": "Cancelled", "delivered_days_ago": None, "carrier": "EcomExpress", "tracking": "EE990011", "refund_status": "Pending"},
    "A-1010": {"item": "Bluetooth Speaker", "price": 45.00, "status": "Delivered", "delivered_days_ago": 60, "carrier": "BlueDart", "tracking": "BD556677"},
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
