# Power BI Desktop – Uygulamalı Türkçe Eğitim Platformu

Yalnızca **Microsoft Power BI Desktop** kullanılarak sıfırdan ileri seviyeye uzanan, %100 uygulamalı, bağımsız HTML ve **GitHub Pages** uyumlu Türkçe veri analizi eğitim platformu.

> **Kesin Kapsam:** Bu eğitim yalnızca **Microsoft Power BI Desktop** masaüstü uygulamasını kapsar. Power BI Service, Microsoft Fabric, online workspace ve bulut dağıtımı kapsam dışındadır.
>
> https://g3kan.github.io/Power-BI-Desktop-Egitim/ adresinden arayüze erişebilirsiniz

---

## Özellikler

- **19 Kapsamlı Modül:** Her modülde 14 standart bölüm (*Öğrenme hedefleri, kavramsal açıklama, neden/problem/alternatifler, gerçek hayat örneği, adım adım Power BI Desktop uygulaması, örnek veri seti, teknik M/DAX açıklaması, öncesi/sonrası karşılaştırması, sık hatalar, tespit/düzeltme, çözümlü alıştırma, etkileşimli kontrol soruları, resmi Microsoft Learn kaynakları*).
- **Neden-Sonuç Temelli Derin Anlatım:** Yalnızca menü tıklamaları değil; *VertiPaq*, *Query Folding*, *Star Schema*, *Cardinality*, *Row/Filter Context*, *Context Transition*, `CALCULATE`, *Time Intelligence* ve *Performance Analyzer* derinlemesine işlenir.
- **Sıfır Sunucu (`file://`) + GitHub Pages Uyumlu Arayüz:**
  - `index.html` dosyasına çift tıklayarak doğrudan tarayıcıda açılabilir (CORS/sunucu gerekmez).
  - Sol modül navigasyonu, canlı arama, bölüm filtreleme, `localStorage` ilerleme takibi, aydınlık/karanlık tema, kopyalanabilir M/DAX kod blokları, etkileşimli quiz’ler ve Mermaid diyagramları.
- **Gerçekçi, Sentetik ve Doğrulanmış Perakende Veri Paketi:**
  - 18 kasıtlı veri kalitesi hatası barındıran ham CSV’ler (`data/raw/`), temizlenmiş/doğrulanmış CSV’ler (`data/clean/`), karantina günlüğü (`data/quarantine/rejected_records.csv`) ve Python ile doğrulanmış altın KPI mutabakat dosyası (`data/reference/golden_kpis.json`).

---

## Hızlı Başlangıç

### 1. Yerel Bilgisayarda Açma (Sunucu Gerekmez)
1. Bu depoyu indirin veya klonlayın.
2. Kök dizindeki [`index.html`](index.html) dosyasını herhangi bir modern tarayıcıda (Chrome, Edge, Firefox) açın.
3. Eğitim boyunca kullanılacak ham CSV dosyalarına `data/raw/` klasöründen ulaşın.

### 2. GitHub Pages Üzerinde Yayınlama
1. Depoyu GitHub hesabınıza gönderin.
2. GitHub deposunda **Settings → Pages** bölümüne gidin.
3. **Source** olarak **Deploy from a branch**, dal olarak **`main`** ve klasör olarak **`/ (root)`** seçip **Save** tıklayın.
4. Kök dizindeki `.nojekyll` ve tamamen göreli (relative) yollar sayesinde platform birkaç dakika içinde `https://<kullanici-adi>.github.io/<depo-adi>/` adresinde yayına alınacaktır.

---

## Klasör Yapısı

```text
.
├── index.html                          # Ana eğitim platformu giriş sayfası
├── .nojekyll                           # GitHub Pages statik sunum dosyası
├── LICENSE                             # MIT Lisansı
├── README.md                           # Proje dokümantasyonu
├── assets/
│   ├── css/style.css                   # Responsive, erişilebilir, aydınlık/karanlık tema
│   └── js/
│       ├── modules-data.js             # 19 modül meta verisi ve arama indeksi
│       └── app.js                      # Navigasyon, arama, ilerleme, quiz, Mermaid, kopyalama
├── data/
│   ├── raw/                            # 6 ham CSV + Modül 4 (Unpivot) & Modül 5 (Append) pratik dosyaları
│   ├── clean/                          # Temizlenmiş ve %100 doğrulanmış 6 CSV tablosu
│   ├── quarantine/rejected_records.csv # Karantinaya alınan 12 kaydın denetim günlüğü
│   ├── reference/golden_kpis.json      # Tüm modüllerde kullanılan doğrulanmış altın KPI referansı
│   ├── scripts/
│   │   ├── clean_and_prepare_datasets.py
│   │   └── validate_datasets.py
│   └── DATA_QUALITY_ISSUES.md          # 18 kasıtlı veri kalitesi sorununun tam kataloğu
├── docs/                               # Mimari, müfredat, veri modeli ve QA protokol dokümanları
└── modules/                            # Bağımsız açılabilen 19 eğitim modülü HTML dosyası
```

---

## 19 Modüllük Eğitim Müfredatı

