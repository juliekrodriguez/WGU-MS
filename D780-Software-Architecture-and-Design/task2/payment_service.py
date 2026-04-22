# Import Flask framework and helper functions
# Flask is used to create the web application
# request is used to read incoming HTTP request data
# jsonify is used to return JSON responses
from flask import app, request, jsonify, Flask

# Create the Flask application instance
app = Flask(__name__)

# Define a POST endpoint at /pay
# This function will run whenever a POST request is sent to /pay
@app.route("/pay", methods=["POST"])
def pay():
    # Read JSON data from the request body
    data = request.get_json(force=True)

    # Get the payment method from the request data
    met = data["method"]

    # Get the payment amount from the request data
    amount = data.get("amount")

    # Check if the amount was provided
    # If not, return an error response
    if amount is None:
        return jsonify({"error": "amount is required"}), 400

    # If the payment method is credit card, process credit card payment
    if met == "credit_card":
        return jsonify({"message": f"Processed {amount} via Credit Card."})

    # If the payment method is PayPal, process PayPal payment
    elif met == "paypal":
        return jsonify({"message": f"Processed {amount} via PayPal."})

    # If the payment method is not supported, return an error
    else:
        return jsonify({"error": "Unsupported payment method."}), 400


# Run the Flask application
# The application runs on port 5002
# Debug mode is enabled for testing and development
if __name__ == "__main__":
    app.run(port=5002, debug=True)
'''pay() Function

The pay() function handles payment requests sent to the application. It receives payment data in JSON format from a client, extracts the payment method and amount, and returns a confirmation message based on the selected payment method. If the payment amount is missing or the payment method is not supported, the function returns an error message.

This function allows the application to process different payment methods through a single endpoint.'''