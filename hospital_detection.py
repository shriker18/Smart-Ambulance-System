import math

class HospitalDetector:
    def __init__(self):
        self.hospitals = [
            ("City Hospital", 12.9716, 77.5946),
            ("Apollo Hospital", 13.0827, 80.2707),
            ("Fortis Hospital", 17.3850, 78.4867)
        ]

    def find_nearest(self, lat, lon):
        min_dist = float('inf')
        nearest = None
        nearest_lat = None
        nearest_lon = None

        for name, h_lat, h_lon in self.hospitals:
            dist = math.sqrt((lat - h_lat)**2 + (lon - h_lon)**2)

            if dist < min_dist:
                min_dist = dist
                nearest = name
                nearest_lat = h_lat
                nearest_lon = h_lon

        return nearest, nearest_lat, nearest_lon