| # | Bölüm | Modül | Dosya |
| :-: | :--- | :--- | :--- |
| 01 | Power Query & ETL | Power BI Desktop Arayüzü ve Temel Kavramlar | [Modül 1](modules/modul-01-arayuz-ve-temel-kavramlar.html) |
| 02 | Power Query & ETL | Veri Kaynakları ve Power Query Editor | [Modül 2](modules/modul-02-veri-kaynaklari-ve-power-query.html) |
| 03 | Power Query & ETL | Veri Temizleme ve Veri Kalitesi | [Modül 3](modules/modul-03-veri-temizleme-ve-veri-kalitesi.html) |
| 04 | Power Query & ETL | Power Query Dönüşümleri | [Modül 4](modules/modul-04-power-query-donusumleri.html) |
| 05 | Power Query & ETL | Append ve Merge Queries | [Modül 5](modules/modul-05-append-ve-merge-queries.html) |
| 06 | Power Query & ETL | ETL Pipeline ve Applied Steps | [Modül 6](modules/modul-06-etl-pipeline-ve-applied-steps.html) |
| 07 | Veri Modelleme | Veri Modelleme ve Star Schema | [Modül 7](modules/modul-07-veri-modelleme-ve-star-schema.html) |
| 08 | Veri Modelleme | Tablolar Arası İlişkiler ve Cardinality | [Modül 8](modules/modul-08-tablolar-arasi-iliskiler-ve-cardinality.html) |
| 09 | Veri Modelleme | Fact ve Dimension Tabloları | [Modül 9](modules/modul-09-fact-ve-dimension-tablolari.html) |
| 10 | DAX & Time Intel | DAX Temelleri ve Measure | [Modül 10](modules/modul-10-dax-temelleri-ve-measure.html) |
| 11 | DAX & Time Intel | DAX İleri Seviye Hesaplamalar ve Context | [Modül 11](modules/modul-11-dax-ileri-seviye-ve-context.html) |
| 12 | DAX & Time Intel | Tarih Tablosu ve Time Intelligence | [Modül 12](modules/modul-12-tarih-tablosu-ve-time-intelligence.html) |
| 13 | Görselleştirme | Power BI Görselleştirmeleri | [Modül 13](modules/modul-13-power-bi-gorsellestirmeleri.html) |
| 14 | Görselleştirme | Dashboard Tasarımı ve Etkileşimler | [Modül 14](modules/modul-14-dashboard-tasarimi-ve-etkilesimler.html) |
| 15 | Görselleştirme | Matrix, Table, Slicer, Drill Down, Drill Through, Tooltip ve Conditional Formatting | [Modül 15](modules/modul-15-matris-tablo-slicer-drill-tooltip-cf.html) |
| 16 | Görselleştirme | Görsel Başlıklarının ve Tablo/Matris Alanlarının Sabitlenmesi, Filtre ve Etkileşim Yönetimi | [Modül 16](modules/modul-16-baslik-sabitleme-filtre-ve-etkilesim-yonetimi.html) |
| 17 | Kalite & Bitirme | Veri Modeli ve Rapor Kalite Kontrolü | [Modül 17](modules/modul-17-veri-modeli-ve-rapor-kalite-kontrolu.html) |
| 18 | Kalite & Bitirme | Performans Optimizasyonu | [Modül 18](modules/modul-18-performans-optimizasyonu.html) |
| 19 | Kalite & Bitirme | Baştan Sona Bitirme Projesi | [Modül 19](modules/modul-19-bitirme-projesi.html) |

---

## Veri Seti Doğrulama ve Altın KPI Referansı

Veri setleri tamamen sentetiktir; gerçek kişi veya ticari veri içermez. Temiz veri setlerini yeniden üretmek ve doğrulamak için Python 3 ile şu komutları çalıştırabilirsiniz:

```bash
python3 data/scripts/clean_and_prepare_datasets.py
python3 data/scripts/validate_datasets.py
```

| Metrik (`data/clean/`) | Tüm Temiz Siparişler (`9.554` satır) | Yalnızca Tamamlananlar (`7.408` satır) |
| :--- | :---: | :---: |
| **Toplam Net Satış** | `99.070.384,59 TL` | `76.692.814,56 TL` |
| **Brüt Kâr** | `34.756.377,48 TL` | `26.903.411,20 TL` |
| **Kâr Marjı (%)** | `%35,08` | `%35,08` |
| **Toplam Sipariş / Müşteri** | `3.198 / 500` | `2.487 / 499` |

Tüm kasıtlı veri hatalarının satır ve kolon kataloğu için [`data/DATA_QUALITY_ISSUES.md`](data/DATA_QUALITY_ISSUES.md) dosyasına bakın.

---

## Resmi Teknik Kaynaklar

- [Microsoft Learn – Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started)
- [Microsoft Learn – Power Query & M Language Reference](https://learn.microsoft.com/en-us/power-query/)
- [Microsoft Learn – Star Schema & Data Modeling Guidance](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- [Microsoft Learn – DAX Function Reference](https://learn.microsoft.com/en-us/dax/)
- [Microsoft Learn – Power BI Optimization Guide](https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization)

---

## Lisans ve Kullanım

Bu proje [MIT Lisansı](LICENSE) altında sunulmaktadır. Eğitim, bireysel öğrenme ve kurumsal atölye çalışmalarında kaynak göstererek özgürce kullanılabilir ve geliştirilebilir.
