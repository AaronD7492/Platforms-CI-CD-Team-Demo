from src.inventory import allocate_inventory


def test_allocate_inventory_success():
    inventory = {"apples": 10}
    result = allocate_inventory("apples", 3, inventory)

    assert result is True
    assert inventory["apples"] == 7


def test_allocate_inventory_fails_when_product_missing():
    inventory = {"apples": 10}
    result = allocate_inventory("milk", 2, inventory)

    assert result is False
    assert inventory["apples"] == 10


def test_allocate_inventory_fails_when_quantity_too_high():
    inventory = {"apples": 2}
    result = allocate_inventory("apples", 5, inventory)

    assert result is False
    assert inventory["apples"] == 2


def test_allocate_inventory_fails_when_quantity_invalid():
    inventory = {"apples": 10}
    result = allocate_inventory("apples", 0, inventory)

    assert result is False
    assert inventory["apples"] == 10
