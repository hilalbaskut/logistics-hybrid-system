from collections import deque

class Graph:
    def __init__(self):
        self.adjacency_list = {}  # {city_name: [(neighbor, weight), ...]}

    def add_city(self, city: str) -> None:
        if city not in self.adjacency_list:
            self.adjacency_list[city] = []
            print(f"[+] Şehir eklendi: {city}")

    def add_route(self, from_city: str, to_city: str, distance: float) -> None:
        if from_city not in self.adjacency_list:
            self.add_city(from_city)
        if to_city not in self.adjacency_list:
            self.add_city(to_city)

        self.adjacency_list[from_city].append((to_city, distance))
        self.adjacency_list[to_city].append((from_city, distance))
        print(f"[+] Rota eklendi: {from_city} <-> {to_city} ({distance} km)")

    def remove_city(self, city: str) -> None:
        if city in self.adjacency_list:
            del self.adjacency_list[city]
            for neighbors in self.adjacency_list.values():
                neighbors[:] = [(n, w) for n, w in neighbors if n != city]
            print(f"[-] Şehir silindi: {city}")

    def bfs(self, start: str) -> list:
        """BFS ile tüm şehirleri gezme"""
        if start not in self.adjacency_list:
            print(f"[!] '{start}' şehri bulunamadı.")
            return []

        visited = set()
        queue = deque([start])
        order = []
        visited.add(start)

        print(f"\n[BFS] Başlangıç: {start}")
        while queue:
            city = queue.popleft()
            order.append(city)
            print(f"  Ziyaret edildi: {city}")

            for neighbor, weight in sorted(self.adjacency_list[city]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    def find_path_bfs(self, start: str, end: str) -> list:
        """BFS ile iki şehir arası en kısa yol (hop sayısına göre)"""
        if start not in self.adjacency_list or end not in self.adjacency_list:
            return []

        visited = {start: None}
        queue = deque([start])

        while queue:
            city = queue.popleft()
            if city == end:
                break
            for neighbor, _ in self.adjacency_list[city]:
                if neighbor not in visited:
                    visited[neighbor] = city
                    queue.append(neighbor)

        if end not in visited:
            return []

        path = []
        current = end
        while current is not None:
            path.append(current)
            current = visited[current]
        path.reverse()
        return path

    def display(self):
        print("\n--- Graf Yapısı ---")
        for city, neighbors in self.adjacency_list.items():
            connections = ", ".join([f"{n}({w}km)" for n, w in neighbors])
            print(f"  {city}: [{connections}]")
        print("-------------------\n")