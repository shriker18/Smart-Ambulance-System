import math

class GPSTracker:
    def __init__(self):
        self.latitude = 12.95
        self.longitude = 80.20

    def move_towards(self, target_lat, target_lon):
        step_size = 0.002

        dx = target_lat - self.latitude
        dy = target_lon - self.longitude

        distance = math.sqrt(dx**2 + dy**2)

        if distance < step_size:
            self.latitude = target_lat
            self.longitude = target_lon
        else:
            self.latitude += (dx / distance) * step_size
            self.longitude += (dy / distance) * step_size

        return (self.latitude, self.longitude)