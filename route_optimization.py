import random

class RouteOptimizer:
    def get_traffic_factor(self):
        return random.uniform(1.0, 2.0)

    def calculate_distance(self, lat1, lon1, lat2, lon2):
        return ((lat1 - lat2)**2 + (lon1 - lon2)**2) ** 0.5

    def get_optimal_route(self, distance):
        traffic = self.get_traffic_factor()
        return distance * traffic