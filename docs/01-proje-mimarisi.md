# 01 – Proje Mimarisi ve Platform Tasarım Planı

## 1. Proje Özeti ve Hedef

**Proje Adı:** Power BI Desktop – Uygulamalı Türkçe Eğitim Platformu  
**İş Senaryosu:** *Anadolu Perakende A.Ş.* (tamamen sentetik, kurgusal perakende şirketi) Çok Bölgeli Satış, Kârlılık ve Müşteri Analizi  
**Hedef Kitle:** Power BI Desktop hakkında ön bilgisi olmayan başlangıç seviyesindeki adaylardan, veri modelleme, DAX ve performans optimizasyonunda uzmanlaşmak isteyen analistlere kadar tüm kullanıcılar.

Bu platform yalnızca menü tıklama adımlarını değil; her işlem için şu 7 temel soruyu yanıtlayan **neden-sonuç temelli** bir öğrenme yaklaşımı sunar:
1. **Nedir?** (Kavramsal ve teknik tanım)
2. **Neden gereklidir?** (İş ve veri mimarisi gerekçesi)
3. **Hangi problemi çözer?** (Somut analitik/operasyonel problem)
4. **Nasıl uygulanır?** (Güncel Power BI Desktop arayüz adımları ve M/DAX karşılıkları)
5. **Alternatifleri nelerdir?** (Örn. Calculated Column vs Measure, Power Query vs DAX, Merge vs Relationship)
6. **Yanlış uygulanırsa ne olur?** (Çift sayım, belirsiz filtre akışı, performans çöküşü, sessiz veri kaybı)
7. **Gerçek projelerde nasıl kullanılır?** (Üretim ortamı mimarisi ve en iyi uygulamalar)

---

## 2. Kesin Kapsam ve Kısıtlar

| Kriter | Kesin Kural |
| :--- | :--- |
| **Araç Kapsamı** | **Yalnızca Microsoft Power BI Desktop** (Windows uygulaması). |
| **Kapsam Dışı Konular** | Power BI Service (app.powerbi.com), Microsoft Fabric, Online Workspace, Gateway, bulut paylaşımı/dağıtımı, Row-Level Security'nin Service tarafı yönetimi **dahil edilmeyecektir**. |
| **Dil ve Terminoloji** | Eğitim dili **Türkçe**. İngilizce teknik terimler (ör. *Star Schema*, *Filter Context*, *Query Folding*, *Cardinality*, *Measure*, *Slicer*) korunur ve ilk geçişte Türkçe karşılıklarıyla açıklanır. |
| **Teknik Doğruluk Kaynağı** | Microsoft Learn resmi Power BI Desktop, Power Query (M) ve DAX dokümantasyonu. Eski/kaldırılmış özellikler güncel gibi anlatılmaz (ör. eski *"Data View"* yerine güncel **Table View**, *"Dataset"* yerine güncel **Semantic Model** notu, yeni **DAX Query View** ve Matrix **Layout > Freeze > Row headers**). |
| **Veri Politikası** | %100 sentetik, deterministik (seed ile tekrar üretilebilir) CSV veri setleri. Gerçek kişisel veya ticari veri kesinlikle kullanılmaz. |
| **Dağıtım ve Çalışma Modu** | Saf statik **HTML5 + CSS3 + Vanilla JavaScript**. Hem doğrudan dosya sisteminden (`file://` protokolü ile tarayıcıda çift tıklayarak) hem de **GitHub Pages** üzerinden sunucusuz, hatasız çalışır. |

---

## 3. Klasör ve Dosya Mimarisi

