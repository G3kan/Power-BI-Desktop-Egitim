# 02 – Ayrıntılı Eğitim Müfredatı Planı (19 Modül)

## 1. Her Modül İçin Zorunlu 14 Bölümlü İçerik Standardı

Aşağıdaki 14 bölüm **her bir modülde eksiksiz** yer alacaktır:

1. **Öğrenme Hedefleri:** Modül sonunda öğrencinin somut olarak yapabileceği 4–6 ölçülebilir çıktı.
2. **Konuya Giriş ve Kavramsal Açıklama:** İngilizce teknik terim + Türkçe karşılığı + temel mimari mantık.
3. **Neden Bu Özelliğe İhtiyaç Duyulur? (Problem & Alternatifler):** Özelliğin çözdüğü somut problem ve alternatif yöntemlerle karşılaştırma tablosu.
4. **Gerçek Hayattan Örnek:** *Anadolu Perakende A.Ş.* yönetim/analist iş senaryosu üzerinden somut kullanım.
5. **Power BI Desktop Üzerinde Adım Adım Uygulama:** Güncel Power BI Desktop (2025/2026) şerit (Ribbon), görünüm ve menü adlarıyla adım adım yönerge.
6. **Kullanılacak Örnek Veri Seti:** İlgili CSV dosyası, kolon listesi ve örnek satır önizlemesi.
7. **İşlemlerin Teknik Açıklaması:** Arka plandaki mekanizma (M dili karşılıkları, VertiPaq depolama davranışı, DAX evaluation context adımları vb.).
8. **Öncesi ve Sonrası Karşılaştırması:** İşlem öncesi ham/hatalı durum ile işlem sonrası beklenen sonuçların yan yana tablo ve metrik karşılaştırması.
9. **Sık Yapılan Hatalar:** Yeni başlayanların ve orta seviye kullanıcıların düştüğü tuzaklar ile bunların yol açtığı yanlış sonuçlar.
10. **Hataların Nasıl Tespit Edileceği ve Düzeltileceği:** Kontrol yöntemleri (Column Quality/Profile, DAX Query View, Performance Analyzer, kaynak çapraz kontrolü) ve adım adım onarım.
11. **Uygulama Alıştırması:** En az 1 adet (ileri modüllerde 2 adet) doğrudan proje veri setiyle çözülecek görev.
12. **Alıştırmanın Çözümü:** Açılır (`<details>`) alan içinde adım adım çözüm, M/DAX kodu ve beklenen sayısal sonuç.
13. **Öğrenme Kontrol Soruları:** 4–5 adet açıklamalı çoktan seçmeli/senaryo sorusu.
14. **Bir Sonraki Modüle Geçiş ve Resmi Kaynaklar:** Sonraki modülle kavramsal köprü + ilgili **Microsoft Learn** resmi dokümantasyon bağlantıları.

---

## 2. Güncel Power BI Desktop Arayüz Terminolojisi (Doğrulama Notu)

Eski veya kullanımdan kaldırılmış isimler güncel gibi kullanılmayacaktır:
- Sol gezinme çubuğu görünümleri: **Report view**, **Table view** *(eski adı: Data view)*, **Model view**, **DAX query view**.
- Veri modeli terimi: **Semantic model** *(eski adı: Dataset — yalnızca geçiş farkındalığı için dipnotla anılır)*.
- Power Query Editor ayrı bir ETL penceresi olarak **Home > Transform data** üzerinden açılır.
- Matrix satır başlığı sabitleme: **Format visual > Layout > Freeze > Row headers** (güncel Power BI Desktop özelliği).
- Performans inceleme: **View > Performance analyzer** + **DAX query view** (`EVALUATE`, `INFO.VIEW.*`).

---

## 3. 19 Modüllük Detaylı Müfredat Haritası

### Bölüm A – Temeller ve Power Query / ETL (FAZ 3)

