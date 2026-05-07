# 📦 Lojistik Yönetim Sistemi: Hibrit Veri Yapıları ve Bellek İzleme

## Akademik Bağlam ve Öğrenci Parametreleri

Bu proje, **Veri Yapıları ve Algoritmalar** dersi kapsamında geliştirilmiş bir lojistik simülasyon sistemidir. Öğrenci numarasının son iki hanesi **03** olduğu için aşağıdaki teknik parametreler uygulanmıştır:

| Parametre | Seçenek | Gerekçe |
|-----------|---------|---------|
| **Hash Fonksiyonu** | Tip B (Polynomial Rolling Hash) | Öğrenci No: 03 → Son hane 3 (Tek) olduğu için Tip B seçilmiştir |
| **Çakışma Çözümü** | Açık Adresleme - Linear Probing | Öğrenci No: 03 → Son hane 0-4 arası olduğu için Linear Probing seçilmiştir |
| **Graf Gezinme** | BFS (Breadth-First Search) | Öğrenci No: 03 → Sondan ikinci rakam 0 (Çift) olduğu için BFS seçilmiştir |

## Sistem Mimarisi ve Teknik Derinlik

### Hibrit Mimari: Graf + Hash Tablosu Entegrasyonu

Bu sistem, lojistik operasyonların karmaşıklığını modellemek için **hibrit bir mimari** benimser. Graf yapısı şehirler arası fiziksel bağlantıları temsil ederken, hash tablosu paketlerin hızlı erişimli veritabanını sağlar. Bu entegrasyon, gerçek dünya lojistik senaryolarında rota optimizasyonu ve paket takibinin eş zamanlı olarak gerçekleştirilmesini sağlar.

#### Graf Modülü (`graph/graph.py`)
- **Veri Yapısı**: Adjacency List (Komşuluk Listesi) - `dict[str, list[tuple[str, float]]]`
- **BFS Algoritması**: Breadth-First Search ile şehirler arası en az aktarma sayısına göre yol bulma
- **Lojistik Önemi**: Lojistikte aktarma noktalarının minimize edilmesi, maliyet ve zaman tasarrufu sağlar
- **Zaman Karmaşıklığı**: BFS için $O(V + E)$, burada $V$ şehir sayısı, $E$ rota sayısı

#### Hash Tablosu Modülü (`hashtable/`)
- **Hash Fonksiyonu**: Polynomial Rolling Hash
  - Formül: $H(s) = \sum_{i=0}^{n-1} s[i] \cdot 31^i \mod \text{table\_size}$
  - $s[i]$: Karakterin ASCII değeri, $31$: Asal taban çarpanı
- **Çakışma Çözümü**: Linear Probing - $(h(k) + i) \mod \text{size}$
- **Lazy Deletion**: Silinmiş girişler `"__DELETED__"` tombstone ile işaretlenir
- **Dinamik Yeniden Boyutlandırma**: Yük faktörü ≥ 0.7 olduğunda tablo $2 \cdot \text{size} + 1$ boyutuna genişletilir

### Bellek İzleme ve Pointer Şeması (`memory/memory_report.py`)

Hocanın özel isteği olan **Bellek İzleme Raporu**, `tracemalloc` modülü ile gerçeklenir. Sistem, her işlem sonrası bellek snapshot'ı alır ve detaylı rapor üretir.

#### Bellek Adresi Raporlaması
- **Teknik Detay**: Python'da `id(obj)` fonksiyonu nesnenin bellek adresini döndürür
- **Hex Format**: `hex(id(obj))` ile `0x...` formatında gösterilir (örn: `0x7f8b8c0d5f40`)
- **Pointer Şeması**: Nesneler arası referans bağlantılarını görselleştirir
  - Hash tablosu slot'larından paket nesnelerine olan pointer'lar (`──►`)
  - Graf adjacency list'inin şehir listelerine olan bağlantıları
  - Kutulu rapor formatı (`╔═══╗`) ile şematik diyagramlar

## Proje Dosya Yapısı ve Modülerlik

```
logistics_system/
│
├── main.py                    # Ana orkestratör modül
│
├── graph/
│   ├── __init__.py
│   └── graph.py               # Graf sınıfı ve BFS algoritması
│
├── hashtable/
│   ├── __init__.py
│   ├── hash_table.py          # HashTable sınıfı (Linear Probing)
│   └── hash_functions.py      # Polynomial Rolling Hash implementasyonu
│
├── models/
│   ├── __init__.py
│   ├── city.py                # Şehir veri modeli
│   └── package.py             # Paket veri modeli
│
└── memory/
    ├── __init__.py
    └── memory_report.py       # tracemalloc tabanlı bellek izleme
```

Bu modüler yapı, **separation of concerns** prensibini takip eder ve kodun bakımını/test edilmesini kolaylaştırır.

