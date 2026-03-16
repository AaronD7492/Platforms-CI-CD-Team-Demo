import sys
import os
import time

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.order_service import process_order

def main():
    inventory_template = {
        "apples": 100000,
        "milk": 100000
    }

    start = time.time()

    for i in range(1000):
        inventory = inventory_template.copy()
        order = {
            "customer_id": f"C{i}",
            "product_name": "apples",
            "quantity": 1
        }
        result = process_order(order, inventory)
        assert result["status"] == "accepted"

    end = time.time()
    duration = end - start

    print(f"Performance smoke test completed in {duration:.4f} seconds")

    # very generous threshold for demo purposes
    if duration > 5:
        raise RuntimeError("Performance smoke test exceeded threshold")


if __name__ == "__main__":
    main()