```text
power-bi-desktop-egitim/
├── index.html                                           # Ana giriş, ilerleme özeti, arama ve müfredat haritası (FAZ 8)
├── .nojekyll                                            # GitHub Pages Jekyll devre dışı bırakma dosyası (FAZ 10)
├── LICENSE                                              # MIT Lisansı (FAZ 10)
├── README.md                                            # Kurulum, kullanım, veri seti ve kaynak dokümantasyonu (FAZ 10)
│
├── docs/                                                # Mimari, müfredat, veri modeli ve kalite kontrol belgeleri (FAZ 1)
│   ├── 01-proje-mimarisi.md
│   ├── 02-mufredat-plani.md
│   ├── 03-veri-modeli-taslagi.md
│   └── 04-kalite-kontrol-listesi.md
│
├── assets/                                              # Paylaşımlı platform varlıkları (FAZ 8)
│   ├── css/
│   │   └── style.css                                    # Modern, responsive, baskı ve karanlık/aydınlık mod destekli CSS
│   ├── js/
│   │   ├── modules-data.js                              # 19 modülün metadata, başlık, kavram ve arama indeksi (file:// uyumlu)
│   │   └── app.js                                       # Sol navigasyon, arama, localStorage ilerleme, kopyalama, quiz/alıştırma
│   └── vendor/                                          # Çevrimdışı çalışma için yerel Mermaid.js yedeği
│
├── data/                                                # Perakende projesi veri setleri ve doğrulama araçları (FAZ 2)
│   ├── raw/                                             # Kullanıcıdan alınan ham CSV dosyaları (kasıtlı hatalı) + calendar
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   ├── orders.csv
│   │   ├── order_details.csv
│   │   ├── regions.csv
│   │   ├── calendar.csv
│   │   ├── append_practice/                             # Modül 5 Append Queries uygulaması için ek dönem CSV'si
│   │   │   └── orders_2025_dec_extra.csv
│   │   └── transform_practice/                          # Modül 4 Unpivot/Pivot uygulaması için geniş format hedef CSV'si
│   │       └── regional_targets_wide.csv
│   ├── clean/                                           # Temizlenmiş ve doğrulanmış CSV dosyaları (referans sürüm)
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   ├── orders.csv
│   │   ├── order_details.csv
│   │   ├── regions.csv
│   │   └── calendar.csv
│   ├── quarantine/
│   │   └── rejected_records.csv                         # Yetim FK, geçersiz tarih ve mükerrer kayıt denetim günlüğü
│   ├── reference/
│   │   └── golden_kpis.json                             # Python ile doğrulanmış altın KPI referans değerleri
│   ├── scripts/
│   │   ├── clean_and_prepare_datasets.py                # Deterministik temizlik, takvim ve pratik veri üretim scripti
│   │   └── validate_datasets.py                         # Otomatik tutarlılık, anahtar ve KPI doğrulama scripti
│   └── DATA_QUALITY_ISSUES.md                           # Kasıtlı eklenen 18 hatanın satır/kolon kataloğu
│
└── modules/                                             # Bağımsız açılabilen 19 eğitim modülü HTML dosyası (FAZ 3-8)
    ├── modul-01-arayuz-ve-temel-kavramlar.html
    ├── modul-02-veri-kaynaklari-ve-power-query.html
    ├── modul-03-veri-temizleme-ve-veri-kalitesi.html
    ├── modul-04-power-query-donusumleri.html
    ├── modul-05-append-ve-merge-queries.html
    ├── modul-06-etl-pipeline-ve-applied-steps.html
    ├── modul-07-veri-modelleme-ve-star-schema.html
    ├── modul-08-tablolar-arasi-iliskiler-ve-cardinality.html
    ├── modul-09-fact-ve-dimension-tablolari.html
    ├── modul-10-dax-temelleri-ve-measure.html
    ├── modul-11-dax-ileri-seviye-ve-context.html
    ├── modul-12-tarih-tablosu-ve-time-intelligence.html
    ├── modul-13-power-bi-gorsellestirmeleri.html
    ├── modul-14-dashboard-tasarimi-ve-etkilesimler.html
    ├── modul-15-matris-tablo-slicer-drill-tooltip-cf.html
    ├── modul-16-baslik-sabitleme-filtre-ve-etkilesim-yonetimi.html
    ├── modul-17-veri-modeli-ve-rapor-kalite-kontrolu.html
    ├── modul-18-performans-optimizasyonu.html
    └── modul-19-bitirme-projesi.html
```

---

## 4. HTML Platformu Teknik Mimarisi (`file://` + GitHub Pages Uyumluluğu)

Tarayıcılar yerel diskten (`file://`) açılan HTML dosyalarında `fetch()` ile harici `.json` veya `.html` yüklenmesine CORS nedeniyle izin vermez. Bu nedenle platform aşağıdaki sıfır-bağımlılık mimarisiyle tasarlanmıştır:

1. **Göreli Yollar (Relative Paths):**
   - Kök dizindeki `index.html`, varlıklara `assets/css/style.css`, `assets/js/modules-data.js`, `assets/js/app.js` ve modüllere `modules/modul-XX-...html` yollarıyla bağlanır.
   - `modules/` altındaki her HTML dosyası varlıklara `../assets/...`, ana sayfaya `../index.html` ve kardeş modüllere `modul-XX-...html` yollarıyla bağlanır.
   - Hiçbir yerde `/assets/...` gibi kök-bağımlı (leading slash) yol kullanılmaz; böylece GitHub Pages alt dizinlerinde (`https://<user>.github.io/<repo>/`) ve yerel diskte (`file:///...`) birebir çalışır.

2. **CORS'suz Navigasyon ve Arama İndeksi:**
   - Tüm 19 modülün başlıkları, faz grupları, anahtar kelimeleri, DAX/M fonksiyon etiketleri ve kısa özetleri `assets/js/modules-data.js` içinde global bir JavaScript sabiti (`window.PBI_MODULES`) olarak tanımlanır.
   - `app.js` bu sabiti okuyarak sol kenar çubuğunu (Sidebar), üst ilerleme çubuğunu, canlı arama kutusunu (modül başlığı, kavram, DAX/M fonksiyonu araması) ve önceki/sonraki modül gezinmesini dinamik oluşturur.

