from graph.graph import Graph
from hashtable.hash_table import HashTable
from models.package import Package
from memory.memory_report import MemoryReport

def main():
    mem = MemoryReport()
    mem.take_snapshot("Başlangıç")

    # ── GRAF KURULUMU ──────────────────────────────────────
    print("\n" + "="*50)
    print("  LOJİSTİK SİSTEMİ - GRAF MODÜLÜ")
    print("="*50)

    g = Graph()
    g.add_city("İstanbul")
    g.add_city("Ankara")
    g.add_city("İzmir")
    g.add_city("Bursa")
    g.add_city("Antalya")

    g.add_route("İstanbul", "Ankara", 450)
    g.add_route("İstanbul", "Bursa", 154)
    g.add_route("Ankara", "İzmir", 590)
    g.add_route("İzmir", "Antalya", 310)
    g.add_route("Bursa", "İzmir", 375)
    g.add_route("Ankara", "Antalya", 550)

    g.display()
    mem.take_snapshot("Graf kuruldu")

    # BFS Gezinme
    print("\n[BFS] Tüm şehirler geziliyor...")
    order = g.bfs("İstanbul")
    print(f"BFS sırası: {' → '.join(order)}")

    # BFS Yol Bulma
    path = g.find_path_bfs("İstanbul", "Antalya")
    print(f"\nİstanbul → Antalya yolu: {' → '.join(path)}")
    mem.take_snapshot("BFS tamamlandı")

    # ── HASH TABLOSU ───────────────────────────────────────
    print("\n" + "="*50)
    print("  LOJİSTİK SİSTEMİ - HASH TABLOSU MODÜLÜ")
    print("="*50)

    ht = HashTable(size=11)

    packages = [
        Package("PKG001", "Ali Yılmaz",    "Ayşe Kaya",   "İstanbul", "Ankara",  2.5),
        Package("PKG002", "Mehmet Demir",  "Fatma Çelik", "Bursa",    "İzmir",   1.2),
        Package("PKG003", "Zeynep Arslan", "Can Öztürk",  "Ankara",   "Antalya", 5.0),
        Package("PKG004", "Hasan Kurt",    "Elif Şahin",  "İzmir",    "İstanbul",0.8),
        Package("PKG005", "Selin Aydın",   "Burak Yıldız","Antalya",  "Bursa",   3.3),
        Package("PKG006", "Deniz Kara",    "Mert Polat",  "İstanbul", "İzmir",   4.1),
    ]

    for pkg in packages:
        ht.insert(pkg.package_id, pkg)
        mem.take_snapshot(f"{pkg.package_id} eklendi")

    ht.display()

    # ── YENİ: Bellek Şematik Raporu ──────────────────────────────
    mem.print_memory_schema({
        "graph":     g,
        "hashtable": ht,
        "packages":  packages
    })
    # ─────────────────────────────────────────────────────────────

    # Arama
    print("\n[ARAMA] PKG003 aranıyor...")
    result = ht.search("PKG003")

    # Arama sonucunu yazdır
    print(f"Bulunan Paket: {result}")

    # Silme işlemi (Örnek)
    print("\n[SİLME] PKG002 siliniyor...")
    ht.delete("PKG002")
    
    # ── BELLEK RAPORUNU TAMAMLA ──────────────────────────────
    mem.take_snapshot("İşlemler tamamlandı")
    mem.print_report()
    mem.print_top_allocations()

# BU SATIRLAR KRİTİK: Programın çalışmasını sağlayan tetikleyici
if __name__ == "__main__":
    main()