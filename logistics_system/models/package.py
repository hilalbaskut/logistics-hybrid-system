class Package:
    def __init__(self, package_id: str, sender: str, receiver: str,
                 origin_city: str, destination_city: str, weight: float):
        self.package_id = package_id
        self.sender = sender
        self.receiver = receiver
        self.origin_city = origin_city
        self.destination_city = destination_city
        self.weight = weight

    def __repr__(self):
        return (f"Package(ID={self.package_id}, "
                f"{self.origin_city} → {self.destination_city}, "
                f"{self.weight}kg)")