3. **Kullanıcı Etkileşim Bileşenleri:**
   - **İlerleme Takibi:** `localStorage` üzerinden (`pbi_tr_completed_modules`) her modülün tamamlanma durumu kaydedilir; üst çubukta `X / 19 Modül (%Y)` ilerleme göstergesi ve ana sayfada kategori bazlı ilerleme özeti sunulur.
   - **Kod Blokları ve Kopyalama:** M dili ve DAX kod blokları için dil etiketi (`DAX`, `Power Query M`, `CSV`), okunabilir sözdizimi renklendirme (hafif yerel JS tokenizer) ve tek tıkla **"Kopyala"** butonu (`navigator.clipboard` + `file://` ortamları için `textarea` fallback).
   - **Açılır Kavram Açıklamaları & Alıştırma Çözümleri:** Semantik `<details>` / `<summary>` bileşenleri (JS kapalı olsa bile çalışır) + etkileşimli öğrenme kontrol soruları (anında geri bildirim ve açıklama gösterimi).
   - **Öncesi / Sonrası Tabloları:** Yatay kaydırmalı, değişen/hatalı hücreleri görsel olarak vurgulayan (`.cell-error`, `.cell-fixed`, `.cell-new`) karşılaştırma tabloları.
   - **Mermaid Diyagramları:** ETL akışları (`flowchart LR`), Star Schema ve ilişki diyagramları (`erDiagram`), Filter Context akış diyagramları. GitHub Pages'te ve yerel dosya modunda sorunsuz çalışması için yerel `assets/vendor/mermaid.min.js` (veya CDN + yerel yedek) planlanmıştır.
   - **Responsive ve Erişilebilir Tasarım:** Masaüstünde sabit sol navigasyon (290px) + akışkan içerik alanı (max-width 960px); tablet/mobilde açılır-kapanır çekmece (drawer) menü, klavye erişilebilirliği (`aria-expanded`, skip link, yüksek kontrast renk paleti) ve aydınlık/karanlık tema anahtarı.

---

## 5. Uygulama Fazları ve Teslimat Haritası

```mermaid
flowchart LR
    F1["FAZ 1\nMimari & Müfredat"] --> F2["FAZ 2\nCSV Veri Setleri\n& Doğrulama"]
    F2 --> F3["FAZ 3\nModül 1-6\nPower Query & ETL"]
    F3 --> F4["FAZ 4\nModül 7-9\nVeri Modelleme"]
    F4 --> F5["FAZ 5\nModül 10-12\nDAX & Context"]
    F5 --> F6["FAZ 6\nModül 13-16\nGörselleştirme"]
    F6 --> F7["FAZ 7\nModül 17-19\nKalite, Perf & Bitirme"]
    F7 --> F8["FAZ 8\nHTML Platformu\n& index.html"]
    F8 --> F9["FAZ 9\nQuality Reviewer\nDenetimi"]
    F9 --> F10["FAZ 10\nGitHub & Pages\nHazırlığı"]
```

| Faz | Kapsam | Temel Çıktılar |
| :--- | :--- | :--- |
| **FAZ 1** | Mimari, klasör yapısı, müfredat, veri modeli taslağı | `docs/01..04*.md`, proje klasör iskeleti |
| **FAZ 2** | Sentetik CSV veri setleri (ham + temiz) ve doğrulama | `data/raw/*.csv`, `data/clean/*.csv`, üretim & doğrulama Python scriptleri, `DATA_QUALITY_ISSUES.md` |
| **FAZ 3** | Power BI arayüzü + Power Query & ETL içeriği | Modül 1–6 içerik ve HTML taslakları/sayfaları |
| **FAZ 4** | Veri Modelleme, Star Schema ve İlişkiler | Modül 7–9 içerik ve HTML sayfaları |
| **FAZ 5** | DAX Temelleri, Context Mimarisi ve Time Intelligence | Modül 10–12 içerik ve HTML sayfaları |
| **FAZ 6** | Görselleştirme, Dashboard, Etkileşim ve Sabitleme | Modül 13–16 içerik ve HTML sayfaları |
| **FAZ 7** | Kalite Kontrol, Performans ve Baştan Sona Bitirme Projesi | Modül 17–19 içerik ve HTML sayfaları |
| **FAZ 8** | HTML Eğitim Platformunun tamamlanması | `index.html`, `style.css`, `app.js`, `modules-data.js`, Mermaid entegrasyonu, tüm 19 modülün son entegrasyonu |
| **FAZ 9** | Teknik, pedagojik, DAX/M, CSV ve arayüz kalite denetimi | Quality Reviewer raporu ve tespit edilen tüm eksiklerin giderilmesi |
| **FAZ 10** | GitHub deposu ve GitHub Pages hazırlığı | `README.md`, `LICENSE`, `.nojekyll`, git hazırlığı (kullanıcı onayı olmadan push yapılmaz) |
