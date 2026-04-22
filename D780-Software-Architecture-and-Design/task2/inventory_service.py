from flask import Flask, request, jsonify
'''
home() Function

The home() function responds to a GET request at the root endpoint (/). It returns a JSON message indicating that the inventory service is running. This function is used to verify that the inventory service is active and reachable.

put_inventory(item) Function

The put_inventory() function updates the stock quantity for a specific item in the inventory. It receives the item name as a URL parameter and the quantity value in the request body. The function validates that a quantity is provided, ensures the quantity is a valid non-negative number, and then updates the inventory stock. After updating the stock, it returns a confirmation message.

get_inventory(item) Function

The get_inventory() function retrieves the current stock level for a specific item. It receives the item name as a URL parameter and returns a JSON response containing the item name and the available stock quantity. If the item does not exist in inventory, the function returns a stock value of zero.
'''
app = Flask(__name__)

stock = {}
@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "inventory service running"})

@app.route("/inventory/<item>", methods=["PUT"])
def put_inventory(item):
    data = request.get_json(force=True)
    quantity = data.get("quantity")

    if quantity is None:
        return jsonify({"error": "quantity is required"}), 400

    try:
        quantity = int(quantity)
    except ValueError:
        return jsonify({"error": "quantity must be a number"}), 400

    if quantity < 0:
        return jsonify({"error": "quantity must be >= 0"}), 400

    stock[item] = quantity
    # Match the expected message format
    return jsonify({"message": f"{item} stock updated."})

@app.route("/inventory/<item>", methods=["GET"])
def get_inventory(item):
    # Match expected keys: item + stock
    return jsonify({"item": item, "stock": stock.get(item, 0)})

if __name__ == "__main__":
    app.run(port=5001, debug=True)
