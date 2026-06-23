from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allows your Shopify storefront domain to call this API

# Hardcoded ZIP -> price rules (per the assignment, this is intentionally simple)
ZIP_PRICES = {
    "75028": 1499,
    "10001": 1699,
    "90210": 1799,
}
DEFAULT_PRICE = 1599  # fallback price for any ZIP not in the table above


@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "ZIP pricing backend is running"})


@app.route("/price", methods=["POST"])
def get_price():
    data = request.get_json(silent=True) or {}
    zip_code = str(data.get("zip", "")).strip()
    product_id = data.get("product_id")

    if not zip_code:
        return jsonify({"error": "zip code is required"}), 400

    price = ZIP_PRICES.get(zip_code, DEFAULT_PRICE)

    return jsonify({
        "product_id": product_id,
        "zip": zip_code,
        "price": price
    })


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
