from hashtable.hash_functions import hash_type_b

class HashTable:
    def __init__(self, size: int = 11):
        self.size = size
        self.table = [None] * self.size
        self.deleted_marker = "__DELETED__"
        self.count = 0

    def _probe(self, key: str, i: int) -> int:
        """Linear probing: (h(k) + i) % size"""
        return (hash_type_b(key, self.size) + i) % self.size

    def insert(self, key: str, value) -> None:
        if self.count / self.size >= 0.7:
            print("[!] Yük faktörü 0.7'yi aştı, tablo yeniden boyutlandırılıyor...")
            self._resize()

        for i in range(self.size):
            idx = self._probe(key, i)
            if self.table[idx] is None or self.table[idx] == self.deleted_marker:
                self.table[idx] = (key, value)
                self.count += 1
                print(f"[+] '{key}' → index {idx} konumuna eklendi (probe={i})")
                return

        print("[!] Hash tablosu dolu!")

    def search(self, key: str):
        for i in range(self.size):
            idx = self._probe(key, i)
            if self.table[idx] is None:
                return None
            if self.table[idx] != self.deleted_marker and self.table[idx][0] == key:
                return self.table[idx][1]
        return None

    def delete(self, key: str) -> bool:
        for i in range(self.size):
            idx = self._probe(key, i)
            if self.table[idx] is None:
                return False
            if self.table[idx] != self.deleted_marker and self.table[idx][0] == key:
                self.table[idx] = self.deleted_marker
                self.count -= 1
                print(f"[-] '{key}' silindi (index={idx})")
                return True
        return False

    def _resize(self):
        old_table = self.table
        self.size = self.size * 2 + 1
        self.table = [None] * self.size
        self.count = 0
        for entry in old_table:
            if entry and entry != self.deleted_marker:
                self.insert(entry[0], entry[1])

    def display(self):
        print("\n--- Hash Tablosu ---")
        for i, entry in enumerate(self.table):
            if entry is None:
                print(f"  [{i}] BOŞ")
            elif entry == self.deleted_marker:
                print(f"  [{i}] SİLİNDİ")
            else:
                print(f"  [{i}] {entry[0]} → {entry[1]}")
        print("--------------------\n")
        