import pytest
from backend.flask.app import app

@pytest.fixture
def client():
    """Flask test client fixture."""
    with app.test_client() as c:
        yield c

# Successful POST with valid JSON payload
@pytest.mark.parametrize("payload", [
    [["Apple", 2, 0.5, 1.0]],
    [["Banana", 5, 0.2, 1.0]],
])
def test_to_items_success(client, payload):
    response = client.post("/to_items", json=payload)
    assert response.status_code == 200
    # The endpoint returns a list of dicts
    expected = [
        {
            "title": payload[0][0],
            "quantity": float(payload[0][1]),
            "price_each": float(payload[0][2]),
            "price_tot": float(payload[0][3]),
        }
    ]
    assert response.get_json() == expected

# Test various invalid JSON payloads
@pytest.mark.parametrize("payload,expected_error", [
    ("not a list", "Expected a list of items"),
    (["Apple", "two", 0.5, 1.0], "Each item must be a list of four values"),
    ([["Apple", 2, 0.5]], "Each item must be a list of four values"),
    ([["Apple", 2, 0.5, "abc"]], "Quantity and prices must be numeric"),
])
def test_to_items_invalid_json(client, payload, expected_error):
    response = client.post("/to_items", json=payload)
    assert response.status_code == 400
    assert response.get_json().get("error") == expected_error

# Test missing JSON payload
def test_to_items_missing_json(client):
    response = client.post("/to_items")
    assert response.status_code == 400
    assert response.get_json().get("error") == "No JSON payload received"
