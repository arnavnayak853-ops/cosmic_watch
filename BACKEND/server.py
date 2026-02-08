from flask import Flask, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)

# NASA API
NASA_API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")
NASA_NEO_URL = f"https://api.nasa.gov/neo/rest/v1/neo/browse?api_key={NASA_API_KEY}"

@app.route("/")
def home():
    return "🚀 Cosmic Watch Backend Running"

@app.route("/api/neos")
def get_neos():
    try:
        response = requests.get(NASA_NEO_URL)
        data = response.json()

        cleaned_neos = []

        for neo in data["near_earth_objects"][:15]:
            approach = neo["close_approach_data"]

            if approach:
                approach = approach[0]
                velocity = float(approach["relative_velocity"]["kilometers_per_second"])
                distance = float(approach["miss_distance"]["kilometers"])
            else:
                velocity = 0
                distance = 0

            cleaned_neos.append({
                "name": neo["name"],
                "hazardous": neo["is_potentially_hazardous_asteroid"],
                "diameter_km": round(
                    neo["estimated_diameter"]["kilometers"]["estimated_diameter_max"], 3
                ),
                "velocity_km_s": velocity,
                "miss_distance_km": distance
            })

        return jsonify({
            "count": len(cleaned_neos),
            "neos": cleaned_neos
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
