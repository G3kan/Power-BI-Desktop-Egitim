# 03 – Örnek Proje ve Veri Modeli Taslağı (Güncel Veri Setiyle Senkronize)

## 1. İş Senaryosu: Perakende Satış ve Kârlılık Analizi

Kurgusal perakende şirketi, Türkiye genelindeki 8 satış bölgesinde (**Marmara, Ege, İç Anadolu, Akdeniz, Karadeniz, Doğu Anadolu, Güneydoğu Anadolu, Kıbrıs**), 3 satış kanalından (**Web, Mobil, Mağaza**), 3 müşteri segmentine (**Bireysel, Kurumsal, KOBİ**) ve 5 ürün kategorisinde (**Elektronik, Ev ve Yaşam, Ofis, Spor, Kitap**) satış gerçekleştirmektedir.

- **Veri Kaynağı:** Kullanıcı tarafından sağlanan `power-bi-training-datasets/datasets/raw/` paketi (birebir `data/raw/` altına alınmış, `data/clean/` altında temizlenmiş ve doğrulanmıştır).
- **Zaman Aralığı:** `2024-01-01` – `2025-12-16` işlem verisi (Tam 2 yıllık `calendar.csv`: `2024-01-01` – `2025-12-31`, 731 gün).
- **Para Birimi:** Türk Lirası (TL / ₺).
- **Kısmi Dönem Özelliği:** 2025 yılı verisi `16 Aralık 2025` tarihinde sona ermektedir; bu durum Modül 12'de *SAMEPERIODLASTYEAR* ile kısmi dönem (incomplete period) karşılaştırma tuzağını gerçek veri üzerinden göstermek için ideal bir senaryo sağlar.

---

## 2. Kaynak CSV Tablolarının Kesin Şeması (6 Ana Tablo + 2 Pratik Dosyası)

### 2.1 `regions.csv` (8 satır — Boyut Tablosu)
| Kolon | Temiz Tip | Açıklama | Örnek |
| :--- | :--- | :--- | :--- |
| `RegionID` | Text (PK) | Bölge anahtarı (`R01`–`R08`) | `R01` |
| `RegionName` | Text | Bölge adı (8 bölge) | `Marmara` |
| `Country` | Text | Ülke | `Türkiye` |

### 2.2 `products.csv` (26 satır — Boyut Tablosu)
| Kolon | Temiz Tip | Açıklama | Örnek |
| :--- | :--- | :--- | :--- |
| `ProductID` | Text (PK) | Ürün anahtarı (`P001`–`P026`) | `P001` |
| `ProductName` | Text | Ürün adı | `Kulaklık` |
| `Category` | Text | Kategori (`Elektronik`, `Ev ve Yaşam`, `Ofis`, `Spor`, `Kitap`) | `Elektronik` |
| `UnitPrice` | Decimal | Liste birim satış fiyatı (₺) | `5463.97` |
| `UnitCost` | Decimal | Birim maliyet (₺) (`UnitCost < UnitPrice`) | `2663.70` |

### 2.3 `customers.csv` (501 ham → 500 temiz satır — Boyut Tablosu)
| Kolon | Temiz Tip | Açıklama | Örnek |
| :--- | :--- | :--- | :--- |
| `CustomerID` | Text (PK) | Müşteri anahtarı (`C0001`–`C0500`) | `C0001` |
| `CustomerName` | Text | Müşteri ad-soyad (Modül 4 Split Column için ideal) | `İrem Kılıç` |
| `City` | Text | Şehir (`Bilinmiyor` eksik kayıt için) | `Samsun` |
| `RegionID` | Text (FK) | Müşterinin kayıtlı bölgesi (`regions.RegionID`) | `R05` |
| `Segment` | Text | Müşteri segmenti (`Bireysel`, `Kurumsal`, `KOBİ`) | `Bireysel` |
| `JoinDate` | Date | Müşteri kayıt tarihi (`2021-01-04` – `2025-08-27`) | `2023-12-30` |
| `Email` | Text | Sentetik e-posta (`@example.com`, isteğe bağlı alan) | `musteri0001@example.com` |

