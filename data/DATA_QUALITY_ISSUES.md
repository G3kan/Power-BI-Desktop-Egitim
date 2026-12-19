# Kasıtlı Veri Kalitesi Sorunları Kataloğu (`data/raw/`)

Bu doküman, kullanıcı tarafından sağlanan ham eğitim veri setlerinde (`power-bi-training-datasets/datasets/raw/` → `data/raw/`) eğitim amacıyla kasıtlı olarak yer alan **18 veri kalitesi anomalisinin** tam envanterini, Power BI Desktop'ta temizlenmediklerinde doğuracakları sorunları ve `data/clean/` üretiminde uygulanan iş kurallarını belgeler.

> **Altın Kural:** Her veri hatası otomatik olarak silinmez. Önce kaynağın iş mantığı incelenir; **onarılabilen** hatalar düzeltilir (ör. `P013` fiyatı, `OD000026` miktarı), **onarılamayan veya referans bütünlüğünü bozan** kayıtlar ise denetim izi korunarak karantinaya (`data/quarantine/rejected_records.csv`) alınır.

---

## 1. Özet Tablo: Ham vs. Temiz Satır Sayıları

| Tablo | Ham Satır (`data/raw/`) | Temiz Satır (`data/clean/`) | Fark (Karantina / Tekilleştirme) | Kasıtlı Sorun Sayısı |
| :--- | :---: | :---: | :---: | :---: |
| `regions.csv` | 8 | 8 | 0 | 0 (temiz referans tablo) |
| `products.csv` | 26 | 26 | 0 (3 hücre onarıldı) | 3 |
| `customers.csv` | 501 | 500 | -1 (`C0006` mükerrer satır) | 5 |
| `orders.csv` | 3.200 | 3.198 | -2 (`O00036` yetim FK, `O00046` geçersiz tarih) | 5 |
| `order_details.csv` | 9.563 | 9.554 | -9 (1 mükerrer + 1 yetim `P999` + 7 karantina sipariş satırı) | 5 |
| `calendar.csv` | 731 | 731 | 0 (2024-01-01 – 2025-12-31 kesintisiz) | 0 |

---

## 2. Tablo ve Satır Bazlı Kasıtlı Hata Envanteri

### 2.1 `products.csv` (3 Sorun)

| # | Satır | Kayıt | Kolon | Ham Değer | Hata Kategorisi | Temizlenmezse Ne Olur? | Uygulanan İş Kuralı ve Temiz Değer |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | L4 | `P003` | `Category` | `' elektronik '` | Tutarsız kategori + baş/son boşluk | Grafiklerde `"Elektronik"` ve `" elektronik "` iki ayrı kategori gibi bölünür. | `Text.Trim` + ilk harf büyük → `"Elektronik"` |
| 2 | L10 | `P009` | `ProductName` | `'  Lamba '` | Baş/son boşluk | Slicer ve aramalarda sıralama/filtreleme bozulur. | `Text.Trim` → `"Lamba"` |
| 3 | L14 | `P013` | `UnitPrice` | `'hatalı_fiyat'` | Hatalı veri tipi / Sayısal hata | Decimal tipine çevirirken `Error` üretir. **Dikkat:** `Remove Errors` yapılırsa şirketin en çok satan #1 ürünü (`P013 - Kalem Seti`, 413 satır, ₺7,93M ciro) silinir! | `order_details.csv` içindeki 413 işlemin tamamında `8139.73` olduğu doğrulandı → `8139.73` |

### 2.2 `customers.csv` (5 Sorun)

| # | Satır | Kayıt | Kolon | Ham Değer | Hata Kategorisi | Temizlenmezse Ne Olur? | Uygulanan İş Kuralı ve Temiz Değer |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 4 | L12 | `C0011` | `CustomerName` | `'  DENIZ KAYA '` | Baş/son boşluk + tutarsız büyük harf | Raporlarda görsel tutarsızlık ve alfabetik sıralama kayması. | `Text.Trim` + hedefli `Replace Values` → `"Deniz Kaya"` *(Not: Türkçe yerel ayarda `Text.Proper` `I`→`ı` yapabildiği için hedefli değişim güvenli yoldur)* |
| 5 | L22 | `C0021` | `City` | `''` (boş) | Eksik değer / Boş alan | Şehir bazlı raporlarda `(Blank)` etiketi çıkar; müşteri silinirse geçerli siparişleri yetim kalır. | Gruplama kolonu olduğu için `"Bilinmiyor"` atanır |
| 6 | L32 | `C0031` | `Segment` | `'kobi'` | Tutarsız kategori / harf büyüklüğü | Segment kırılımında `"KOBİ"` ve `"kobi"` ayrışabilir (özellikle Power Query/case-sensitive işlemlerde). | Standardizasyon → `"KOBİ"` |
| 7 | L42 | `C0041` | `Email` | `''` (boş) | Eksik değer | Analitik gruplama alanı değildir; zorla metin yazmak yerine isteğe bağlı alan olarak yönetilir. | Boş / `null` bırakılır (müşteri kaydı korunur) |
| 8 | L502 | `C0006` | Tüm satır | `C0006` (2. kopya) | Duplicate kayıt (PK tekrarı) | Power BI'da `customers[CustomerID] 1 → * FactSales[CustomerID]` ilişkisi **kurulamaz** (Many-to-Many hatası verir). | `Table.Distinct(..., {"CustomerID"})` ile tekilleştirilir |

