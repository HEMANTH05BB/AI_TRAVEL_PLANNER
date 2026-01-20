"""
Minimal Flask app to demonstrate loading API keys from .env
"""
from flask import Flask, jsonify
from services.config import AMADEUS_API_KEY, OPENWEATHER_API_KEY, OPENROUTER_API_KEY

app = Flask(__name__)

@app.route("/api-keys")
def show_keys():
    # For demo only: never expose real keys in production!
    return jsonify({
        "AMADEUS_API_KEY": AMADEUS_API_KEY,
        "OPENWEATHER_API_KEY": OPENWEATHER_API_KEY,
        "OPENROUTER_API_KEY": OPENROUTER_API_KEY
    })

if __name__ == "__main__":
    app.run(debug=True)