### 2.4 `orders.csv` (3.200 ham → 3.198 temiz satır — OLTP Sipariş Başlığı)
| Kolon | Temiz Tip | Açıklama | Örnek |
| :--- | :--- | :--- | :--- |
| `OrderID` | Text (PK) | Sipariş anahtarı (`O00001`–`O03200`) | `O00001` |
| `CustomerID` | Text (FK) | Müşteri referansı (`customers.CustomerID`) | `C0133` |
| `OrderDate` | Date (FK) | Sipariş tarihi (`2024-01-01` – `2025-12-16`) | `2024-08-15` |
| `RegionID` | Text (FK) | Sipariş bölgesi (`regions.RegionID`) | `R03` |
| `OrderStatus` | Text | Sipariş durumu (`Tamamlandı`, `Beklemede`, `İade`, `İptal`, `Bilinmiyor`) | `Tamamlandı` |
| `SalesChannel` | Text | Satış kanalı (`Web`, `Mobil`, `Mağaza`) | `Mobil` |

### 2.5 `order_details.csv` (9.563 ham → 9.554 temiz satır — OLTP Sipariş Detayı)
| Kolon | Temiz Tip | Açıklama | Örnek |
| :--- | :--- | :--- | :--- |
| `OrderDetailID` | Text (PK) | Sipariş satırı anahtarı (Fact granülaritesi) | `OD000001` |
| `OrderID` | Text (FK) | Sipariş başlığı (`orders.OrderID`) | `O00001` |
| `ProductID` | Text (FK) | Ürün (`products.ProductID`) | `P019` |
| `Quantity` | Whole Number | Satış adedi (`1`–`4`) | `2` |
| `UnitPrice` | Decimal | İşlem anındaki birim fiyat (₺) | `7063.59` |
| `DiscountRate` | Decimal | İndirim oranı (`0.00` – `0.20`) | `0.05` |
| `LineTotal` | Decimal | Satır net tutarı (`Quantity * UnitPrice * (1 - DiscountRate)`) | `13420.82` |

### 2.6 `calendar.csv` (731 satır — Boyut Tablosu)
- `2024-01-01` – `2025-12-31` kesintisiz takvim tablosu (2024 artık yıl = 366 gün + 2025 = 365 gün = 731 gün).
- Kolonlar: `Date, Year, QuarterNumber, QuarterName, MonthNumber, MonthName, YearMonth, YearMonthSort, DayOfWeek, DayName, IsWeekend`.
- Modül 12'de hem bu CSV'yi kullanma hem de Power BI Desktop içinde DAX (`CALENDAR`) ve Power Query (`List.Dates`) ile dinamik üretme yöntemleri karşılaştırmalı anlatılır.

### 2.7 Yardımcı Uygulama Dosyaları
- `data/raw/transform_practice/regional_targets_wide.csv` (8 bölge × 8 çeyrek `2024_Q1`..`2025_Q4`) → Modül 4 **Unpivot / Pivot** uygulaması.
- `data/raw/append_practice/orders_2025_dec_extra.csv` (`O03201`–`O03225`, `2025-12-17` – `2025-12-31`, 25 ek sipariş) → Modül 5 **Append Queries** uygulaması.

---

## 3. Star Schema Veri Modeli ve İlişkiler

Power Query **Merge Queries (Inner Join)** adımında temizlenmiş `orders` başlık kolonları (`CustomerID`, `OrderDate`, `RegionID`, `OrderStatus`, `SalesChannel`) `order_details` tablosuna taşınarak %100 Referential Integrity sağlayan tek bir **`FactSales`** (9.554 satır) olgu tablosu elde edilir (`orders` sorgusunun *Enable Load* özelliği kapatılır).

```mermaid
erDiagram
    DimCalendar ||--o{ FactSales : "OrderDate (Active 1:* Single)"
    DimCustomers ||--o{ FactSales : "CustomerID (Active 1:* Single)"
    DimProducts ||--o{ FactSales : "ProductID (Active 1:* Single)"
    DimRegions ||--o{ FactSales : "RegionID (Active 1:* Single)"
    DimRegions ||..o{ DimCustomers : "RegionID (Inactive 1:* Single)"

    DimCalendar {
        date Date PK
        int Year
        int QuarterNumber
        string QuarterName
        int MonthNumber
        string MonthName
        string YearMonth
        int YearMonthSort
        int DayOfWeek
        string DayName
        bool IsWeekend
    }

    DimCustomers {
        string CustomerID PK
        string CustomerName
        string City
        string RegionID FK
        string Segment
        date JoinDate
        string Email
    }

    DimProducts {
        string ProductID PK
        string ProductName
        string Category
        decimal UnitPrice
        decimal UnitCost
    }

    DimRegions {
        string RegionID PK
        string RegionName
        string Country
    }

    FactSales {
        string OrderDetailID PK
        string OrderID "Degenerate Dim"
        date OrderDate FK
        string CustomerID FK
        string ProductID FK
        string RegionID FK
        string OrderStatus
        string SalesChannel
        int Quantity
        decimal UnitPrice
        decimal DiscountRate
        decimal LineTotal
    }
```

