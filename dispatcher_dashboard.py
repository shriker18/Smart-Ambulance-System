class DispatcherDashboard:
    def __init__(self):
        self.active_ambulances = []

    def update(self, location, hospital, eta):
        data = {
            "location": location,
            "hospital": hospital,
            "eta": eta
        }
        self.active_ambulances.append(data)

    def display(self):
        for i, amb in enumerate(self.active_ambulances):
            print(f"Ambulance {i+1}: {amb}")