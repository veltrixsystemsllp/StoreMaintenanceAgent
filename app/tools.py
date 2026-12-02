STORES = {
    "ST-1001": {
        "name": "Tesco Extra Manchester Trafford",
        "region": "North West",
        "format": "Extra",
        "open_hours": "06:00-00:00",
        "facilities_contact": "store.manager.st1001@tesco.example",
        "assets": {
            "RF-01": {"type": "Freezer aisle 3", "criticality": "food_safety", "status": "Fault reported", "last_service_days_ago": 40},
            "HV-02": {"type": "Main HVAC plant", "criticality": "comfort", "status": "Online", "last_service_days_ago": 12},
        },
    },
    "ST-1002": {
        "name": "Tesco Superstore Birmingham New Street",
        "region": "Midlands",
        "format": "Superstore",
        "open_hours": "06:00-23:00",
        "facilities_contact": "store.manager.st1002@tesco.example",
        "assets": {
            "LG-14": {"type": "Car park lighting bank B", "criticality": "safety", "status": "Partial outage", "last_service_days_ago": 90},
            "DR-03": {"type": "Loading bay roller door", "criticality": "operations", "status": "Jammed open", "last_service_days_ago": 5},
        },
    },
    "ST-1003": {
        "name": "Tesco Express London Canary Wharf",
        "region": "London",
        "format": "Express",
        "open_hours": "07:00-22:00",
        "facilities_contact": "store.manager.st1003@tesco.example",
        "assets": {
            "PL-07": {"type": "Staff toilet plumbing", "criticality": "hygiene", "status": "Leak active", "last_service_days_ago": 20},
            "POS-02": {"type": "Self-checkout lane 2", "criticality": "operations", "status": "Offline", "last_service_days_ago": 3},
        },
    },
    "ST-1004": {
        "name": "Tesco Superstore Leeds White Rose",
        "region": "Yorkshire",
        "format": "Superstore",
        "open_hours": "06:00-00:00",
        "facilities_contact": "store.manager.st1004@tesco.example",
        "assets": {
            "FL-09": {"type": "Aisle 12 floor tiles", "criticality": "safety", "status": "Trip hazard", "last_service_days_ago": 180},
            "RF-04": {"type": "Chilled dairy cabinet", "criticality": "food_safety", "status": "Temp alarm 8C", "last_service_days_ago": 15},
        },
    },
    "ST-1005": {
        "name": "Tesco Extra Bristol Cribbs Causeway",
        "region": "South West",
        "format": "Extra",
        "open_hours": "00:00-24:00",
        "facilities_contact": "store.manager.st1005@tesco.example",
        "assets": {
            "FS-01": {"type": "Fire alarm panel", "criticality": "life_safety", "status": "Fault code FA-12", "last_service_days_ago": 7},
            "HV-01": {"type": "Bakery extract fan", "criticality": "operations", "status": "Noisy / vibration", "last_service_days_ago": 60},
        },
    },
    "ST-1006": {
        "name": "Tesco Superstore Glasgow Silverburn",
        "region": "Scotland",
        "format": "Superstore",
        "open_hours": "06:00-00:00",
        "facilities_contact": "store.manager.st1006@tesco.example",
        "assets": {
            "AC-05": {"type": "Cafe AC unit", "criticality": "comfort", "status": "Not cooling", "last_service_days_ago": 25},
            "SH-11": {"type": "Shelving bay endcap", "criticality": "cosmetic", "status": "Damaged panel", "last_service_days_ago": 200},
        },
    },
    "ST-1007": {
        "name": "Tesco Express Cardiff Bay",
        "region": "Wales",
        "format": "Express",
        "open_hours": "07:00-23:00",
        "facilities_contact": "store.manager.st1007@tesco.example",
        "assets": {
            "EL-02": {"type": "Back-of-house electrics", "criticality": "operations", "status": "Intermittent power", "last_service_days_ago": 10},
            "CL-01": {"type": "Customer toilet cleaner dispenser", "criticality": "hygiene", "status": "Empty / broken", "last_service_days_ago": 2},
        },
    },
    "ST-1008": {
        "name": "Tesco Superstore Newcastle Metrocentre",
        "region": "North East",
        "format": "Superstore",
        "open_hours": "06:00-00:00",
        "facilities_contact": "store.manager.st1008@tesco.example",
        "assets": {
            "RF-08": {"type": "Frozen seafood island", "criticality": "food_safety", "status": "Compressor trip", "last_service_days_ago": 8},
            "PK-03": {"type": "Trolley bay canopy", "criticality": "cosmetic", "status": "Loose cladding", "last_service_days_ago": 365},
        },
    },
    "ST-1009": {
        "name": "Tesco Extra Belfast Knocknagoney",
        "region": "Northern Ireland",
        "format": "Extra",
        "open_hours": "06:00-00:00",
        "facilities_contact": "store.manager.st1009@tesco.example",
        "assets": {
            "DR-01": {"type": "Main entrance automatic doors", "criticality": "safety", "status": "Sensor fault", "last_service_days_ago": 14},
            "LG-01": {"type": "Sales floor lighting zone A", "criticality": "operations", "status": "Flickering", "last_service_days_ago": 45},
        },
    },
    "ST-1010": {
        "name": "Tesco Superstore Reading Oracle",
        "region": "South East",
        "format": "Superstore",
        "open_hours": "06:00-23:00",
        "facilities_contact": "store.manager.st1010@tesco.example",
        "assets": {
            "PL-02": {"type": "Roof drainage / gutter", "criticality": "operations", "status": "Blocked, water ingress", "last_service_days_ago": 30},
            "RF-02": {"type": "Produce misting fridge", "criticality": "food_safety", "status": "Online", "last_service_days_ago": 6},
        },
    },
}

POLICY = (
    "Store maintenance dispatch policy: "
    "Life safety (fire, smoke, emergency exits, door entrapment): emergency callout within 2 hours; human approval not required for safety. "
    "Food safety refrigeration / freezer temperature failures: emergency same-day engineer within 4 hours; protect stock; human approval if estimated repair cost over £500. "
    "Customer or colleague safety hazards (trip, leak onto floor, lighting blackout in traffic areas): high priority within 4 hours. "
    "Hygiene failures affecting colleague or customer facilities: high priority within 8 hours. "
    "Operations impacting trade (POS, loading door, intermittent power): medium priority within 24 hours. "
    "Comfort / non-critical HVAC and cosmetic damage: low priority within 72 hours or next planned visit. "
    "Any single job estimated over £2,000 requires facilities manager approval before parts order. "
    "Always log asset ID, store ID, SLA target, and whether stock salvage or temporary closure of a bay is needed."
)


def get_store_facts(store_id: str) -> str:
    """Python-side store lookup (no LLM tool call)."""
    sid = (store_id or "").strip().upper()
    store = STORES.get(sid)
    if not store:
        return f"Store {store_id} not found."
    return str({"store_id": sid, **store})


def get_policy() -> str:
    """Python-side policy lookup (no LLM tool call)."""
    return POLICY