### İlişki Tasarımı ve Belirsiz Yol (Ambiguity) Kuralı

| Kaynak (One / `1`) | Hedef (Many / `*`) | Cardinality | Cross-Filter | Durum | Açıklama |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `DimCalendar[Date]` | `FactSales[OrderDate]` | `1:*` | Single | **Active** | Sipariş tarihine göre Time Intelligence |
| `DimCustomers[CustomerID]` | `FactSales[CustomerID]` | `1:*` | Single | **Active** | Müşteri ve segment analizi |
| `DimProducts[ProductID]` | `FactSales[ProductID]` | `1:*` | Single | **Active** | Ürün, kategori ve kârlılık analizi |
| `DimRegions[RegionID]` | `FactSales[RegionID]` | `1:*` | Single | **Active** | Sipariş bölgesi bazlı satış analizi |
| `DimRegions[RegionID]` | `DimCustomers[RegionID]` | `1:*` | Single | **Inactive** | **Elmas (Ambiguous) Yol Örneği:** Her iki yol aktif olamaz; bölgeye kayıtlı müşteri sayımı için `USERELATIONSHIP` kullanılır |

---

## 4. Doğrulanmış Altın KPI Referans Değerleri (`data/clean/`)

Tüm eğitim modüllerindeki DAX sonuçları, dashboard kartları ve Modül 17 / 19 kalite kontrol mutabakatı aşağıdaki doğrulanmış değerlerle %100 uyumlu olacaktır (kaynak: [golden_kpis.json](../data/reference/golden_kpis.json)):

| Metrik | Tüm Temiz Siparişler (`9.554` satır) | Yalnızca Tamamlanan Siparişler (`OrderStatus = "Tamamlandı"`, `7.408` satır) |
| :--- | :---: | :---: |
| **Toplam Satış (Net)** | `99.070.384,59 TL` | `76.692.814,56 TL` |
| **Brüt Satış (İndirimsiz)** | `106.690.936,02 TL` | `82.533.758,71 TL` |
| **Toplam Maliyet** | `64.314.007,11 TL` | `49.789.403,36 TL` |
| **Brüt Kâr** | `34.756.377,48 TL` | `26.903.411,20 TL` |
| **Kâr Marjı (%)** | `%35,08` | `%35,08` |
| **Toplam Sipariş (`DISTINCTCOUNT`)** | `3.198` | `2.487` |
| **Toplam Müşteri (`DISTINCTCOUNT`)** | `500` | `499` |
| **Toplam Satış Adedi** | `23.879` | `18.537` |
| **Ortalama Sipariş Değeri (AOV)** | `30.978,86 TL` | `30.837,48 TL` |
| **2024 Satış** | `48.790.872,67 TL` | `37.683.072,51 TL` |
| **2025 Satış (16 Aralık'a kadar)** | `50.279.511,92 TL` | `39.009.742,05 TL` |
| **YoY Satış Büyümesi (2025 vs 2024)** | `+%3,05` | `+%3,52` |
| **En Çok Satan Ürün (#1)** | `P013 - Kalem Seti` (`7.928.096,85 TL`) | `P013 - Kalem Seti` (`6.130.437,47 TL`) |
| **En Yüksek Kâr Marjlı Kategori** | `Elektronik` (`%40,66`) | `Elektronik` (`%40,60`) |
| **En Yüksek Cirolu Kategori** | `Spor` (`23.883.247,39 TL`) | `Spor` (`18.501.249,73 TL`) |
| **En Yüksek Cirolu Bölge** | `Kıbrıs` (`14.965.181,59 TL`) | `Kıbrıs` (`11.734.806,91 TL`) |

> **Pedagojik Standart:** Modül 10'da temel ölçüler tüm temiz `FactSales` üzerinden (`99.070.384,59 TL`) gösterilir; Modül 11'de `CALCULATE` ile **Net Gerçekleşen Satış (`OrderStatus = "Tamamlandı"` → `76.692.814,56 TL`)**, İade Tutarı (`8.593.532,62 TL`) ve İptal Tutarı (`4.970.408,23 TL`) ayrıştırılarak filtre bağlamı somut iş değerine dönüştürülür.
