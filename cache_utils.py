# cache_utils.py
import json
import os

def cache_orders(orders):
    """Save API results locally to avoid refetching."""
    os.makedirs("cache", exist_ok=True)
    with open("cache/orders.json", "w") as f:
        json.dump(orders, f, indent=2)

def load_cached_orders():
    """Load cached order data if it exists."""
    if os.path.exists("cache/orders.json"):
        with open("cache/orders.json") as f:
            return json.load(f)
    return []