## Algoritma Analizi ve Karmaşıklık Tablosu

| İşlem | Veri Yapısı | Zaman Karmaşıklığı | Açıklama |
|-------|-------------|-------------------|----------|
| **Arama** | Hash Tablosu | $O(1)$ | Ortalama durumda sabit zaman |
| **Ekleme** | Hash Tablosu | $O(1)$ | Yeniden boyutlandırma nadir |
| **Silme** | Hash Tablosu | $O(1)$ | Lazy deletion ile |
| **BFS Gezinme** | Graf | $O(V + E)$ | Tüm düğümler ve kenarlar ziyaret |
| **Yol Bulma** | Graf | $O(V + E)$ | BFS ile en kısa yol |

## Kurulum ve Çalıştırma

### Gereksinimler
- Python 3.8+
- Harici bağımlılık yok (sadece standart kütüphane)

### Çalıştırma Adımları

```bash
# Proje dizinine git
cd logistics_system

# Sistemi çalıştır
python main.py
```

### Örnek Terminal Çıktısı

```
==================================================
  LOJİSTİK SİSTEMİ - GRAF MODÜLÜ
==================================================
[+] Şehir eklendi: İstanbul
[+] Şehir eklendi: Ankara
[+] Şehir eklendi: İzmir
[+] Şehir eklendi: Bursa
[+] Şehir eklendi: Antalya
[+] Rota eklendi: İstanbul <-> Ankara (450 km)
[+] Rota eklendi: İstanbul <-> Bursa (154 km)
[+] Rota eklendi: Ankara <-> İzmir (590 km)
[+] Rota eklendi: İzmir <-> Antalya (310 km)
[+] Rota eklendi: Bursa <-> İzmir (375 km)
[+] Rota eklendi: Ankara <-> Antalya (550 km)

--- Graf Yapısı ---
  İstanbul: [Ankara(450km), Bursa(154km)]
  Ankara: [İstanbul(450km), İzmir(590km), Antalya(550km)]
  İzmir: [Ankara(590km), Antalya(310km), Bursa(375km)]
  Bursa: [İstanbul(154km), İzmir(375km)]
  Antalya: [İzmir(310km), Ankara(550km)]
-------------------

[MEM] Graf kuruldu: Güncel=1.80 KB, Peak=1.97 KB

[BFS] Tüm şehirler geziliyor...

[BFS] Başlangıç: İstanbul
  Ziyaret edildi: İstanbul
  Ziyaret edildi: Ankara
  Ziyaret edildi: Bursa
  Ziyaret edildi: Antalya
  Ziyaret edildi: İzmir
BFS sırası: İstanbul → Ankara → Bursa → Antalya → İzmir

İstanbul → Antalya yolu: İstanbul → Ankara → Antalya
[MEM] BFS tamamlandı: Güncel=2.62 KB, Peak=3.84 KB

==================================================
  LOJİSTİK SİSTEMİ - HASH TABLOSU MODÜLÜ
==================================================
[+] 'PKG001' → index 9 konumuna eklendi (probe=0)
[MEM] PKG001 eklendi: Güncel=5.62 KB, Peak=5.62 KB
[+] 'PKG002' → index 10 konumuna eklendi (probe=0)
[MEM] PKG002 eklendi: Güncel=6.42 KB, Peak=6.42 KB
[+] 'PKG003' → index 0 konumuna eklendi (probe=0)
[MEM] PKG003 eklendi: Güncel=7.23 KB, Peak=7.23 KB
[+] 'PKG004' → index 1 konumuna eklendi (probe=0)
[MEM] PKG004 eklendi: Güncel=8.00 KB, Peak=8.00 KB
[+] 'PKG005' → index 2 konumuna eklendi (probe=0)
[MEM] PKG005 eklendi: Güncel=8.78 KB, Peak=8.78 KB
[+] 'PKG006' → index 3 konumuna eklendi (probe=0)
[MEM] PKG006 eklendi: Güncel=9.56 KB, Peak=9.56 KB

--- Hash Tablosu ---
  [0] PKG003 → Package(ID=PKG003, Ankara → Antalya, 5.0kg)
  [1] PKG004 → Package(ID=PKG004, İzmir → İstanbul, 0.8kg)
  [2] PKG005 → Package(ID=PKG005, Antalya → Bursa, 3.3kg)
  [3] PKG006 → Package(ID=PKG006, İstanbul → İzmir, 4.1kg)
  [4] BOŞ
  [5] BOŞ
  [6] BOŞ
  [7] BOŞ
  [8] BOŞ
  [9] PKG001 → Package(ID=PKG001, İstanbul → Ankara, 2.5kg)
  [10] PKG002 → Package(ID=PKG002, Bursa → İzmir, 1.2kg)
--------------------



╔══════════════════════════════════════════════════════════════╗
║            BELLEK ADRESİ & POINTER ŞEMATİK RAPORU            ║
╚══════════════════════════════════════════════════════════════╝
┌──────────────────────────────────────────────────────────────┐
│  1. ANA NESNELERİN BELLEK ADRESLERİ                          │
├──────────────────────────────────────────────────────────────┤
│ Nesne                        │ Tür               │  Bellek Adresi │
├──────────────────────────────────────────────────────────────┤
│ Graf (Graph)                 │ Graph              │ @0x225e22c5a90 │
│   └─ adjacency_list        │ dict               │  0x225e1feb7c0 │
│ Hash Tablosu                 │ HashTable          │  @0x225e22c5a90│
│   └─ table (liste)         │ list               │  0x225e2582a00 │
└──────────────────────────────────────────────────────────────┘
┌──────────────────────────────────────────────────────────────┐
│  2. HASH TABLOSU — POINTER BAĞLANTILARI (Açık Adresleme)     │
├──────────────────────────────────────────────────────────────┤
│ İndeks                      │ Anahtar (Key)      │  Adres / Durum │
├──────────────────────────────────────────────────────────────┤
│   table[0] ──►            │ PKG003             │  @0x225e257c980 │
│   table[1] ──►            │ PKG004             │  @0x225e257c9b0 │
│   table[2] ──►            │ PKG005             │  @0x225e257c9e0 │
│   table[3] ──►            │ PKG006             │ @0x225e257ca10 │
│   table[4]                   │ ── BOŞ ──     │           NULL │
│   table[5]                   │ ── BOŞ ──     │           NULL │
│   table[6]                   │ ── BOŞ ──     │           NULL │
│   table[7]                   │ ── BOŞ ──     │           NULL │
│   table[8]                   │ ── BOŞ ──     │           NULL │
│   table[9] ──►            │ PKG001             │  @0x225e22e2000 │
│   table[10] ──►           │ PKG002             │  @0x225e257c920 │
└──────────────────────────────────────────────────────────────┘

  POINTER AKIŞ DİYAGRAMI (Hash Tablosu):

  ┌─────────────────────────────────┐
  │  HashTable  @0x225e22c5a90     │
  │  size = 11                        │
  │  count= 6                         │
  └──────────────┬──────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────┐
  │  table[ ]  @0x225e2582a00       │
  └──────────────────────────────────┘
       │  [0] ──────────────► PKG003 @0x225e257c980
       │  [1] ──────────────► PKG004 @0x225e257c9b0
       │  [2] ──────────────► PKG005 @0x225e257c9e0
       │  [3] ──────────────► PKG006 @0x225e257ca10
       │  [9] ──────────────► PKG001 @0x225e22e2000 
       │  [10] ──────────────► PKG002 @0x225e257c920
┌──────────────────────────────────────────────────────────────┐
│  3. PAKET NESNELERİ — BELLEK ADRESLERİ                       │
├──────────────────────────────────────────────────────────────┤
│ Paket ID                     │ Gönderici → Alıcı │  Bellek Adresi │
├──────────────────────────────────────────────────────────────┤
│   PKG001                     │ Ali Yılm → Ayşe Kay │  @0x225e22e2000 │
│   PKG002                     │ Mehmet D → Fatma Çe │  @0x225e257c920 │
│   PKG003                     │ Zeynep A → Can Öztü │  @0x225e257c980 │
│   PKG004                     │ Hasan Ku → Elif Şah │  @0x225e257c9b0 │
│   PKG005                     │ Selin Ay → Burak Yı │  @0x225e257c9e0 │
│   PKG006                     │ Deniz Ka → Mert Pol │  @0x225e257ca10 │
└──────────────────────────────────────────────────────────────┘

  PAKET POINTER DİYAGRAMI:

  table[9]   ──► Package(PKG001) @0x225e22e2000      [48 bytes]
  table[10]  ──► Package(PKG002) @0x225e257c920      [48 bytes]
  table[0]   ──► Package(PKG003) @0x225e257c980      [48 bytes]
  table[1]   ──► Package(PKG004) @0x225e257c9b0      [48 bytes]
  table[2]   ──► Package(PKG005) @0x225e257c9e0      [48 bytes]
  table[3]   ──► Package(PKG006) @0x225e257ca10      [48 bytes]
┌──────────────────────────────────────────────────────────────┐
│  4. GRAF — ADJACENCY LIST POINTER BAĞLANTILARI               │
├──────────────────────────────────────────────────────────────┤
│ Şehir                       │ Komşu Listesi Adresi │          Boyut │
├──────────────────────────────────────────────────────────────┤
│   İstanbul                  │ 0x225e22a3280       │           88 B │
│   Ankara                     │ 0x225e22a2d80      │           88 B │
│   İzmir                     │ 0x225e22dff80       │           88 B │
│   Bursa                      │ 0x225e22df300      │           88 B │
│   Antalya                    │ 0x225e2546680      │           88 B │
└──────────────────────────────────────────────────────────────┘

  GRAF POINTER DİYAGRAMI:

  ┌──────────────────────────────────────┐
  │  Graph  @225e22c5a90              │
  └──────────────┬───────────────────────┘
                 │ adjacency_list @225e1feb7c0
                 │
                 ├──► "İstanbul" → list@0x225e22a3280 (2 komşu)
                 ├──► "Ankara" → list@0x225e22a2d80 (3 komşu)
                 ├──► "İzmir" → list@0x225e22dff80 (3 komşu)
                 ├──► "Bursa" → list@0x225e22df300 (2 komşu)
                 ├──► "Antalya" → list@0x225e2546680 (2 komşu)

══════════════════════════════════════════════════════════════
                       Rapor tamamlandı.                      
══════════════════════════════════════════════════════════════


[ARAMA] PKG003 aranıyor...
Bulunan Paket: Package(ID=PKG003, Ankara → Antalya, 5.0kg)

[SİLME] PKG002 siliniyor...
[-] 'PKG002' silindi (index=10)
[MEM] İşlemler tamamlandı: Güncel=10.71 KB, Peak=12.44 KB

╔══════════════════════════════════════════════════════════╗
║                    BELLEK İZLEME RAPORU                  ║
╠══════════════════════════════════════════════════════════╣
║  Adım                          Güncel (KB)    Peak (KB)  ║
╠══════════════════════════════════════════════════════════╣
║  Başlangıç                          0.61       0.61      ║
║  ▲  + 0.61 KB  ██                                       ║
╠──────────────────────────────────────────────────────────╣
║  Graf kuruldu                       1.80       1.97      ║
║  ▲ + 1.19 KB  ████                                     ║
╠──────────────────────────────────────────────────────────╣
║  BFS tamamlandı                     2.62       3.84       ║ 
║  ▲ + 0.82 KB  ███                                       ║
╠──────────────────────────────────────────────────────────╣
║  PKG001 eklendi                    5.62      5.62         ║
║  ▲▲ + 3.01 KB  ████████████                          ║
╠──────────────────────────────────────────────────────────╣
║  PKG002 eklendi                    6.42      6.42         ║
║  ▲  + 0.80 KB  ████                                    ║
╠──────────────────────────────────────────────────────────╣
║  PKG003 eklendi                    7.23      7.23        ║
║  ▲  + 0.81 KB  ████                                    ║
╠──────────────────────────────────────────────────────────╣
║  PKG004 eklendi                    8.00      8.00      ║
║  ▲  + 0.76 KB  ████                                  ║
╠──────────────────────────────────────────────────────────╣
║  PKG005 eklendi                    14.55      14.55    ║
║  ▲  + 0.79 KB  ████                                  ║
╠──────────────────────────────────────────────────────────╣
║  PKG006 eklendi                    9.56      9.56     ║
║  ▲  + 0.77 KB  ████                                  ║
╠──────────────────────────────────────────────────────────╣
║  İşlemler tamamlandı               10.71      12.44    ║
║  ▲ + 1.16 KB  ██████                                ║
╠──────────────────────────────────────────────────────────╣
║  TOPLAM MAX                        10.71      12.44   ║
╚══════════════════════════════════════════════════════════╝

  BELLEK BÜYÜME GRAFİĞİ:

  Başlangıç              │█                    │ 0.6 KB
  Graf kuruldu           │████                │ 1.8 KB
  BFS tamamlandı         │█████               │ 2.6 KB
  PKG001 eklendi         │███████████       │ 5.6 KB
  PKG002 eklendi         │████████████      │ 6.4 KB
  PKG003 eklendi         │█████████████     │ 7.2 KB
  PKG004 eklendi         │██████████████    │ 8.0 KB
  PKG005 eklendi         │████████████████  │ 8.8 KB
  PKG006 eklendi         │█████████████████ │ 9.6 KB
  İşlemler tamamlandı    │██████████████████│ 10.7 KB

```

Bu proje, veri yapılarının akademik temellerini pratik uygulamalarla birleştirerek, öğrencilerin algoritma analizi ve sistem tasarımı becerilerini geliştirmeyi hedefler.
- BFS yol bulma **hop sayısına göre** en kısa yolu bulur; ağırlık bazlı en kısa yol (Dijkstra) kapsam dışındadır.
- Bellek şematik raporu, Python'ın `id()` fonksiyonu ile gerçek bellek adreslerini görselleştirir.

---

## 👨‍💻 Geliştirici

Bu proje, veri yapıları ve algoritmalar dersi kapsamında geliştirilmiştir.
