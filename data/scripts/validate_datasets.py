#!/usr/bin/env python3
"""
Power BI Desktop Eğitim Platformu – Otomatik Veri Doğrulama ve Altın KPI Üretici

Kontroller:
1. Kullanıcı tarafından sağlanan 5 ham CSV dosyasının byte-for-byte bütünlüğü
2. Temiz CSV dosyalarında birincil anahtar (PK) benzersizliği (%100)
3. Temiz CSV dosyalarında Referential Integrity (0 yetim FK)
4. Takvim tablosu sürekliliği (731 gün, 2024-01-01 – 2025-12-31)
5. Veri tipleri, sayısal sınırlar, birim maliyet < birim fiyat, LineTotal aritmetik doğrulaması
6. Tüm eğitim modüllerinde kullanılacak Altın KPI Referans değerlerinin
   (data/reference/golden_kpis.json) deterministik hesaplanması
"""

from __future__ import annotations

import collections
import csv
import datetime
import hashlib
import json
import pathlib
from decimal import Decimal, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).resolve().parents[2]
ORIG_RAW_DIR = ROOT / "power-bi-training-datasets" / "datasets" / "raw"
RAW_DIR = ROOT / "data" / "raw"
CLEAN_DIR = ROOT / "data" / "clean"
REF_DIR = ROOT / "data" / "reference"


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def r2(val: Decimal) -> float:
    return float(val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def main() -> None:
    errors: list[str] = []

    # 1. Ham dosya bütünlük kontrolü (kullanıcı dosyaları değişmemiş olmalı)
    for fname in ["regions.csv", "products.csv", "customers.csv", "orders.csv", "order_details.csv"]:
        orig = ORIG_RAW_DIR / fname
        copied = RAW_DIR / fname
        if not copied.exists():
            errors.append(f"Eksik ham dosya: {copied}")
        elif orig.exists() and sha256(orig) != sha256(copied):
            errors.append(f"Ham dosya hash uyuşmazlığı: {fname}")

    # 2. Temiz dosyaları yükle
    regions = read_csv(CLEAN_DIR / "regions.csv")
    products = read_csv(CLEAN_DIR / "products.csv")
    customers = read_csv(CLEAN_DIR / "customers.csv")
    orders = read_csv(CLEAN_DIR / "orders.csv")
    od = read_csv(CLEAN_DIR / "order_details.csv")
    cal = read_csv(CLEAN_DIR / "calendar.csv")

    # 3. PK benzersizliği
    pk_checks = [
        ("regions.csv", regions, "RegionID"),
        ("products.csv", products, "ProductID"),
        ("customers.csv", customers, "CustomerID"),
        ("orders.csv", orders, "OrderID"),
        ("order_details.csv", od, "OrderDetailID"),
        ("calendar.csv", cal, "Date"),
    ]
    for name, rows, pk in pk_checks:
        vals = [r[pk] for r in rows]
        if len(vals) != len(set(vals)):
            errors.append(f"PK duplicate tespit edildi: {name}.{pk}")
        if any(v == "" or v != v.strip() for v in vals):
            errors.append(f"PK boş veya boşluklu değer: {name}.{pk}")

    # 4. Takvim sürekliliği (731 gün)
    cal_dates = [datetime.date.fromisoformat(r["Date"]) for r in cal]
    if len(cal_dates) != 731:
        errors.append(f"Calendar satır sayısı 731 değil: {len(cal_dates)}")
    if cal_dates[0] != datetime.date(2024, 1, 1) or cal_dates[-1] != datetime.date(2025, 12, 31):
        errors.append(f"Calendar tarih aralığı hatalı: {cal_dates[0]}..{cal_dates[-1]}")
    for i in range(1, len(cal_dates)):
        if (cal_dates[i] - cal_dates[i - 1]).days != 1:
            errors.append(f"Calendar boşluk tespit edildi: {cal_dates[i-1]} -> {cal_dates[i]}")
            break

    # 5. Referential Integrity
    reg_map = {r["RegionID"]: r for r in regions}
    prod_map = {r["ProductID"]: r for r in products}
    cust_map = {r["CustomerID"]: r for r in customers}
    ord_map = {r["OrderID"]: r for r in orders}
    cal_set = {r["Date"] for r in cal}

    for c in customers:
        if c["RegionID"] not in reg_map:
            errors.append(f"customers.RegionID yetim: {c['CustomerID']}->{c['RegionID']}")
        for col in ["CustomerName", "City", "Segment"]:
            if not c[col] or c[col] != c[col].strip():
                errors.append(f"customers.{col} boş/boşluklu: {c['CustomerID']}")

    for p in products:
        up = Decimal(p["UnitPrice"])
        uc = Decimal(p["UnitCost"])
        if up <= 0 or uc <= 0 or uc >= up:
            errors.append(f"products fiyat/maliyet hatası: {p}")
        if p["Category"] not in {"Elektronik", "Ev ve Yaşam", "Ofis", "Spor", "Kitap"}:
            errors.append(f"products geçersiz kategori: {p}")

    for o in orders:
        if o["CustomerID"] not in cust_map:
            errors.append(f"orders.CustomerID yetim: {o['OrderID']}->{o['CustomerID']}")
        if o["RegionID"] not in reg_map:
            errors.append(f"orders.RegionID yetim: {o['OrderID']}->{o['RegionID']}")
        if o["OrderDate"] not in cal_set:
            errors.append(f"orders.OrderDate calendar dışında: {o['OrderID']}->{o['OrderDate']}")
        if o["SalesChannel"] not in {"Web", "Mobil", "Mağaza"}:
            errors.append(f"orders.SalesChannel geçersiz: {o}")
        if o["OrderStatus"] not in {"Tamamlandı", "İade", "Beklemede", "İptal", "Bilinmiyor"}:
            errors.append(f"orders.OrderStatus geçersiz: {o}")

    od_order_ids: set[str] = set()
    for d in od:
        od_order_ids.add(d["OrderID"])
        if d["OrderID"] not in ord_map:
            errors.append(f"order_details.OrderID yetim: {d['OrderDetailID']}->{d['OrderID']}")
        if d["ProductID"] not in prod_map:
            errors.append(f"order_details.ProductID yetim: {d['OrderDetailID']}->{d['ProductID']}")
        qty = int(d["Quantity"])
        up = Decimal(d["UnitPrice"])
        disc = Decimal(d["DiscountRate"])
        lt = Decimal(d["LineTotal"])
        if qty <= 0:
            errors.append(f"order_details.Quantity <= 0: {d}")
        if not (Decimal("0") <= disc <= Decimal("1")):
            errors.append(f"order_details.DiscountRate aralık dışı: {d}")
        expected_lt = (Decimal(qty) * up * (Decimal("1") - disc)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        if expected_lt != lt:
            errors.append(f"LineTotal uyuşmazlığı: {d['OrderDetailID']} got={lt} exp={expected_lt}")

    if len(set(ord_map.keys()) - od_order_ids) > 0:
        errors.append("Detay satırı olmayan sipariş bulundu!")

    # 6. Pratik dosyaları doğrula
    wide = read_csv(RAW_DIR / "transform_practice" / "regional_targets_wide.csv")
    if len(wide) != 8:
        errors.append(f"regional_targets_wide.csv 8 satır değil: {len(wide)}")
    app_extra = read_csv(RAW_DIR / "append_practice" / "orders_2025_dec_extra.csv")
    if len(app_extra) != 25:
        errors.append(f"orders_2025_dec_extra.csv 25 satır değil: {len(app_extra)}")
    if set(r["OrderID"] for r in app_extra) & set(ord_map.keys()):
        errors.append("Append pratik dosyasında OrderID çakışması var!")

    if errors:
        print("DOĞRULAMA BAŞARISIZ:")
        for e in errors:
            print("  -", e)
        raise SystemExit(1)

    # 7. Altın KPI hesaplamaları (Hem Tüm Temiz Satırlar hem Tamamlandı Siparişler)
    def compute_kpis(filter_completed: bool) -> dict:
        total_sales = Decimal("0")
        gross_sales = Decimal("0")
        total_cost = Decimal("0")
        total_qty = 0
        order_ids: set[str] = set()
        customer_ids: set[str] = set()
        row_count = 0

        by_year = collections.defaultdict(lambda: {"sales": Decimal("0"), "cost": Decimal("0"), "orders": set(), "qty": 0})
        by_category = collections.defaultdict(lambda: {"sales": Decimal("0"), "cost": Decimal("0"), "qty": 0})
        by_region = collections.defaultdict(lambda: {"sales": Decimal("0"), "cost": Decimal("0"), "orders": set()})
        by_segment = collections.defaultdict(lambda: {"sales": Decimal("0"), "cost": Decimal("0"), "orders": set(), "customers": set()})
        by_channel = collections.defaultdict(lambda: {"sales": Decimal("0"), "orders": set()})
        by_status = collections.defaultdict(lambda: {"sales": Decimal("0"), "orders": set()})
        by_product = collections.defaultdict(lambda: {"sales": Decimal("0"), "cost": Decimal("0"), "qty": 0})
        by_month = collections.defaultdict(lambda: {"sales": Decimal("0"), "cost": Decimal("0"), "orders": set()})

        for d in od:
            o = ord_map[d["OrderID"]]
            if filter_completed and o["OrderStatus"] != "Tamamlandı":
                continue
            p = prod_map[d["ProductID"]]
            c = cust_map[o["CustomerID"]]
            r = reg_map[o["RegionID"]]

            qty = int(d["Quantity"])
            up = Decimal(d["UnitPrice"])
            disc = Decimal(d["DiscountRate"])
            net = Decimal(d["LineTotal"])
            gross = (Decimal(qty) * up).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            cost = (Decimal(qty) * Decimal(p["UnitCost"])).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            year = o["OrderDate"][:4]
            ym = o["OrderDate"][:7]

            row_count += 1
            total_sales += net
            gross_sales += gross
            total_cost += cost
            total_qty += qty
            order_ids.add(o["OrderID"])
            customer_ids.add(o["CustomerID"])

            by_year[year]["sales"] += net
            by_year[year]["cost"] += cost
            by_year[year]["orders"].add(o["OrderID"])
            by_year[year]["qty"] += qty

            by_category[p["Category"]]["sales"] += net
            by_category[p["Category"]]["cost"] += cost
            by_category[p["Category"]]["qty"] += qty

            by_region[r["RegionName"]]["sales"] += net
            by_region[r["RegionName"]]["cost"] += cost
            by_region[r["RegionName"]]["orders"].add(o["OrderID"])

            by_segment[c["Segment"]]["sales"] += net
            by_segment[c["Segment"]]["cost"] += cost
            by_segment[c["Segment"]]["orders"].add(o["OrderID"])
            by_segment[c["Segment"]]["customers"].add(o["CustomerID"])

            by_channel[o["SalesChannel"]]["sales"] += net
            by_channel[o["SalesChannel"]]["orders"].add(o["OrderID"])

            by_status[o["OrderStatus"]]["sales"] += net
            by_status[o["OrderStatus"]]["orders"].add(o["OrderID"])

            prod_key = f"{p['ProductID']} - {p['ProductName']}"
            by_product[prod_key]["sales"] += net
            by_product[prod_key]["cost"] += cost
            by_product[prod_key]["qty"] += qty

            by_month[ym]["sales"] += net
            by_month[ym]["cost"] += cost
            by_month[ym]["orders"].add(o["OrderID"])

        gross_profit = total_sales - total_cost
        margin_pct = (gross_profit / total_sales * Decimal("100")) if total_sales else Decimal("0")
        aov = (total_sales / Decimal(len(order_ids))) if order_ids else Decimal("0")

        y2024 = by_year["2024"]["sales"]
        y2025 = by_year["2025"]["sales"]
        yoy_pct = ((y2025 - y2024) / y2024 * Decimal("100")) if y2024 else Decimal("0")

        top5_products = sorted(
            by_product.items(), key=lambda kv: kv[1]["sales"], reverse=True
        )[:5]

        return {
            "row_count": row_count,
            "total_sales": r2(total_sales),
            "gross_sales": r2(gross_sales),
            "total_cost": r2(total_cost),
            "gross_profit": r2(gross_profit),
            "profit_margin_pct": r2(margin_pct),
            "total_orders": len(order_ids),
            "total_customers": len(customer_ids),
            "total_quantity": total_qty,
            "avg_order_value": r2(aov),
            "yoy_sales_growth_pct_2025_vs_2024": r2(yoy_pct),
            "by_year": {
                y: {
                    "sales": r2(v["sales"]),
                    "profit": r2(v["sales"] - v["cost"]),
                    "orders": len(v["orders"]),
                    "qty": v["qty"],
                }
                for y, v in sorted(by_year.items())
            },
            "by_category": {
                k: {
                    "sales": r2(v["sales"]),
                    "profit": r2(v["sales"] - v["cost"]),
                    "margin_pct": r2((v["sales"] - v["cost"]) / v["sales"] * Decimal("100")),
                    "qty": v["qty"],
                }
                for k, v in sorted(by_category.items(), key=lambda kv: kv[1]["sales"], reverse=True)
            },
            "by_region": {
                k: {
                    "sales": r2(v["sales"]),
                    "profit": r2(v["sales"] - v["cost"]),
                    "orders": len(v["orders"]),
                }
                for k, v in sorted(by_region.items(), key=lambda kv: kv[1]["sales"], reverse=True)
            },
            "by_segment": {
                k: {
                    "sales": r2(v["sales"]),
                    "profit": r2(v["sales"] - v["cost"]),
                    "orders": len(v["orders"]),
                    "customers": len(v["customers"]),
                }
                for k, v in sorted(by_segment.items(), key=lambda kv: kv[1]["sales"], reverse=True)
            },
            "by_channel": {
                k: {"sales": r2(v["sales"]), "orders": len(v["orders"])}
                for k, v in sorted(by_channel.items(), key=lambda kv: kv[1]["sales"], reverse=True)
            },
            "by_status": {
                k: {"sales": r2(v["sales"]), "orders": len(v["orders"])}
                for k, v in sorted(by_status.items(), key=lambda kv: kv[1]["sales"], reverse=True)
            },
            "top_5_products": [
                {
                    "product": k,
                    "sales": r2(v["sales"]),
                    "profit": r2(v["sales"] - v["cost"]),
                    "qty": v["qty"],
                }
                for k, v in top5_products
            ],
            "by_month": {
                ym: {
                    "sales": r2(v["sales"]),
                    "profit": r2(v["sales"] - v["cost"]),
                    "orders": len(v["orders"]),
                }
                for ym, v in sorted(by_month.items())
            },
        }

    golden = {
        "generated_from": "data/clean/*.csv",
        "table_row_counts": {
            "regions": len(regions),
            "products": len(products),
            "customers": len(customers),
            "orders": len(orders),
            "order_details": len(od),
            "calendar": len(cal),
        },
        "all_clean_orders": compute_kpis(filter_completed=False),
        "completed_orders_only": compute_kpis(filter_completed=True),
    }

    REF_DIR.mkdir(parents=True, exist_ok=True)
    out_path = REF_DIR / "golden_kpis.json"
    out_path.write_text(json.dumps(golden, ensure_ascii=False, indent=2), encoding="utf-8")

    print("TÜM DOĞRULAMALAR BAŞARIYLA GEÇTİ!")
    print(f"Altın KPI referans dosyası yazıldı: {out_path}")
    all_k = golden["all_clean_orders"]
    cmp_k = golden["completed_orders_only"]
    print("\n--- ÖZET ALTIN KPI REFERANSI (TÜM TEMİZ SİPARİŞLER) ---")
    print(f"  Satır Sayısı     : {all_k['row_count']}")
    print(f"  Toplam Satış     : {all_k['total_sales']:,.2f} TL")
    print(f"  Toplam Maliyet   : {all_k['total_cost']:,.2f} TL")
    print(f"  Brüt Kâr         : {all_k['gross_profit']:,.2f} TL")
    print(f"  Kâr Marjı        : %{all_k['profit_margin_pct']:.2f}")
    print(f"  Toplam Sipariş   : {all_k['total_orders']:,}")
    print(f"  Toplam Müşteri   : {all_k['total_customers']:,}")
    print(f"  2024 Satış       : {all_k['by_year']['2024']['sales']:,.2f} TL")
    print(f"  2025 Satış       : {all_k['by_year']['2025']['sales']:,.2f} TL")
    print("\n--- ÖZET ALTIN KPI REFERANSI (YALNIZCA TAMAMLANAN SİPARİŞLER) ---")
    print(f"  Satır Sayısı     : {cmp_k['row_count']}")
    print(f"  Toplam Satış     : {cmp_k['total_sales']:,.2f} TL")
    print(f"  Brüt Kâr         : {cmp_k['gross_profit']:,.2f} TL")
    print(f"  Kâr Marjı        : %{cmp_k['profit_margin_pct']:.2f}")
    print(f"  Toplam Sipariş   : {cmp_k['total_orders']:,}")
    print(f"  Toplam Müşteri   : {cmp_k['total_customers']:,}")


if __name__ == "__main__":
    main()
