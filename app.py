from flask import Flask, jsonify, request


app = Flask(__name__)

items = []
next_id = 1


@app.get("/api/hello")
def hello():
    return jsonify(
        {
            "message": "Hello from Flask!",
            "status": "ok",
        }
    )


@app.get("/api/items")
def list_items():
    return jsonify(items)


@app.get("/api/items/<int:item_id>")
def get_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)


@app.post("/api/items")
def create_item():
    global next_id
    payload = request.get_json(silent=True) or {}
    name = payload.get("name")
    if not name or not isinstance(name, str):
        return jsonify({"error": "Field 'name' is required and must be a string"}), 400

    item = {"id": next_id, "name": name}
    items.append(item)
    next_id += 1
    return jsonify(item), 201


@app.put("/api/items/<int:item_id>")
def update_item(item_id):
    payload = request.get_json(silent=True) or {}
    name = payload.get("name")
    if not name or not isinstance(name, str):
        return jsonify({"error": "Field 'name' is required and must be a string"}), 400

    item = next((i for i in items if i["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    item["name"] = name
    return jsonify(item)


@app.delete("/api/items/<int:item_id>")
def delete_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    items.remove(item)
    return jsonify({"message": "Item deleted"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
