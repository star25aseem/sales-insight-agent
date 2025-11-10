# analytics.py
from datetime import datetime, timedelta
from collections import defaultdict

def total_revenue(orders):
    return sum(order.get("total", 0) for order in orders) / 100

def average_order_value(orders):
    totals = [order.get("total", 0) for order in orders]
    return (sum(totals) / len(totals)) / 100 if totals else 0

def best_selling_items(orders, top_n=5):
    sales = defaultdict(int)
    for order in orders:
        for item in order.get("lineItems", []):
            sales[item["name"]] += item["price"]
    ranked = sorted(sales.items(), key=lambda x: x[1], reverse=True)
    return [(name, round(price/100, 2)) for name, price in ranked[:top_n]]

def orders_in_date_range(orders, start, end):
    filtered = []
    for order in orders:
        created = datetime.fromisoformat(order["createdTime"])
        if start <= created <= end:
            filtered.append(order)
    return filtered

