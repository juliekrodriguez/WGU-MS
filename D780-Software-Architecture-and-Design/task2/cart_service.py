from flask import jsonify, request, app, Flask

app = Flask(__name__)
cart_items =[]
'''
get_cart() Function

The get_cart() function handles GET requests to the /cart endpoint. It returns a JSON response containing all items currently stored in the shopping cart. This function allows users or other services to view the current contents of the cart.

add_to_cart() Function

The add_to_cart() function handles POST requests to the /cart/add endpoint. It receives cart data in JSON format, extracts the item name and quantity, and validates that a valid item and quantity were provided. If the input is valid, the function adds the item and quantity to the cart and returns the added item as a JSON response. If the input is invalid, the function returns an error message.

clear_cart() Function

The clear_cart() function handles POST requests to the /cart/clear endpoint. It removes all items from the cart and returns a confirmation message indicating that the cart has been cleared. This function resets the cart state.
'''
@app.route("/cart", methods=["GET"])
def get_cart():
    return jsonify({"items": cart_items})

@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    data = request.get_json(force=True)#Try to parse JSON even if headers are missing
    item = data.get("item")
    quantity = data.get("quantity")

    if not item or quantity <= None:
        return jsonify({"message": "Please enter a valid item"}), 400

    cart_items.append({"item": item, "quantity": quantity})
    return jsonify({"item": item, "quantity": quantity})

@app.route("/cart/clear", methods=["POST"])
def clear_cart():
    cart_items.clear()
    return jsonify({"message": "Items cleared"})


if __name__ == "__main__":
    app.run(port=5003, debug=True)