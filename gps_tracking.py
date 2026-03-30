import random

class GPSTracker:
    def __init__(self):
        self.latitude = 0
        self.longitude = 0

    def get_location(self):
        # Chennai area coordinates
        self.latitude = round(random.uniform(12.9, 13.1), 6)
        self.longitude = round(random.uniform(80.2, 80.3), 6)
        return (self.latitude, self.longitude)