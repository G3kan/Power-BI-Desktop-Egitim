# 04 – Kalite Kontrol (Quality Reviewer) Protokolü

Bu doküman, her fazın sonunda ve özellikle **FAZ 9 (Teknik ve Pedagojik Kalite Kontrolü)** aşamasında uygulanacak zorunlu doğrulama kriterlerini tanımlar. Hiçbir eksik kapatılmadan ilgili faz/modül "tamamlandı" kabul edilmez.

---

## 1. Veri Seti Doğrulama Kriterleri (FAZ 2 & FAZ 9)

| # | Kontrol | Beklenen Sonuç | Doğrulama Yöntemi |
| :--- | :--- | :--- | :--- |
| D1 | 6 ana CSV dosyası (`raw/` ve `clean/`) mevcut ve UTF-8 | Hata yok, bozuk Türkçe karakter yok | `validate_datasets.py` |
| D2 | `clean/` PK benzersizliği (`CustomerID`, `ProductID`, `RegionID`, `OrderID`, `OrderDetailID`, `Date`) | %100 benzersiz (0 duplicate) | `validate_datasets.py` |
| D3 | `clean/` Referential Integrity | 0 yetim FK (`OrderDetails -> Orders -> Customers/Regions/Calendar`, `OrderDetails -> Products`) | `validate_datasets.py` |
| D4 | `clean/` Takvim sürekliliği | `2024-01-01` – `2025-12-31` arası tam 731 gün, boşluk yok | `validate_datasets.py` |
| D5 | `clean/` Sayısal ve tarih mantığı | `Quantity > 0`, `0 <= DiscountRate <= 1`, `UnitPrice > UnitCost > 0`, tüm `OrderDate` değerleri takvim aralığında | `validate_datasets.py` |
| D6 | `raw/` Kasıtlı hata kapsamı | 8 zorunlu hata kategorisinin tamamı mevcut ve `DATA_QUALITY_ISSUES.md` ile birebir eşleşiyor | `validate_datasets.py` |
| D7 | Altın KPI Referans Değerleri | Toplam Satış, Brüt Kâr, Kâr Marjı, Sipariş Sayısı, Müşteri Sayısı, YoY ve kategori kırılımları deterministik JSON/MD çıktısıyla sabitlenmiş | `validate_datasets.py` |

---

## 2. Teknik Doğruluk Kriterleri (FAZ 3–7 & FAZ 9)

| # | Kontrol | Beklenen Sonuç |
| :--- | :--- | :--- |
| T1 | Power BI Desktop kapsam kısıtı | Power BI Service, Fabric, online workspace veya bulut yayını anlatılmıyor |
| T2 | Güncel arayüz terminolojisi | *Table view*, *Model view*, *Report view*, *DAX query view*, *Semantic model*, Matrix *Layout > Freeze > Row headers* güncel Microsoft Learn ile uyumlu |
| T3 | Power Query M kodu sözdizimi | Tüm `let ... in` blokları, fonksiyon adları (`Table.NestedJoin`, `Table.UnpivotOtherColumns` vb.) ve kolon adları veri setleriyle birebir uyumlu |
| T4 | DAX formül mantığı ve sözdizimi | Tüm 19 zorunlu DAX fonksiyonu doğru sözdiziminde, kolon/tablo adları `FactSales`, `DimProducts`, `DimCustomers`, `DimRegions`, `DimCalendar` ile %100 tutarlı |
| T5 | Beklenen sayısal sonuç doğrulaması | Modüllerde verilen tüm örnek hesap sonuçları, FAZ 2 altın referans değerleriyle uyuşuyor |
| T6 | Kaynak bağlantıları | Her modülün sonunda geçerli, güncel Microsoft Learn bağlantıları bulunuyor |

---

## 3. Pedagojik Kalite Kriterleri (FAZ 3–7 & FAZ 9)

| # | Kontrol | Beklenen Sonuç |
| :--- | :--- | :--- |
| P1 | 14 zorunlu modül bölümü | Her bir modülde 14 standart bölümün tamamı eksiksiz mevcut |
| P2 | Derinlik kontrolü | Hiçbir konu yüzeysel geçilmemiş; özellikle `CALCULATE`, Context Transition, Query Folding, Star Schema, Cardinality derinlemesine açıklanmış |
| P3 | 7 soruluk açıklama modeli | Ne, neden, hangi problem, nasıl, alternatif, yanlış uygulama sonucu, gerçek proje kullanımı kapsanmış |
| P4 | Başlangıç düzeyi anlaşılırlık | İngilizce teknik terimler korunmuş ve sade Türkçe ile örneklenerek açıklanmış; konu atlaması yok |
| P5 | Alıştırma ve kontrol soruları | Her modülde çözümlü uygulama alıştırması ve açıklamalı öğrenme kontrol soruları mevcut |

---

## 4. HTML Platformu ve GitHub Pages Doğrulama Kriterleri (FAZ 8–10)

| # | Kontrol | Beklenen Sonuç |
| :--- | :--- | :--- |
| U1 | Bağlantı bütünlüğü | `index.html` ve 19 modül arası tüm göreli bağlantılar (CSS, JS, modül linkleri, CSV linkleri) 0 kırık bağlantı ile çalışıyor |
| U2 | `file://` uyumluluğu | CORS gerektiren `fetch()` kullanılmamış; doğrudan tarayıcıda açıldığında navigasyon, arama, ilerleme, kopyalama ve Mermaid diyagramları çalışıyor |
| U3 | Responsive görünüm | Masaüstü (1440px), tablet (768px) ve mobil (375px) ekranlarda taşma, bozuk tablo veya erişilemeyen menü yok |
| U4 | Etkileşimli özellikler | Kod kopyalama, açılır kavram/çözüm kutuları, arama filtresi, `localStorage` tamamlama takibi, quiz geri bildirimi hatasız çalışıyor |
| U5 | GitHub Pages hazırlığı | `.nojekyll`, `README.md`, `LICENSE` ve temiz repo yapısı hazır; kullanıcı onayı alınmadan push yapılmamış |
