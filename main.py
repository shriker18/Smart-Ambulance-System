import time
from gps_tracking import GPSTracker
from hospital_detection import HospitalDetector
from route_optimization import RouteOptimizer
from eta_prediction import ETAPredictor
from notification_system import NotificationSystem
from dispatcher_dashboard import DispatcherDashboard
from map_view import generate_map

gps = GPSTracker()
detector = HospitalDetector()
route = RouteOptimizer()
eta_calc = ETAPredictor()
notify = NotificationSystem()
dashboard = DispatcherDashboard()

path = []

print("Smart Ambulance Tracking System Started\n")

for i in range(5):
    print(f"\n--- LIVE UPDATE {i+1} ---")

    location = gps.get_location()
    path.append(location)

    hospital, h_lat, h_lon = detector.find_nearest(location[0], location[1])

    distance = route.calculate_distance(location[0], location[1], h_lat, h_lon)
    optimized_distance = route.get_optimal_route(distance)

    eta = eta_calc.calculate_eta(optimized_distance)

    print("Ambulance Location:", location)
    print("Nearest Hospital:", hospital)
    print("ETA:", eta, "minutes")

    generate_map(path, (h_lat, h_lon))

    notify.send_alert(hospital, eta)

    dashboard.update(location, hospital, eta)

    time.sleep(2)

print("\nDispatcher Dashboard Summary:")
dashboard.display()
