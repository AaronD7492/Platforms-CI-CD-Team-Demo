def allocate_inventory(product_name: str, quantity: int, inventory: dict) -> bool:
    """
    Attempts to allocate inventory for a product.
    Returns True if allocation succeeds, otherwise False.
    """
    if product_name not in inventory:
        return False

    if quantity <= 0:
        return False

    if inventory[product_name] < quantity:
        return False

    inventory[product_name] -= quantity
    return True
