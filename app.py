from flask import Flask, jsonify, render_template, request
from flask_cors import CORS

from gps_tracking import GPSTracker
from hospital_detection import HospitalDetector
from route_optimization import RouteOptimizer
from eta_prediction import ETAPredictor

app = Flask(__name__)
CORS(app)

gps = GPSTracker()
detector = HospitalDetector()
route = RouteOptimizer()
eta_calc = ETAPredictor()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/status")
def status():

    # ✅ SAFE HANDLING (fixes your error)
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({
            "error": "Location not provided. Use ?lat=...&lon=..."
        }), 400

    user_lat = float(lat)
    user_lon = float(lon)

    # 🚑 Move ambulance towards user
    location = gps.move_towards(user_lat, user_lon)

    hospital, h_lat, h_lon = detector.find_nearest(user_lat, user_lon)

    distance = route.calculate_distance(location[0], location[1], user_lat, user_lon)
    eta = eta_calc.calculate_eta(distance)

    return jsonify({
        "location": location,
        "hospital": hospital,
        "eta": eta
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)