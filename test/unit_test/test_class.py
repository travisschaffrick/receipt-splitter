import pytest
from backend.my-flask-api.app import Item

# Correct item creation

def test_item_creation_success():
    title = "Apple"
    quantity = 5.0
    price_each = 1.20
    price_tot = 6.0
    item = Item(title, quantity, price_each, price_tot)
    assert item.title == title
    assert item.quantity == quantity
    assert item.price_each == price_each
    assert item.price_tot == price_tot

# Incorrect types should raise ValueError

def test_item_creation_type_error_title():
    with pytest.raises(ValueError):
        Item(123, 5, 1.20, 6.00)

def test_item_creation_type_error_quantity():
    with pytest.raises(ValueError):
        Item("Apple", "5", 1.20, 6.00)

def test_item_creation_type_error_price_each():
    with pytest.raises(ValueError):
        Item("Apple", 5, "1.20", 6.00)

def test_item_creation_type_error_price_tot():
    with pytest.raises(ValueError):
        Item("Apple", 5, 1.20, "6.00")
