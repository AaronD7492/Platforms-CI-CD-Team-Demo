from src.order_service import process_order


def test_acceptance_subscriber_order_is_accepted_when_stock_exists():
    inventory = {
        "apples": 20,
        "milk": 10
    }

    order = {
        "customer_id": "SUBSCRIBER_001",
        "product_name": "milk",
        "quantity": 2
    }

    result = process_order(order, inventory)

    assert result == {
        "status": "accepted",
        "customer_id": "SUBSCRIBER_001",
        "product_name": "milk",
        "quantity": 2
    }


def test_acceptance_order_is_rejected_when_product_not_available():
    inventory = {
        "apples": 20
    }

    order = {
        "customer_id": "SUBSCRIBER_002",
        "product_name": "bread",
        "quantity": 1
    }

    result = process_order(order, inventory)

    assert result["status"] == "rejected"
    assert result["reason"] == "insufficient_or_missing_inventory"


def test_acceptance_order_is_rejected_when_order_payload_invalid():
    inventory = {
        "apples": 20
    }

    order = {
        "customer_id": "",
        "product_name": "apples",
        "quantity": 3
    }

    result = process_order(order, inventory)

    assert result["status"] == "rejected"
    assert result["reason"] == "invalid_order"