### 2.3 `orders.csv` (5 Sorun)

| # | Satır | Kayıt | Kolon | Ham Değer | Hata Kategorisi | Temizlenmezse Ne Olur? | Uygulanan İş Kuralı ve Temiz Değer |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 9 | L5 | `O00004` | `OrderDate` | `'15/02/2024'` | Tarih formatı farklılığı | `YYYY-MM-DD` bekleyen sistemde/EN-US locale'de `Error` verir. | Çoklu tarih ayrıştırma (`dd/MM/yyyy` → `yyyy-MM-dd`) → `2024-02-15` |
| 10 | L19 | `O00018` | `OrderStatus` | `''` (boş) | Eksik değer | Durum kırılımında boş satır oluşur; 4 adet sipariş satırı (₺61.178,80) vardır, doğrudan silinmemelidir. | İş kuralı: `"Bilinmiyor"` etiketi atanır |
| 11 | L27 | `O00026` | `SalesChannel` | `' web '` | Tutarsız kategori + boşluk | `"Web"` ve `" web "` iki ayrı satış kanalı görünür. | `Text.Trim` + Proper Case → `"Web"` |
| 12 | L37 | `O00036` | `CustomerID` | `'C9999'` | Geçersiz referans (Orphan FK) | `DimCustomers` ilişkisinde `(Blank)` müşteri satırı oluşturur, referans bütünlüğünü bozar. | **Karantina** (`data/quarantine/rejected_records.csv`); bağlı 5 benzersiz + 1 mükerrer detay satırı da kademeli dışlanır *(alternatif: `"Bilinmeyen Müşteri"` dummy kaydı)* |
| 13 | L47 | `O00046` | `OrderDate` | `'31/31/2024'` | Geçersiz tarih | 31. ay yoktur; `Date` dönüşümünde `Error` verir ve `DimCalendar` ilişkisi kurulamaz. | **Karantina** (`data/quarantine/rejected_records.csv`); bağlı 2 detay satırı da kademeli dışlanır |

### 2.4 `order_details.csv` (5 Sorun)

| # | Satır | Kayıt | Kolon | Ham Değer | Hata Kategorisi | Temizlenmezse Ne Olur? | Uygulanan İş Kuralı ve Temiz Değer |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 14 | L17 | `OD000016` | `ProductID` | `'P999'` | Geçersiz referans (Orphan FK) | `DimProducts` ilişkisinde `(Blank)` ürün satırı oluşur, `UnitCost` bulunamadığı için Brüt Kâr yanlış hesaplanır! | **Karantina** (`data/quarantine/rejected_records.csv`); bağlı `O00006` siparişinin diğer geçerli satırı korunur |
| 15 | L27 | `OD000026` | `Quantity` | `'iki'` | Hatalı veri tipi / Sayısal hata | Tam sayıya dönüştürmede `Error` verir. `2 × 751.85 × 0.90 = 1353.33 == LineTotal`! | `"iki"` → `2` (aritmetik doğrulamalı onarım) |
| 16 | L37 | `OD000036` | `DiscountRate` | `''` (boş) | Eksik değer | `0` kabul edilip `LineTotal` yeniden hesaplanırsa ciro ₺2.172,98 şişer! Oysa `1 - (19556.86 / (4 × 5432.46)) = 0.10`. | Aritmetik türetme → `0.10` (`LineTotal = 19556.86` doğrulanır) |
| 17 | L47 | `OD000046` | `LineTotal` | `' '` (yalnızca boşluk) | Boş alan (`" "`) + sayısal hata | Power Query `" "` değerini `null` saymaz; sayıya çevirirken `Error` fırlatır! | `Text.Trim` + yeniden hesaplama: `3 × 6895.40 × (1 - 0.20) = 16548.96` |
| 18 | L9564 | `OD000101` | Tüm satır | `OD000101` (2. kopya) | Duplicate kayıt | `O00036` satırı iki kez sayılır (₺13.785,12 fazladan ciro). | `Table.Distinct(..., {"OrderDetailID"})` ile kaldırılır *(ilk kopya da `O00036` karantinası kapsamında dışlanır)* |

---

## 3. Karantina Günlüğü ve Yeniden Üretilebilirlik

- Tüm dışlanan kayıtlar denetim iziyle birlikte [rejected_records.csv](quarantine/rejected_records.csv) dosyasına yazılır (toplam 12 kayıt: 2 mükerrer + 2 yetim FK + 1 geçersiz tarih + 7 kademeli dışlanan detay satırı).
- Temiz veri seti ve altın KPI referansları istendiği zaman şu iki komutla sıfırdan yeniden üretilebilir ve doğrulanabilir:
  ```bash
  python3 data/scripts/clean_and_prepare_datasets.py
  python3 data/scripts/validate_datasets.py
  ```
- Sayısal mutabakat için üretilen referans metrikler [golden_kpis.json](reference/golden_kpis.json) içinde saklanır.
