from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
# Enable CORS for all routes
CORS(app)

class Item:
    def __init__(self, title, quantity, price_each, price_tot):
        # Validate input types
        if (
            not isinstance(title, str) or
            not isinstance(quantity, (int, float)) or
            not isinstance(price_each, (int, float)) or
            not isinstance(price_tot, (int, float))
        ):
            raise ValueError("Invalid argument types")
        self.title = title
        self.quantity = quantity
        self.price_each = price_each
        self.price_tot = price_tot

    def to_dict(self):
        return {
            "title": self.title,
            "quantity": self.quantity,
            "price_each": self.price_each,
            "price_tot": self.price_tot,
        }

@app.route("/to_items", methods=["POST"])
def to_items():
    """Handle POST requests containing JSON array of items.
    Each item should be a list or tuple with four elements:
    [title, quantity, price_each, price_tot]
    """
    # Expect a JSON payload
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"error": "No JSON payload received"}), 400

    # Expecting a list of items
    if not isinstance(data, list):
        return jsonify({"error": "Expected a list of items"}), 400

    items = []
    print(data)
    for raw in data:
        print(f"raw {raw}")
        print(f"isinstance {isinstance(raw, list)}")
        print(f"len {len(raw)}")
        if not (isinstance(raw, list) and len(raw) == 4):
            return jsonify({"error": "Each item must be a list of four values"}), 400
        title, quantity, price_each, price_tot = raw
        try:
            quantity = float(quantity)
            price_each = float(price_each)
            price_tot = float(price_tot)
        except (TypeError, ValueError):
            return jsonify({"error": "Quantity and prices must be numeric"}), 400
        item = Item(title, quantity, price_each, price_tot)
        items.append(item.to_dict())
    return jsonify(items)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
