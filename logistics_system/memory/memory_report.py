import tracemalloc
import sys

class MemoryReport:
    def __init__(self):
        tracemalloc.start()
        self.snapshots = []

    def take_snapshot(self, label: str):
        snapshot = tracemalloc.take_snapshot()
        current, peak = tracemalloc.get_traced_memory()
        self.snapshots.append({
            "label": label,
            "current_kb": current / 1024,
            "peak_kb": peak / 1024,
            "snapshot": snapshot
        })
        print(f"[MEM] {label}: Güncel={current/1024:.2f} KB, Peak={peak/1024:.2f} KB")

    def print_report(self):
        W = 58
        print("\n" + "╔" + "═" * W + "╗")
        print("║" + "  BELLEK İZLEME RAPORU".center(W) + "║")
        print("╠" + "═" * W + "╣")
        print(f"║  {'Adım':<28} {'Güncel (KB)':>12} {'Peak (KB)':>12}  ║")
        print("╠" + "═" * W + "╣")

        prev = 0
        for s in self.snapshots:
            curr = s['current_kb']
            diff = curr - prev

            bar_len = min(int(diff * 4), 12)
            bar = "█" * bar_len if bar_len > 0 else "·"

            if diff > 1.5:
                arrow = "▲▲"
            elif diff > 0.3:
                arrow = "▲ "
            else:
                arrow = "  "

            print(f"║  {s['label']:<28} {curr:>10.2f}   {s['peak_kb']:>8.2f}  ║")
            print(f"║  {arrow} +{diff:>5.2f} KB  {bar:<18}                    ║")
            print("╠" + "─" * W + "╣")
            prev = curr

        max_peak = max(s['peak_kb'] for s in self.snapshots)
        max_curr = max(s['current_kb'] for s in self.snapshots)
        print(f"║  {'TOPLAM MAX':<28} {max_curr:>10.2f}   {max_peak:>8.2f}  ║")
        print("╚" + "═" * W + "╝")

        print("\n  BELLEK BÜYÜME GRAFİĞİ:\n")
        peak_val = max(s['current_kb'] for s in self.snapshots)
        for s in self.snapshots:
            bar_w = int((s['current_kb'] / peak_val) * 28)
            bar   = "█" * bar_w
            print(f"  {s['label']:<22} │{bar:<28}│ {s['current_kb']:.1f} KB")
        print()

    def print_top_allocations(self, limit=5):
        if not self.snapshots:
            return
        print(f"\n--- En Fazla Bellek Kullanan {limit} Satır ---")
        snapshot = self.snapshots[-1]["snapshot"]
        stats = snapshot.statistics("lineno")
        for stat in stats[:limit]:
            print(stat)

    # ─────────────────────────────────────────────────────────────
    #  YENİ FONKSİYON: Bellek Adresi + Pointer Şematik Raporu
    # ─────────────────────────────────────────────────────────────
    def print_memory_schema(self, objects_to_track: dict):
        W = 62

        # ── Unicode-aware yardımcı fonksiyonlar ──────────────────
        def str_width(s: str) -> int:
            width = 0
            for ch in s:
                if ord(ch) > 127:
                    width += 1
                width += 1
            return width

        def pad(s: str, width: int, align: str = "left") -> str:
            diff = max(width - str_width(s), 0)
            if align == "right":
                return " " * diff + s
            return s + " " * diff

        def box(text, width=W):
            print("╔" + "═" * width + "╗")
            print("║" + text.center(width) + "║")
            print("╚" + "═" * width + "╝")

        def section(title, width=W):
            print("┌" + "─" * width + "┐")
            print("│" + f"  {title}".ljust(width) + "│")
            print("├" + "─" * width + "┤")

        def row(col1, col2, col3, w1=28, w2=18, w3=14):
            c1 = pad(str(col1), w1)
            c2 = pad(str(col2), w2)
            c3 = pad(str(col3), w3, align="right")
            print(f"│ {c1} │ {c2} │ {c3} │")

        def divider(width=W):
            print("└" + "─" * width + "┘")

        # ── BAŞLIK ────────────────────────────────────────────────
        print("\n")
        box("  BELLEK ADRESİ & POINTER ŞEMATİK RAPORU  ")

        # ── 1. ANA NESNELER ───────────────────────────────────────
        section("1. ANA NESNELERİN BELLEK ADRESLERİ")
        row("Nesne", "Tür", "Bellek Adresi")
        print("├" + "─" * W + "┤")

        graph     = objects_to_track.get("graph")
        hashtable = objects_to_track.get("hashtable")
        packages  = objects_to_track.get("packages", [])

        if graph:
            row("Graf (Graph)",       type(graph).__name__,     hex(id(graph)))
            row("  └─ adjacency_list","dict",                   hex(id(graph.adjacency_list)))
        if hashtable:
            row("Hash Tablosu",       type(hashtable).__name__, hex(id(hashtable)))
            row("  └─ table (liste)", "list",                   hex(id(hashtable.table)))

        divider()

        # ── 2. HASH TABLOSU POINTER ŞEMATİĞİ ─────────────────────
        if hashtable:
            section("2. HASH TABLOSU — POINTER BAĞLANTILARI (Açık Adresleme)")
            row("İndeks", "Anahtar (Key)", "Adres / Durum")
            print("├" + "─" * W + "┤")

            for i, entry in enumerate(hashtable.table):
                if entry is None:
                    row(f"  table[{i}]",       "── BOŞ ──",      "NULL")
                elif entry == "__DELETED__":
                    row(f"  table[{i}]",       "── SİLİNDİ ──",  "TOMBSTONE")
                else:
                    key, val = entry
                    row(f"  table[{i}] ──►",   key,              hex(id(val)))

            divider()

            print("\n  POINTER AKIŞ DİYAGRAMI (Hash Tablosu):\n")
            print(f"  ┌─────────────────────────────────┐")
            print(f"  │  HashTable  @{hex(id(hashtable)):<18}│")
            print(f"  │  size = {hashtable.size:<26}│")
            print(f"  │  count= {hashtable.count:<26}│")
            print(f"  └──────────────┬──────────────────┘")
            print(f"                 │")
            print(f"                 ▼")
            print(f"  ┌──────────────────────────────────┐")
            print(f"  │  table[ ]  @{hex(id(hashtable.table)):<20}│")
            print(f"  └──────────────────────────────────┘")
            for i, entry in enumerate(hashtable.table):
                if entry and entry != "__DELETED__":
                    key, val = entry
                    print(f"       │  [{i}] ──────────────► "
                          f"{key} @{hex(id(val))}")

        # ── 3. PAKET NESNELERİ ────────────────────────────────────
        if packages:
            section("3. PAKET NESNELERİ — BELLEK ADRESLERİ")
            row("Paket ID", "Gönderici → Alıcı", "Bellek Adresi")
            print("├" + "─" * W + "┤")

            for pkg in packages:
                label = f"{pkg.sender[:8]:>8} → {pkg.receiver[:8]:<8}"
                row(f"  {pkg.package_id}", label, hex(id(pkg)))

            divider()

            print("\n  PAKET POINTER DİYAGRAMI:\n")
            for pkg in packages:
                idx_display = ""
                if hashtable:
                    for i, entry in enumerate(hashtable.table):
                        if entry and entry != "__DELETED__" \
                                and entry[0] == pkg.package_id:
                            idx_display = f"table[{i}]"
                            break
                print(f"  {idx_display:<10} ──► "
                      f"Package({pkg.package_id}) "
                      f"@{hex(id(pkg)):<18} "
                      f"[{sys.getsizeof(pkg)} bytes]")

        # ── 4. GRAF ADJACENCY LIST ────────────────────────────────
        if graph:
            section("4. GRAF — ADJACENCY LIST POINTER BAĞLANTILARI")
            row("Şehir", "Komşu Listesi Adresi", "Boyut")
            print("├" + "─" * W + "┤")

            for city, neighbors in graph.adjacency_list.items():
                row(f"  {city}",
                    hex(id(neighbors)),
                    f"{sys.getsizeof(neighbors)} B")

            divider()

            print("\n  GRAF POINTER DİYAGRAMI:\n")
            print(f"  ┌──────────────────────────────────────┐")
            print(f"  │  Graph  @{hex(id(graph)):<28}│")
            print(f"  └──────────────┬───────────────────────┘")
            print(f"                 │ adjacency_list @{hex(id(graph.adjacency_list))}")
            print(f"                 │")
            for city, neighbors in graph.adjacency_list.items():
                print(f"                 ├──► \"{city}\" "
                      f"→ list@{hex(id(neighbors))} "
                      f"({len(neighbors)} komşu)")

        print("\n" + "═" * W)
        print("  Rapor tamamlandı.".center(W))
        print("═" * W + "\n")