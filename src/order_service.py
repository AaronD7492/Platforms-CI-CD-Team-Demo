from src.inventory import allocate_inventory


def validate_order(order: dict) -> bool:
    """
    Validates a simple order payload.
    Expected keys:
      - customer_id
      - product_name
      - quantity
    """
    required_fields = ["customer_id", "product_name", "quantity"]

    for field in required_fields:
        if field not in order:
            return False

    if not isinstance(order["customer_id"], str) or not order["customer_id"].strip():
        return False

    if not isinstance(order["product_name"], str) or not order["product_name"].strip():
        return False

    if not isinstance(order["quantity"], int) or order["quantity"] <= 0:
        return False

    return True


def process_order(order: dict, inventory: dict) -> dict:
    """
    Processes an order through validation and inventory allocation.
    Returns a status dictionary.
    """
    if not validate_order(order):
        return {
            "status": "rejected",
            "reason": "invalid_order"
        }

    allocated = allocate_inventory(
        order["product_name"],
        order["quantity"],
        inventory
    )

    if not allocated:
        return {
            "status": "rejected",
            "reason": "insufficient_or_missing_inventory"
        }

    return {
        "status": "accepted",
        "customer_id": order["customer_id"],
        "product_name": order["product_name"],
        "quantity": order["quantity"]
    }
