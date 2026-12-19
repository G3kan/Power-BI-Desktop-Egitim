/* ==========================================================================
   Power BI Desktop Eğitim Platformu – Modül Meta Verileri ve Arama İndeksi
   Not: file:// protokolünde CORS hatası olmadan çalışması için JS sabiti
   olarak tanımlanmıştır.
   ========================================================================== */

window.PBI_MODULES = [
  {
    id: 1,
    slug: "modul-01-arayuz-ve-temel-kavramlar.html",
    group: "Bölüm 1: Temeller & Power Query (ETL)",
    title: "Power BI Desktop Arayüzü ve Temel Kavramlar",
    duration: "35 dk",
    ready: true,
    summary: "4 güncel görünüm (Report, Table, Model, DAX Query View), Semantic Model, VertiPaq motoru ve profesyonel başlangıç ayarları.",
    tags: ["Arayüz", "VertiPaq", "Semantic Model"],
    keywords: "arayüz report view table view model view dax query view semantic model vertipaq pbix ribbon başlangıç"
  },
  {
    id: 2,
    slug: "modul-02-veri-kaynaklari-ve-power-query.html",
    group: "Bölüm 1: Temeller & Power Query (ETL)",
    title: "Veri Kaynakları ve Power Query Editor",
    duration: "45 dk",
    ready: true,
    summary: "Text/CSV içe aktarma, UTF-8 kodlama, Delimiter, Using Locale (en-US) ile ondalık koruması ve temel M kodu.",
    tags: ["Text/CSV", "Using Locale", "M Dili"],
    keywords: "csv get data text/csv power query editor etl extract transform load locale utf-8 delimiter changed type m dili Csv.Document"
  },
  {
    id: 3,
    slug: "modul-03-veri-temizleme-ve-veri-kalitesi.html",
    group: "Bölüm 1: Temeller & Power Query (ETL)",
    title: "Veri Temizleme ve Veri Kalitesi",
    duration: "55 dk",
    ready: true,
    summary: "Column Quality/Distribution/Profile, null vs boşluk, Remove Duplicates, Replace Values ve 18 gerçek ham anomali onarımı.",
    tags: ["Veri Kalitesi", "Duplicates", "Null/Trim"],
    keywords: "veri temizleme null boşluk trim clean duplicate remove duplicates replace values column quality profile distribution hatalı fiyat iki tarih formatı"
  },
  {
    id: 4,
    slug: "modul-04-power-query-donusumleri.html",
    group: "Bölüm 1: Temeller & Power Query (ETL)",
    title: "Power Query Dönüşümleri",
    duration: "55 dk",
    ready: true,
    summary: "Split Column, Merge Columns, Group By, Unpivot Other Columns / Pivot Column, Conditional Column ve Custom Column.",
    tags: ["Unpivot/Pivot", "Group By", "Custom Column"],
    keywords: "split column merge columns group by unpivot pivot conditional column custom column m dili Table.Group Table.UnpivotOtherColumns"
  },
  {
    id: 5,
    slug: "modul-05-append-ve-merge-queries.html",
    group: "Bölüm 1: Temeller & Power Query (ETL)",
    title: "Append ve Merge Queries",
    duration: "50 dk",
    ready: true,
    summary: "Append Queries, 6 Join türü, Left Anti Join ile yetim FK (C9999, P999) tespiti, FactSales inşası ve Reference vs Duplicate.",
    tags: ["Append", "Merge / 6 Join", "Left Anti"],
    keywords: "append queries merge queries join left outer inner left anti orphan fk yetim kayıt reference duplicate query enable load FactSales Table.Combine Table.NestedJoin"
  },
  {
    id: 6,
    slug: "modul-06-etl-pipeline-ve-applied-steps.html",
    group: "Bölüm 1: Temeller & Power Query (ETL)",
    title: "ETL Pipeline ve Applied Steps",
    duration: "50 dk",
    ready: true,
    summary: "Parametrik klasör (pDataFolder), Applied Steps belgeleme, Advanced Editor (let..in), Query Dependencies, Query Folding ve Refresh.",
    tags: ["ETL Pipeline", "Query Folding", "Parametre"],
    keywords: "etl pipeline applied steps advanced editor query dependencies query folding refresh parametre klasör include in report refresh let in"
  },
  {
    id: 7,
    slug: "modul-07-veri-modelleme-ve-star-schema.html",
    group: "Bölüm 2: Veri Modelleme & Star Schema",
    title: "Veri Modelleme ve Star Schema",
    duration: "45 dk",
    ready: true,
    summary: "Flat Table vs Snowflake vs Star Schema, VertiPaq filtre yayılımı, Waterfall yerleşimi, FK gizleme ve Display Folders.",
    tags: ["Star Schema", "Model View", "Alan Hijyeni"],
    keywords: "veri modelleme star schema snowflake flat table vertipaq model view display folder hide"
  },
  {
    id: 8,
    slug: "modul-08-tablolar-arasi-iliskiler-ve-cardinality.html",
    group: "Bölüm 2: Veri Modelleme & Star Schema",
    title: "Tablolar Arası İlişkiler ve Cardinality",
    duration: "55 dk",
    ready: true,
    summary: "1:*, *:*, Active vs Inactive elmas yol çözümü, Single vs Both Cross-filter, çift sayım ve (Blank) satır deneyleri.",
    tags: ["Cardinality", "Active/Inactive", "Cross-filter"],
    keywords: "ilişkiler cardinality one-to-many many-to-many active inactive cross-filter direction single both çift sayım referential integrity blank"
  },
  {
    id: 9,
    slug: "modul-09-fact-ve-dimension-tablolari.html",
    group: "Bölüm 2: Veri Modelleme & Star Schema",
    title: "Fact ve Dimension Tabloları",
    duration: "45 dk",
    ready: true,
    summary: "Granularity kuralı, Additive / Semi-Additive / Non-Additive metrikler, Degenerate Dimension, Hiyerarşiler ve başlık-detay tuzağı.",
    tags: ["Fact/Dim", "Granularity", "Hiyerarşi"],
    keywords: "fact dimension granularity surrogate key natural key degenerate dimension hiyerarşi additive"
  },
  {
    id: 10,
    slug: "modul-10-dax-temelleri-ve-measure.html",
    group: "Bölüm 3: DAX & Time Intelligence",
    title: "DAX Temelleri ve Measure",
    duration: "55 dk",
    ready: true,
    summary: "Calculated Column vs Measure, Explicit Measure, _Measures tablosu ve 7 temel DAX fonksiyonu (SUM, AVERAGE, COUNTROWS, DISTINCTCOUNT, DIVIDE, IF, SWITCH).",
    tags: ["Explicit Measure", "DIVIDE", "SWITCH"],
    keywords: "dax measure calculated column implicit explicit SUM AVERAGE COUNTROWS DISTINCTCOUNT DIVIDE IF SWITCH"
  },
  {
    id: 11,
    slug: "modul-11-dax-ileri-seviye-ve-context.html",
    group: "Bölüm 3: DAX & Time Intelligence",
    title: "DAX İleri Seviye Hesaplamalar ve Context",
    duration: "70 dk",
    ready: true,
    summary: "Row Context, Filter Context, Context Transition, 4 senaryolu CALCULATE, SUMX/AVERAGEX, RELATED/RELATEDTABLE, FILTER, ALL/ALLEXCEPT/REMOVEFILTERS, SELECTEDVALUE.",
    tags: ["CALCULATE", "Context", "SUMX / ALL"],
    keywords: "CALCULATE FILTER ALL ALLEXCEPT REMOVEFILTERS SUMX AVERAGEX RELATED RELATEDTABLE SELECTEDVALUE USERELATIONSHIP row context filter context context transition"
  },
  {
    id: 12,
    slug: "modul-12-tarih-tablosu-ve-time-intelligence.html",
    group: "Bölüm 3: DAX & Time Intelligence",
    title: "Tarih Tablosu ve Time Intelligence",
    duration: "55 dk",
    ready: true,
    summary: "Mark as date table, Sort by Column, TOTALYTD, SAMEPERIODLASTYEAR, DATEADD ve 16 Aralık 2025 kısmi dönem YoY çözümü.",
    tags: ["Calendar", "TOTALYTD", "SPLY / YoY"],
    keywords: "calendar date table mark as date table auto date time sort by column SAMEPERIODLASTYEAR TOTALYTD DATEADD DATESYTD PREVIOUSMONTH YoY"
  },
  {
    id: 13,
    slug: "modul-13-power-bi-gorsellestirmeleri.html",
    group: "Bölüm 4: Görselleştirme & Dashboard",
    title: "Power BI Görselleştirmeleri",
    duration: "45 dk",
    ready: true,
    summary: "Görsel seçim matrisi, Card (new), Line, Clustered Bar (Top 5 & Bölge), Combo Chart, Donut ve Scatter Chart ile 10 yönetim metriği.",
    tags: ["Card New", "Combo Chart", "Scatter"],
    keywords: "görselleştirme card line chart bar chart column chart combo chart map treemap scatter görsel seçimi"
  },
  {
    id: 14,
    slug: "modul-14-dashboard-tasarimi-ve-etkilesimler.html",
    group: "Bölüm 4: Görselleştirme & Dashboard",
    title: "Dashboard Tasarımı ve Etkileşimler",
    duration: "60 dk",
    ready: true,
    summary: "16:9 Z-okuma yönetim dashboard düzeni, kurumsal JSON tema dosyası, Selection Pane, Bookmarks (Data vs Display) ve Buttons.",
    tags: ["Dashboard", "JSON Tema", "Bookmarks"],
    keywords: "dashboard tasarım kpi tema bookmarks buttons selection pane etkileşim"
  },
  {
    id: 15,
    slug: "modul-15-matris-tablo-slicer-drill-tooltip-cf.html",
    group: "Bölüm 4: Görselleştirme & Dashboard",
    title: "Matrix, Table, Slicer, Drill Down, Drill Through, Tooltip ve Conditional Formatting",
    duration: "60 dk",
    ready: true,
    summary: "Hiyerarşik Matrix, modern Slicer, 3 farklı Drill Down modu, gizli Drill Through ve Report Page Tooltip sayfaları, DAX tabanlı Conditional Formatting.",
    tags: ["Matrix", "Drill Through", "Tooltip / CF"],
    keywords: "matrix table slicer drill down drill through tooltip conditional formatting stepped layout"
  },
  {
    id: 16,
    slug: "modul-16-baslik-sabitleme-filtre-ve-etkilesim-yonetimi.html",
    group: "Bölüm 4: Görselleştirme & Dashboard",
    title: "Görsel Başlıklarının ve Tablo/Matris Alanlarının Sabitlenmesi, Filtre ve Etkileşim Yönetimi",
    duration: "50 dk",
    ready: true,
    summary: "Visual Header & Help Tooltip, Matrix Layout > Freeze > Row headers, Auto-size width = Off, Lock/Hide Filters, Sync Slicers ve Edit Interactions.",
    tags: ["Freeze Headers", "Edit Interactions", "Sync Slicers"],
    keywords: "visual header freeze row headers sabitleme auto-size width lock filter hide filter sync slicers edit interactions"
  },
  {
    id: 17,
    slug: "modul-17-veri-modeli-ve-rapor-kalite-kontrolu.html",
    group: "Bölüm 5: Kalite, Performans & Bitirme",
    title: "Veri Modeli ve Rapor Kalite Kontrolü",
    duration: "55 dk",
    ready: true,
    summary: "10 maddelik kurumsal QA denetim protokolü, beklenen sonuç / aksiyon matrisi ve tek tıkla DAX Query View mutabakat betiği.",
    tags: ["10 QA Kontrolü", "Mutabakat", "DAX Query View"],
    keywords: "kalite kontrol qa eksik değer duplicate referential integrity mutabakat dax query view evaluate doğrulama"
  },
  {
    id: 18,
    slug: "modul-18-performans-optimizasyonu.html",
    group: "Bölüm 5: Kalite, Performans & Bitirme",
    title: "Performans Optimizasyonu",
    duration: "55 dk",
    ready: true,
    summary: "Performance Analyzer darboğaz teşhisi, VertiPaq kardinalite azaltma, INFO.VIEW.* denetimi, VAR tabanlı DAX ve sayfa yoğunluğu optimizasyonu.",
    tags: ["Performance Analyzer", "VertiPaq", "INFO.VIEW"],
    keywords: "performans performance analyzer vertipaq kardinalite sıkıştırma var optimizasyon info.view"
  },
  {
    id: 19,
    slug: "modul-19-bitirme-projesi.html",
    group: "Bölüm 5: Kalite, Performans & Bitirme",
    title: "Baştan Sona Bitirme Projesi",
    duration: "90 dk",
    ready: true,
    summary: "Ham CSV’lerden 5 sayfalık kurumsal perakende satış & kârlılık .pbix projesine 6 aşamalı uygulama, 20 DAX ölçüsü ve 12 maddelik mutabakat karnesi.",
    tags: ["Bitirme Projesi", "20 DAX Ölçüsü", "Uçtan Uca"],
    keywords: "bitirme projesi uçtan uca capstone satış analizi pbix mutabakat"
  }
];
