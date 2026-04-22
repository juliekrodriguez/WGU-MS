import requests
from flask import Flask, request, jsonify
'''
The checkout() function coordinates the checkout process for an order. It receives order data in JSON format, including the item name, quantity, payment method, and payment amount. The function first validates that all required fields are present and that the quantity is a valid positive number.

Next, the function communicates with an external inventory service to verify that enough stock is available for the requested item. If sufficient inventory exists, the function updates the inventory, adds the item to the cart service, and sends a payment request to the payment service. Finally, it returns the response from the payment service to the client.

This function acts as an orchestration layer that connects inventory, cart, and payment services into a single checkout operation.
'''
app = Flask(__name__)

inv_b = "http://localhost:5001/inventory"
pay_b = "http://localhost:5002/pay"
CART_ADD = "http://localhost:5003/cart/add"

@app.route("/checkout", methods=["POST"])
def checkout():
    data = request.get_json(force=True)

    item = data.get("item")
    quantity = data.get("quantity")
    method = data.get("method")
    amount = data.get("amount")

    # Validate presence first
    if not item or quantity is None or not method or amount is None:
        return jsonify({"error": "item, quantity, method, and amount are required"}), 400

    # Convert quantity to int
    try:
        quantity = int(quantity)
    except ValueError:
        return jsonify({"error": "quantity must be a number"}), 400

    if quantity <= 0:
        return jsonify({"error": "quantity must be > 0"}), 400

    # Check inventory
    inv_r = requests.get(f"{inv_b}/{item}", timeout=5)
    inv_data = inv_r.json()
    print("DEBUG inventory response:", inv_data)

    available = int(inv_data.get("stock", 0))

    if available < quantity:
        return jsonify({"error": f"Not enough stock for {item}.", "available": available}), 409

    # Reserve inventory
    new_qty = available - quantity
    requests.put(f"{inv_b}/{item}", json={"quantity": new_qty}, timeout=5)
    requests.post(CART_ADD, json={"item": item, "quantity": quantity}, timeout=5)

    # Process payment
    pay_response = requests.post(pay_b, json={"method": method, "amount": amount}, timeout=5)
    return jsonify(pay_response.json()), pay_response.status_code

if __name__ == "__main__":
    app.run(port=5000, debug=True)
