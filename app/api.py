from flask import Flask, jsonify, request

app = Flask(__name__)

items = {
    1: {"id": 1, "name": "Notebook", "price": 1200},
    2: {"id": 2, "name": "Pen", "price": 25},
}


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/items")
def get_items():
    return jsonify(list(items.values())), 200


@app.get("/items/<int:item_id>")
def get_item(item_id):
    item = items.get(item_id)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item), 200


@app.post("/items")
def create_item():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    name = data.get("name")
    price = data.get("price")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Name is required"}), 400

    if (
        not isinstance(price, (int, float))
        or isinstance(price, bool)
        or price < 0
    ):
        return jsonify({"error": "Invalid price"}), 400

    new_id = max(items.keys(), default=0) + 1

    new_item = {
        "id": new_id,
        "name": name.strip(),
        "price": price,
    }

    items[new_id] = new_item

    return jsonify(new_item), 201


if __name__ == "__main__":
    app.run(debug=True)