from src.order_service import validate_order


def test_validate_order_success():
    order = {
        "customer_id": "C001",
        "product_name": "apples",
        "quantity": 2
    }

    assert validate_order(order) is True


def test_validate_order_missing_field():
    order = {
        "customer_id": "C001",
        "quantity": 2
    }

    assert validate_order(order) is False


def test_validate_order_invalid_customer():
    order = {
        "customer_id": "",
        "product_name": "apples",
        "quantity": 2
    }

    assert validate_order(order) is False


def test_validate_order_invalid_quantity():
    order = {
        "customer_id": "C001",
        "product_name": "apples",
        "quantity": -1
    }

    assert validate_order(order) is False