| Modül | Başlık | Dosya Adı | Kapsanan Temel Kavramlar ve Araçlar | Kullanılan Veri Seti |
| :--- | :--- | :--- | :--- | :--- |
| **Modül 1** | Power BI Desktop Arayüzü ve Temel Kavramlar | `modul-01-arayuz-ve-temel-kavramlar.html` | BI (Business Intelligence) nedir, Excel vs Power BI farkı, 4 ana görünüm (*Report view*, *Table view*, *Model view*, *DAX query view*), Ribbon, Fields/Data & Visualizations & Filters panelleri, `.pbix` dosya yapısı, VertiPaq bellek içi motoruna giriş, proje iş senaryosu tanıtımı. | Proje genel bakış (tüm 6 tablo özeti) |
| **Modül 2** | Veri Kaynakları ve Power Query Editor | `modul-02-veri-kaynaklari-ve-power-query.html` | **Get Data > Text/CSV**, dosya kodlaması (UTF-8), ayırıcı (Delimiter), Locale (Bölgesel Ayarlar: ondalık virgül/nokta, tarih yorumlama), Power Query Editor arayüzü (Queries pane, Formula Bar, Query Settings), **Extract → Transform → Load (ETL)** mimarisi, veri tiplerinin belirlenmesi (*Changed Type* adımı ve *Using Locale*), `Csv.Document`, `Table.PromoteHeaders`, `Table.TransformColumnTypes`. | `raw/Customers.csv`, `raw/Products.csv`, `raw/Orders.csv` |
| **Modül 3** | Veri Temizleme ve Veri Kalitesi | `modul-03-veri-temizleme-ve-veri-kalitesi.html` | **Column Quality**, **Column Distribution**, **Column Profile** (tüm veri seti için *based on entire data set*), **Null** vs boş metin (`""`) vs boşluk (`"   "`), Trim & Clean, tutarsız metin standardizasyonu (Capitalize Each Word, Lowercase, **Replace Values**), **Remove Duplicates** (tek kolon vs çoklu kolon + sıralama önemi), hatalı veri tipi ve sayısal anomalilerin temizlenmesi (negatif miktar, >1 indirim oranı, hatalı tarih formatları), `Table.ReplaceValue`, `Table.Distinct`, `Table.SelectRows`. | `raw/Customers.csv`, `raw/Products.csv`, `raw/OrderDetails.csv`, `raw/Orders.csv`, `raw/Regions.csv` |
| **Modül 4** | Power Query Dönüşümleri | `modul-04-power-query-donusumleri.html` | **Split Column** (By Delimiter / Number of Characters — `CustomerName` ad/soyad ayrıştırma), **Merge Columns**, **Group By** (Temel & Gelişmiş özetleme), **Unpivot Columns** / **Unpivot Other Columns** ve **Pivot Column**, **Conditional Column** (ör. fiyat segmenti, indirim bandı), **Custom Column** (M dili ile brüt tutar / net tutar / kâr hesabı), `Table.SplitColumn`, `Table.CombineColumns`, `Table.Group`, `Table.UnpivotOtherColumns`, `Table.Pivot`, `Table.AddColumn`. | `raw/customers.csv`, `raw/products.csv`, `raw/order_details.csv`, `raw/transform_practice/regional_targets_wide.csv` |
| **Modül 5** | Append ve Merge Queries | `modul-05-append-ve-merge-queries.html` | **Append Queries** (dikey birleştirme — kolon adı eşleşmesi ve şema kayması riski), **Merge Queries** (yatay birleştirme — 6 Join türü: *Left Outer*, *Right Outer*, *Full Outer*, *Inner*, *Left Anti*, *Right Anti*), **Left Anti Join** ile yetim (orphan) kayıt tespiti (`C9999`, `P999`)! `order_details` + `orders` birleştirerek `FactSales` oluşturma, **Enable Load** kapatma (staging queries), **Reference Query** vs **Duplicate Query** farkı, `Table.Combine`, `Table.NestedJoin`, `Table.ExpandTableColumn`. | `raw/orders.csv`, `raw/order_details.csv`, `raw/append_practice/orders_2025_dec_extra.csv`, `raw/customers.csv`, `raw/products.csv`, `raw/regions.csv` |
| **Modül 6** | ETL Pipeline ve Applied Steps | `modul-06-etl-pipeline-ve-applied-steps.html` | Uçtan uca **Extract → Transform → Load** boru hattı tasarımı, **Applied Steps** yaşam döngüsü (adım sırasının performansa ve doğruluğa etkisi, adım yeniden adlandırma ve açıklama ekleme), **Advanced Editor** ile tam M betiği okuma (`let ... in ...`), **Query Dependencies** diyagramı, **Query Folding** kavramı (CSV kaynaklarında neden kısıtlı olduğu, SQL/veritabanı kaynaklarında nasıl çalıştığı ve adım sırasının folding'i nasıl bozduğu), **Refresh** mantığı (Import modunda tam yenileme, *Include in report refresh* ayarı), klasör/parametre ile dosya yolu yönetimi. | Tüm 6 ham CSV + dönüştürülmüş 5 model sorgusu |

### Bölüm B – Veri Modelleme ve İlişkiler (FAZ 4)

| Modül | Başlık | Dosya Adı | Kapsanan Temel Kavramlar ve Araçlar | Kullanılan Veri Seti |
| :--- | :--- | :--- | :--- | :--- |
| **Modül 7** | Veri Modelleme ve Star Schema | `modul-07-veri-modelleme-ve-star-schema.html` | Tek düz tablo (Flat Table) neden yetersizdir, OLTP (3NF) vs OLAP (**Star Schema** ve **Snowflake Schema**) karşılaştırması, VertiPaq sütun bazlı sıkıştırma mantığı, `Orders` + `OrderDetails` -> `FactSales` yıldız şema mimarisi, **Model view** diyagram düzenleme, alan gizleme (*Hide in report view*), Display Folder kullanımı. | `clean/` tüm 6 tablo (birleştirilmiş `FactSales` + 4 Dimension) |
| **Modül 8** | Tablolar Arası İlişkiler ve Cardinality | `modul-08-tablolar-arasi-iliskiler-ve-cardinality.html` | **Cardinality** türleri: *One-to-Many (`1:*`)*, *Many-to-One (`*:1`)*, *One-to-One (`1:1`)*, *Many-to-Many (`*:*`)*; **Cross-filter Direction** (*Single* vs *Both* ve *Both* tehlikeleri); **Active Relationship** (`DimRegions[RegionID] -> FactSales[RegionID]`) vs **Inactive Relationship** (`DimRegions[RegionID] -> DimCustomers[RegionID]`); belirsiz (ambiguous) elmas ilişki yolu; **Yanlış ilişki kurulduğunda çift sayım, hatalı toplam ve kırık filtreleme deneyleri**; *Referential Integrity* ve boş `(Blank)` satır oluşumu (`C9999`, `P999`). | `clean/` veri modeli |
| **Modül 9** | Fact ve Dimension Tabloları | `modul-09-fact-ve-dimension-tablolari.html` | **Fact Table** (Olay/İşlem tablosu) tasarımı ve **Granularity (Taneciklik/Tane Düzeyi)** kuralı, Additive / Semi-Additive / Non-Additive metrikler, Degenerate Dimension (`OrderID`), **Dimension Table** (Boyut tablosu) tasarımı, Surrogate Key vs Natural Key, hiyerarşi oluşturma (`Category > SubCategory > ProductName`, `RegionName > City`), *Orders* ve *OrderDetails* ayrı bırakıldığında oluşan header-detail çift sayım tuzağı (ör. sipariş bazlı tutar/kargo tekrarı). | `clean/` veri modeli (`FactSales`, `DimCustomers`, `DimProducts`, `DimRegions`, `DimCalendar`) |

### Bölüm C – DAX ve Analitik Hesaplamalar (FAZ 5)

| Modül | Başlık | Dosya Adı | Kapsanan Temel Kavramlar ve Araçlar | Kullanılan Veri Seti |
| :--- | :--- | :--- | :--- | :--- |
| **Modül 10** | DAX Temelleri ve Measure | `modul-10-dax-temelleri-ve-measure.html` | **DAX (Data Analysis Expressions)** nedir, **Implicit Measure** vs **Explicit Measure** (neden her zaman Explicit Measure yazılır), **Calculated Column** vs **Measure** farkı (bellek, hesaplama zamanı, kullanım alanı), özel `_Measures` (ölçü tablosu) oluşturma; Temel fonksiyonların derinlemesine incelemesi: `SUM`, `AVERAGE`, `COUNTROWS`, `DISTINCTCOUNT`, `DIVIDE`, `IF`, `SWITCH` (her biri için sözdizimi, parametreler, senaryo, beklenen sonuç, benzer fonksiyon farkı). | `clean/` Star Schema modeli |
| **Modül 11** | DAX İleri Seviye Hesaplamalar ve Context | `modul-11-dax-ileri-seviye-ve-context.html` | DAX'ın kalbi: **Row Context**, **Filter Context** ve **Context Transition** (görsel şemalar ve adım adım değerlendirme izleme); **Iterator** fonksiyonları (`SUMX`, `AVERAGEX`) ve satır bağlamı + `RELATED` / `RELATEDTABLE`; **`CALCULATE`** derinlemesine analiz (filtre ekleme, filtre üzerine yazma, filtre kaldırma, Context Transition tetikleme — ör. `OrderStatus = "Tamamlandı"` Net Gerçekleşen Satış); `FILTER` (ne zaman tablo yerine sütun filtresi kullanılmalı), `ALL`, `ALLEXCEPT`, `REMOVEFILTERS` (karşılaştırmalı pay/yüzde hesapları), `SELECTEDVALUE`, `USERELATIONSHIP` (aktif olmayan `DimRegions -> DimCustomers` ilişkisi ile bölgeye kayıtlı müşteri sayımı). | `clean/` Star Schema modeli |
| **Modül 12** | Tarih Tablosu ve Time Intelligence | `modul-12-tarih-tablosu-ve-time-intelligence.html` | Neden özel bir **Date / Calendar** tablosu zorunludur? *Auto Date/Time* neden kapatılmalıdır? **Mark as date table** ayarı, `Calendar.csv` vs DAX `CALENDAR` / `CALENDARAUTO` karşılaştırması, **Sort by Column** (`MonthName` -> `MonthNumber`, `DayName` -> `DayOfWeek`); Time Intelligence fonksiyonları: `TOTALYTD`, `SAMEPERIODLASTYEAR`, `DATEADD`, `DATESYTD`, `PREVIOUSMONTH`; YoY (Yıldan Yıla) büyüme tutarı ve yüzdesi, Kümülatif YTD satış, kısmi dönem (incomplete period) karşılaştırma tuzağı. | `clean/Calendar.csv` + `FactSales` |

### Bölüm D – Görselleştirme, Dashboard ve Etkileşim (FAZ 6)

| Modül | Başlık | Dosya Adı | Kapsanan Temel Kavramlar ve Araçlar | Kullanılan Veri Seti |
| :--- | :--- | :--- | :--- | :--- |
| **Modül 13** | Power BI Görselleştirmeleri | `modul-13-power-bi-gorsellestirmeleri.html` | Veri türüne ve iş sorusuna göre doğru görsel seçimi matrisi: **Card / New Card visual** (KPI'lar), **Line & Area Chart** (aylık satış trendi), **Clustered Bar / Column Chart** (kategori performansı, en çok satan ürünler — neden yatay bar?), **Donut/Pie** kullanım sınırları, **Waterfall / Combo Chart** (satış + kâr marjı % çift eksen), **Treemap / Scatter Chart** (ürün hacim-marj matrisi), **Filled Map / Map** (bölgesel satış — Data Category ayarı). | Temiz Star Schema + Modül 10–12 ölçüleri |
| **Modül 14** | Dashboard Tasarımı ve Etkileşimler | `modul-14-dashboard-tasarimi-ve-etkilesimler.html` | Yönetici Dashboard tasarım ilkeleri (Z-okuma düzeni, görsel hiyerarşi, 5 saniye kuralı, renk teorisi ve erişilebilir kontrast, tema JSON dosyası), tüm zorunlu dashboard bileşenlerinin inşası: **Toplam Satış, Toplam Sipariş, Toplam Müşteri, Brüt Kâr, Kâr Marjı, Aylık Satış Trendi, Bölgesel Satış, En Çok Satan Ürünler, Kategori Performansı, Müşteri Segmentleri**; **Bookmarks**, **Selection Pane** ve **Buttons** (görünüm değiştirici / filtre sıfırlama butonu). | Tam proje modeli |
| **Modül 15** | Matrix, Table, Slicer, Drill Down, Drill Through, Tooltip ve Conditional Formatting | `modul-15-matris-tablo-slicer-drill-tooltip-cf.html` | **Table** vs **Matrix** (satır/sütun hiyerarşileri, Stepped Layout, Subtotals), **Slicer** türleri (Tile/Button, Dropdown, Between tarih aralığı, Sync Slicers), **Drill Down** (tek seviye inme vs *Expand all down one level* farkı), **Drill Through** detay sayfası oluşturma (Müşteri/Ürün detay sayfası + otomatik Geri butonu), **Report Page Tooltip** (özel mikro-grafikli araç ipucu sayfası), **Conditional Formatting** (arka plan renk ölçeği, veri çubukları, KPI simgeleri ve DAX kuralına bağlı dinamik biçimlendirme). | Tam proje modeli |
| **Modül 16** | Görsel Başlıklarının ve Uygun Tablo/Matris Alanlarının Sabitlenmesi, Filtrelerin ve Görsel Etkileşimlerin Yönetimi | `modul-16-baslik-sabitleme-filtre-ve-etkilesim-yonetimi.html` | **Görsel Başlıkları (Visual Header & Title):** Dinamik DAX başlıkları, sabit yükseklik/konum, Visual Header ikonlarının tek tek yönetimi (gereksiz ikonları kapatma, bilgi ipucu ekleme, hizalama ve kilitleme *Lock objects*); **Tablo ve Matris Alanlarının Sabitlenmesi:** Matrix görselinde **Layout > Freeze > Row headers** ile yatay kaydırmada satır başlıklarını sabitleme, dikey kaydırmada sütun başlıklarının sabit kalması, **Auto-size width = Off** ile sütun genişliği sabitleme ve *Word wrap* yönetimi; **Filtre Yönetimi:** Visual-level, Page-level, Report-level ve Drill-through filtre kapsamları, filtre kilitleme (**Lock filter**) ve gizleme (**Hide filter**), **Sync Slicers** yönetimi; **Görsel Etkileşimler:** **Format > Edit interactions** (*Filter*, *Highlight*, *None*) ile KPI kartlarının ve trend grafiklerinin istenmeyen çapraz vurgulamadan korunması. | Tam proje modeli |

### Bölüm E – Kalite Kontrol, Performans ve Bitirme Projesi (FAZ 7)

| Modül | Başlık | Dosya Adı | Kapsanan Temel Kavramlar ve Araçlar | Kullanılan Veri Seti |
| :--- | :--- | :--- | :--- | :--- |
| **Modül 17** | Veri Modeli ve Rapor Kalite Kontrolü | `modul-17-veri-modeli-ve-rapor-kalite-kontrolu.html` | 10 maddelik kurumsal QA denetim protokolü: (1) Eksik değer oranı, (2) Duplicate oranı, (3) Anahtar benzersizliği, (4) Referential Integrity (`(Blank)` tespiti), (5) Veri tipi uyumluluğu, (6) Tarih tutarlılığı, (7) Negatif/anlamsız değerler, (8) Toplamların kaynak CSV ile mutabakatı (reconciliation), (9) DAX ölçülerinin **DAX Query View** (`EVALUATE`, `SUMMARIZECOLUMNS`) ile doğrulanması, (10) Görsel sonuçlarının çapraz kontrolü. Her kontrol için *Beklenen Sonuç* ve *Başarısızlıkta Aksiyon Planı* tablosu. | `raw/` vs `clean/` karşılaştırmalı denetim |
| **Modül 18** | Performans Optimizasyonu | `modul-18-performans-optimizasyonu.html` | **Performance Analyzer** kullanımı (DAX Query, Visual Display, Other sürelerinin okunması), **VertiPaq** bellek sıkıştırma ilkeleri (kardinalite azaltma, gereksiz kolonları kaldırma, tarih/saat ayrıştırma, *Auto Date/Time* kapatma, sayısal veri tipi seçimi), DAX optimizasyonu (`VAR` değişken kullanımı, `FILTER(Table, ...)` yerine sütun filtresi, `DIVIDE` vs `/`, gereksiz iterator'lerden kaçınma), görsel yoğunluğu optimizasyonu (sayfa başına görsel limiti, çift yönlü ilişkilerden kaçınma), **DAX Query View** ile `INFO.VIEW.COLUMNS()` / `INFO.VIEW.TABLES()` model incelemesi. | Tam proje modeli |
| **Modül 19** | Baştan Sona Bitirme Projesi | `modul-19-bitirme-projesi.html` | Sıfırdan eksiksiz *Anadolu Perakende A.Ş. Yönetici Satış ve Kârlılık Analizi* `.pbix` projesi: (1) Ham 6 CSV'nin alınması, (2) Power Query ETL pipeline'ının kurulması, (3) Star Schema + Active/Inactive ilişkilerin kurulması, (4) 15+ temel ve ileri DAX ölçüsünün yazılması, (5) 3 sayfalık etkileşimli rapor (Yönetici Özeti, Ürün & Kategori Kârlılığı, Müşteri & Bölge Detayı + Tooltip/Drill Through), (6) 10 maddelik QA mutabakatı ve Performance Analyzer onayı, (7) Referans doğrulama rakamları kontrol listesi. | `raw/` 6 CSV -> temiz model -> `clean/` ile sayısal mutabakat |

---

## 4. Zorunlu Kavram Kapsam Matrisi (Sıfır Eksik Kontrolü)

### 4.1 Power Query & ETL (18/18 Kavram)
- Veri içe aktarma (M2) • Veri tipleri (M2, M3) • Null ve boş değerler (M3) • Duplicate kayıtlar (M3) • Replace Values (M3) • Split Column (M4) • Merge Columns (M4) • Group By (M4) • Pivot ve Unpivot (M4) • Conditional Column (M4) • Custom Column (M4) • Append Queries (M5) • Merge Queries (M5) • Reference vs Duplicate Query (M5, M6) • Applied Steps (M6) • Query Dependencies (M6) • Query Folding (M6) • Refresh mantığı (M6).

### 4.2 Veri Modelleme (8/8 Kavram)
- Star Schema (M7) • Fact & Dimension (M7, M9) • One-to-Many (M8) • Many-to-Many (M8) • Active Relationship (M8) • Inactive Relationship (M8, M11) • Cardinality (M8) • Cross-filter Direction (M8) • Yanlış ilişkide çift sayım/hatalı toplam/filtreleme sorunları (M8, M9).

### 4.3 DAX Fonksiyonları ve Context (19/19 Fonksiyon + 3 Context Kavramı)
- **Modül 10:** `SUM`, `AVERAGE`, `COUNTROWS`, `DISTINCTCOUNT`, `DIVIDE`, `IF`, `SWITCH`
- **Modül 11:** `CALCULATE`, `FILTER`, `ALL`, `ALLEXCEPT`, `REMOVEFILTERS`, `SUMX`, `AVERAGEX`, `RELATED`, `RELATEDTABLE`, `SELECTEDVALUE` *(+ `USERELATIONSHIP` destekleyici)* + **Row Context**, **Filter Context**, **Context Transition**
- **Modül 12:** `SAMEPERIODLASTYEAR`, `TOTALYTD` *(+ `DATEADD`, `DATESYTD`, `PREVIOUSMONTH` karşılaştırmalı)*

### 4.4 Dashboard & Görselleştirme (Tüm Zorunlu KPI & Özellikler)
- KPI'lar: Toplam Satış, Toplam Sipariş, Toplam Müşteri, Brüt Kâr, Kâr Marjı (M10, M13, M14, M19)
- Görseller: Aylık Satış Trendi, Bölgesel Satış, En Çok Satan Ürünler, Kategori Performansı, Müşteri Segmentleri (M13, M14, M19)
- Etkileşimler: Slicer, Filtreler, Drill Down, Drill Through, Tooltip, Bookmarks, Buttons, Conditional Formatting, Edit Interactions, Visual Header & Matrix Freeze Row Headers (M14, M15, M16).

---

## 5. Resmi Microsoft Learn Kaynak Planı

Her modül sonunda ilgili resmi Microsoft Learn sayfalarına doğrudan bağlantılar verilecektir:
- Power BI Desktop genel bakış & görünümler: `https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started`
- Power Query & M dili referansı: `https://learn.microsoft.com/en-us/power-query/` ve `https://learn.microsoft.com/en-us/powerquery-m/`
- Star Schema & veri modelleme rehberi: `https://learn.microsoft.com/en-us/power-bi/guidance/star-schema`
- Model ilişkileri & çift yönlü filtreleme: `https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand` ve `https://learn.microsoft.com/en-us/power-bi/guidance/relationships-bidirectional-filtering`
- DAX fonksiyon referansı & DAX Query View: `https://learn.microsoft.com/en-us/dax/` ve `https://learn.microsoft.com/en-us/power-bi/transform-model/dax-query-view`
- Tarih tabloları & Time Intelligence: `https://learn.microsoft.com/en-us/power-bi/guidance/model-date-tables`
- Görselleştirmeler, Matrix Freeze, Edit Interactions, Bookmarks: `https://learn.microsoft.com/en-us/power-bi/visuals/` ve `https://learn.microsoft.com/en-us/power-bi/create-reports/service-reports-visual-interactions`
- Optimizasyon rehberi & Performance Analyzer: `https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization` ve `https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-performance-analyzer`
