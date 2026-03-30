class ETAPredictor:
    def calculate_eta(self, distance):
        speed = 40
        eta = distance / speed
        return round(eta * 60, 2)
