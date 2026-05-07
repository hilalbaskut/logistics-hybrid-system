class City:
    def __init__(self, name: str, city_id: int):
        self.name = name
        self.city_id = city_id

    def __repr__(self):
        return f"City({self.city_id}, {self.name})"