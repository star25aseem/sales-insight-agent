import os
from dotenv import load_dotenv
import requests
import json
from llm import ask_llm
from cache_utils import cache_orders, load_cached_orders
from analytics import total_revenue, average_order_value, best_selling_items

load_dotenv()  # Load environment variables

API_URL = "https://sandbox.mkonnekt.net/ch-portal/api/v1/orders/recent"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

print("✅ Environment loaded. API key found:", bool(OPENAI_API_KEY))

def fetch_orders():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()  # raises error if not 200
        data = response.json()

        # Handle both dict or list responses safely
        if isinstance(data, dict):
            orders = data.get("orders", data)  # if no key, assume dict itself is the data
        elif isinstance(data, list):
            orders = data
        else:
            print("⚠️ Unexpected API format:", type(data))
            orders = []

        return orders

    except requests.exceptions.RequestException as e:
        print("❌ Failed to fetch orders:", e)
        return []
def summarize_orders(orders, limit=5):
    """Builds a short textual summary of sales for the LLM."""
    summary = []
    for order in orders[:limit]:
        for item in order.get("lineItems", []):
            summary.append(f"{item['name']} - ${item['price']/100:.2f}")
    return "\n".join(summary)

#if __name__ == "__main__":
#    orders = fetch_orders()
#    if not orders:
#        exit()
#
#    summary = summarize_orders(orders)
#    print("✅ Orders summarized, ready for analysis.\n")
#
#    while True:
#        q = input("Ask a sales question (or 'exit'): ")
#        if q.lower() in ["exit", "quit"]:
#            break
#        answer = ask_llm(q, summary)
#        print("\n🤖", answer, "\n")
if __name__ == "__main__":
    orders = load_cached_orders()

    if not orders:
        print("📡 Fetching fresh data from API...")
        orders = fetch_orders()
        cache_orders(orders)
    else:
        print("💾 Loaded cached data.")

    print("✅ Orders ready for analysis.")

    print("✅ Orders fetched locally. Type 'help' to see options.\n")

    while True:
        q = input("Enter command (revenue / avg / top / exit): ").lower()

        if q == "exit":
            break
        elif q == "revenue":
            print(f"💰 Total revenue: ${total_revenue(orders):.2f}")
        elif q == "avg":
            print(f"📊 Average order value: ${average_order_value(orders):.2f}")
        elif q == "top":
            top_items = best_selling_items(orders)
            print("🏆 Top selling items:")
            for name, price in top_items:
                print(f"  - {name}: ${price}")
        elif q == "help":
            print("Commands: revenue | avg | top | exit")
        else:
            print("Unknown command. Type 'help' for options.")
