from src.order_service import process_order


def test_process_order_accepts_valid_order_and_updates_inventory():
    inventory = {"apples": 10}

    order = {
        "customer_id": "C001",
        "product_name": "apples",
        "quantity": 4
    }

    result = process_order(order, inventory)

    assert result["status"] == "accepted"
    assert inventory["apples"] == 6


def test_process_order_rejects_when_inventory_insufficient():
    inventory = {"apples": 1}

    order = {
        "customer_id": "C001",
        "product_name": "apples",
        "quantity": 4
    }

    result = process_order(order, inventory)

    assert result["status"] == "rejected"
    assert result["reason"] == "insufficient_or_missing_inventory"
    assert inventory["apples"] == 1


def test_process_order_rejects_invalid_order():
    inventory = {"apples": 10}

    order = {
        "customer_id": "C001",
        "product_name": "apples",
        "quantity": 0
    }

    result = process_order(order, inventory)

    assert result["status"] == "rejected"
    assert result["reason"] == "invalid_order"
    assert inventory["apples"] == 10
