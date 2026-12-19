#!/usr/bin/env python3
"""
Power BI Desktop Eğitim Platformu – Veri Temizleme, Takvim ve Pratik Veri Üretici

Bu betik:
1. data/raw/ altındaki 5 ham CSV dosyasını (kullanıcı tarafından sağlanan
   power-bi-training-datasets/datasets/raw/ kopyaları) okur.
2. Eğitim müfredatında (Modül 3–6) Power Query ile uygulanan deterministik
   temizlik ve iş kurallarını birebir uygulayarak data/clean/ altındaki
   doğrulanmış CSV sürümlerini üretir.
3. Referans bütünlüğü bozuk veya onarılamaz (geçersiz tarih / yetim FK)
   kayıtları silmek yerine denetim izi için data/quarantine/rejected_records.csv
   dosyasına kaydeder.
4. 2024-01-01 – 2025-12-31 arası kesintisiz 731 günlük calendar.csv dosyasını
   hem data/raw/ hem data/clean/ altına üretir.
5. Modül 4 (Unpivot/Pivot) ve Modül 5 (Append Queries) uygulamaları için
   ana şemayla %100 uyumlu iki yardımcı pratik CSV dosyası üretir.
"""

from __future__ import annotations

import csv
import datetime
import pathlib
import random
from decimal import Decimal, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
CLEAN_DIR = ROOT / "data" / "clean"
QUARANTINE_DIR = ROOT / "data" / "quarantine"
APPEND_DIR = RAW_DIR / "append_practice"
TRANSFORM_DIR = RAW_DIR / "transform_practice"

TR_MONTHS = {
    1: "Ocak",
    2: "Şubat",
    3: "Mart",
    4: "Nisan",
    5: "Mayıs",
    6: "Haziran",
    7: "Temmuz",
    8: "Ağustos",
    9: "Eylül",
    10: "Ekim",
    11: "Kasım",
    12: "Aralık",
}

TR_DAYS = {
    1: "Pazartesi",
    2: "Salı",
    3: "Çarşamba",
    4: "Perşembe",
    5: "Cuma",
    6: "Cumartesi",
    7: "Pazar",
}


def read_csv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: pathlib.Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def round_money(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def parse_order_date(raw_date: str) -> str | None:
    text = raw_date.strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d.%m.%Y"):
        try:
            return datetime.datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def generate_calendar() -> list[dict[str, str]]:
    start = datetime.date(2024, 1, 1)
    end = datetime.date(2025, 12, 31)
    rows: list[dict[str, str]] = []
    cur = start
    while cur <= end:
        quarter = (cur.month - 1) // 3 + 1
        dow = cur.isoweekday()
        rows.append(
            {
                "Date": cur.isoformat(),
                "Year": str(cur.year),
                "QuarterNumber": str(quarter),
                "QuarterName": f"Q{quarter}",
                "MonthNumber": str(cur.month),
                "MonthName": TR_MONTHS[cur.month],
                "YearMonth": f"{cur.year}-{cur.month:02d}",
                "YearMonthSort": f"{cur.year}{cur.month:02d}",
                "DayOfWeek": str(dow),
                "DayName": TR_DAYS[dow],
                "IsWeekend": "True" if dow >= 6 else "False",
            }
        )
        cur += datetime.timedelta(days=1)
    return rows


def main() -> None:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)
    APPEND_DIR.mkdir(parents=True, exist_ok=True)
    TRANSFORM_DIR.mkdir(parents=True, exist_ok=True)

    quarantine: list[dict[str, str]] = []

    # 1. REGIONS
    raw_regions = read_csv(RAW_DIR / "regions.csv")
    clean_regions: list[dict[str, str]] = []
    for r in raw_regions:
        clean_regions.append(
            {
                "RegionID": r["RegionID"].strip(),
                "RegionName": r["RegionName"].strip(),
                "Country": r["Country"].strip(),
            }
        )
    valid_region_ids = {r["RegionID"] for r in clean_regions}
    write_csv(
        CLEAN_DIR / "regions.csv",
        ["RegionID", "RegionName", "Country"],
        clean_regions,
    )

    # Read raw order_details early to recover verified P013 UnitPrice (8139.73)
    raw_od = read_csv(RAW_DIR / "order_details.csv")
    p013_prices = {r["UnitPrice"].strip() for r in raw_od if r["ProductID"].strip() == "P013"}
    assert p013_prices == {"8139.73"}, f"Beklenmeyen P013 fiyatı: {p013_prices}"
    recovered_p013_price = "8139.73"

    # 2. PRODUCTS
    raw_products = read_csv(RAW_DIR / "products.csv")
    clean_products: list[dict[str, str]] = []
    category_map = {
        "elektronik": "Elektronik",
        "ev ve yaşam": "Ev ve Yaşam",
        "ofis": "Ofis",
        "spor": "Spor",
        "kitap": "Kitap",
    }
    for r in raw_products:
        pid = r["ProductID"].strip()
        pname = r["ProductName"].strip()
        raw_cat = r["Category"].strip()
        cat = category_map.get(raw_cat.lower(), raw_cat)
        raw_price = r["UnitPrice"].strip()
        if raw_price == "hatalı_fiyat" and pid == "P013":
            price = recovered_p013_price
        else:
            price = f"{round_money(Decimal(raw_price)):.2f}"
        cost = f"{round_money(Decimal(r['UnitCost'].strip())):.2f}"
        clean_products.append(
            {
                "ProductID": pid,
                "ProductName": pname,
                "Category": cat,
                "UnitPrice": price,
                "UnitCost": cost,
            }
        )
    valid_product_ids = {r["ProductID"] for r in clean_products}
    write_csv(
        CLEAN_DIR / "products.csv",
        ["ProductID", "ProductName", "Category", "UnitPrice", "UnitCost"],
        clean_products,
    )

    # 3. CUSTOMERS
    raw_customers = read_csv(RAW_DIR / "customers.csv")
    clean_customers: list[dict[str, str]] = []
    seen_customer_ids: set[str] = set()
    segment_map = {
        "bireysel": "Bireysel",
        "kurumsal": "Kurumsal",
        "kobi": "KOBİ",
        "kobi̇": "KOBİ",
    }
    for line_no, r in enumerate(raw_customers, start=2):
        cid = r["CustomerID"].strip()
        if cid in seen_customer_ids:
            quarantine.append(
                {
                    "SourceFile": "customers.csv",
                    "SourceLine": str(line_no),
                    "RecordKey": cid,
                    "IssueCategory": "Duplicate",
                    "Reason": f"Tekrarlı birincil anahtar (CustomerID={cid}); ilk kayıt korundu.",
                }
            )
            continue
        seen_customer_ids.add(cid)

        cname = r["CustomerName"].strip()
        if cname == "DENIZ KAYA":
            cname = "Deniz Kaya"

        city = r["City"].strip() or "Bilinmiyor"
        rid = r["RegionID"].strip()
        raw_seg = r["Segment"].strip()
        seg = segment_map.get(raw_seg.lower(), raw_seg)
        join_date = parse_order_date(r["JoinDate"])
        assert join_date is not None, f"Geçersiz JoinDate: {r}"
        # E-posta isteğe bağlı iletişim alanı olduğundan boş bırakılabilir (Power BI'da null)
        email = r["Email"].strip()

        clean_customers.append(
            {
                "CustomerID": cid,
                "CustomerName": cname,
                "City": city,
                "RegionID": rid,
                "Segment": seg,
                "JoinDate": join_date,
                "Email": email,
            }
        )
    valid_customer_ids = {r["CustomerID"] for r in clean_customers}
    write_csv(
        CLEAN_DIR / "customers.csv",
        ["CustomerID", "CustomerName", "City", "RegionID", "Segment", "JoinDate", "Email"],
        clean_customers,
    )

    # 4. ORDERS
    raw_orders = read_csv(RAW_DIR / "orders.csv")
    clean_orders: list[dict[str, str]] = []
    channel_map = {"web": "Web", "mobil": "Mobil", "mağaza": "Mağaza"}
    quarantined_order_ids: set[str] = set()

    for line_no, r in enumerate(raw_orders, start=2):
        oid = r["OrderID"].strip()
        cid = r["CustomerID"].strip()
        rid = r["RegionID"].strip()
        parsed_date = parse_order_date(r["OrderDate"])

        if cid not in valid_customer_ids:
            quarantined_order_ids.add(oid)
            quarantine.append(
                {
                    "SourceFile": "orders.csv",
                    "SourceLine": str(line_no),
                    "RecordKey": oid,
                    "IssueCategory": "ReferentialIntegrity",
                    "Reason": f"Geçersiz CustomerID ({cid}); customers.csv içinde karşılığı yok.",
                }
            )
            continue

        if parsed_date is None:
            quarantined_order_ids.add(oid)
            quarantine.append(
                {
                    "SourceFile": "orders.csv",
                    "SourceLine": str(line_no),
                    "RecordKey": oid,
                    "IssueCategory": "InvalidDate",
                    "Reason": f"Geçersiz takvim tarihi ({r['OrderDate']}); tarih onarılamaz.",
                }
            )
            continue

        assert rid in valid_region_ids, f"Geçersiz RegionID: {rid}"
        status = r["OrderStatus"].strip() or "Bilinmiyor"
        raw_ch = r["SalesChannel"].strip()
        channel = channel_map.get(raw_ch.lower(), raw_ch)

        clean_orders.append(
            {
                "OrderID": oid,
                "CustomerID": cid,
                "OrderDate": parsed_date,
                "RegionID": rid,
                "OrderStatus": status,
                "SalesChannel": channel,
            }
        )
    valid_order_ids = {r["OrderID"] for r in clean_orders}
    write_csv(
        CLEAN_DIR / "orders.csv",
        ["OrderID", "CustomerID", "OrderDate", "RegionID", "OrderStatus", "SalesChannel"],
        clean_orders,
    )

    # 5. ORDER_DETAILS
    clean_od: list[dict[str, str]] = []
    seen_od_ids: set[str] = set()

    for line_no, r in enumerate(raw_od, start=2):
        odid = r["OrderDetailID"].strip()
        oid = r["OrderID"].strip()
        pid = r["ProductID"].strip()

        if odid in seen_od_ids:
            quarantine.append(
                {
                    "SourceFile": "order_details.csv",
                    "SourceLine": str(line_no),
                    "RecordKey": odid,
                    "IssueCategory": "Duplicate",
                    "Reason": f"Birebir tekrarlı sipariş satırı (OrderDetailID={odid}).",
                }
            )
            continue
        seen_od_ids.add(odid)

        if oid in quarantined_order_ids or oid not in valid_order_ids:
            quarantine.append(
                {
                    "SourceFile": "order_details.csv",
                    "SourceLine": str(line_no),
                    "RecordKey": odid,
                    "IssueCategory": "CascadingOrderQuarantine",
                    "Reason": f"Bağlı sipariş başlığı ({oid}) karantinaya alındığı için satır dışlandı.",
                }
            )
            continue

        if pid not in valid_product_ids:
            quarantine.append(
                {
                    "SourceFile": "order_details.csv",
                    "SourceLine": str(line_no),
                    "RecordKey": odid,
                    "IssueCategory": "ReferentialIntegrity",
                    "Reason": f"Geçersiz ProductID ({pid}); products.csv içinde karşılığı yok.",
                }
            )
            continue

        raw_qty = r["Quantity"].strip()
        qty = 2 if raw_qty.lower() == "iki" else int(raw_qty)
        unit_price = round_money(Decimal(r["UnitPrice"].strip()))

        raw_disc = r["DiscountRate"].strip()
        raw_lt = r["LineTotal"].strip()
        gross = Decimal(qty) * unit_price

        if raw_disc == "":
            # LineTotal üzerinden matematiksel doğrulama: 1 - (LineTotal / Gross)
            lt_dec = Decimal(raw_lt)
            inferred_disc = (Decimal("1") - (lt_dec / gross)).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            disc = inferred_disc
        else:
            disc = Decimal(raw_disc).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        line_total = round_money(gross * (Decimal("1") - disc))

        clean_od.append(
            {
                "OrderDetailID": odid,
                "OrderID": oid,
                "ProductID": pid,
                "Quantity": str(qty),
                "UnitPrice": f"{unit_price:.2f}",
                "DiscountRate": f"{disc:.2f}",
                "LineTotal": f"{line_total:.2f}",
            }
        )

    write_csv(
        CLEAN_DIR / "order_details.csv",
        ["OrderDetailID", "OrderID", "ProductID", "Quantity", "UnitPrice", "DiscountRate", "LineTotal"],
        clean_od,
    )

    # 6. CALENDAR (2024-01-01 – 2025-12-31, 731 gün)
    cal_rows = generate_calendar()
    cal_fields = [
        "Date",
        "Year",
        "QuarterNumber",
        "QuarterName",
        "MonthNumber",
        "MonthName",
        "YearMonth",
        "YearMonthSort",
        "DayOfWeek",
        "DayName",
        "IsWeekend",
    ]
    write_csv(RAW_DIR / "calendar.csv", cal_fields, cal_rows)
    write_csv(CLEAN_DIR / "calendar.csv", cal_fields, cal_rows)

    # 7. QUARANTINE LOG
    write_csv(
        QUARANTINE_DIR / "rejected_records.csv",
        ["SourceFile", "SourceLine", "RecordKey", "IssueCategory", "Reason"],
        quarantine,
    )

    # 8. MODÜL 4 PRATİK DOSYASI: regional_targets_wide.csv (Unpivot / Pivot uygulaması)
    wide_fields = [
        "RegionID",
        "RegionName",
        "2024_Q1",
        "2024_Q2",
        "2024_Q3",
        "2024_Q4",
        "2025_Q1",
        "2025_Q2",
        "2025_Q3",
        "2025_Q4",
    ]
    base_targets = {
        "R01": 4500000,
        "R02": 5200000,
        "R03": 6100000,
        "R04": 5400000,
        "R05": 6500000,
        "R06": 5000000,
        "R07": 6000000,
        "R08": 7000000,
    }
    q_mults = [0.92, 1.00, 1.05, 1.15, 0.98, 1.06, 1.12, 1.22]
    wide_rows: list[dict[str, str]] = []
    for r in clean_regions:
        rid = r["RegionID"]
        base = base_targets[rid]
        row = {"RegionID": rid, "RegionName": r["RegionName"]}
        for q_col, mult in zip(wide_fields[2:], q_mults):
            row[q_col] = str(int(round(base * mult, -3)))
        wide_rows.append(row)
    write_csv(TRANSFORM_DIR / "regional_targets_wide.csv", wide_fields, wide_rows)

    # 9. MODÜL 5 PRATİK DOSYASI: orders_2025_dec_extra.csv (Append Queries uygulaması)
    # Ana orders.csv 2025-12-16'da bittiği için 2025-12-17 .. 2025-12-31 arası 25 yeni sipariş üretir.
    rng = random.Random(202512)
    cust_by_id = {c["CustomerID"]: c for c in clean_customers}
    cust_ids_sorted = sorted(cust_by_id.keys())
    statuses = ["Tamamlandı", "Tamamlandı", "Tamamlandı", "Tamamlandı", "Beklemede", "İade", "İptal"]
    channels = ["Web", "Mobil", "Mağaza"]
    append_rows: list[dict[str, str]] = []
    for idx in range(1, 26):
        oid = f"O{3200 + idx:05d}"
        cid = rng.choice(cust_ids_sorted)
        rid = cust_by_id[cid]["RegionID"]
        day_offset = rng.randint(0, 14)
        odate = (datetime.date(2025, 12, 17) + datetime.timedelta(days=day_offset)).isoformat()
        append_rows.append(
            {
                "OrderID": oid,
                "CustomerID": cid,
                "OrderDate": odate,
                "RegionID": rid,
                "OrderStatus": rng.choice(statuses),
                "SalesChannel": rng.choice(channels),
            }
        )
    write_csv(
        APPEND_DIR / "orders_2025_dec_extra.csv",
        ["OrderID", "CustomerID", "OrderDate", "RegionID", "OrderStatus", "SalesChannel"],
        append_rows,
    )

    print("Temiz veri setleri, calendar.csv, karantina günlüğü ve pratik dosyalar başarıyla üretildi.")
    print(f"  regions      : {len(raw_regions)} ham -> {len(clean_regions)} temiz")
    print(f"  products     : {len(raw_products)} ham -> {len(clean_products)} temiz")
    print(f"  customers    : {len(raw_customers)} ham -> {len(clean_customers)} temiz")
    print(f"  orders       : {len(raw_orders)} ham -> {len(clean_orders)} temiz")
    print(f"  order_details: {len(raw_od)} ham -> {len(clean_od)} temiz")
    print(f"  calendar     : {len(cal_rows)} gün (2024-01-01 – 2025-12-31)")
    print(f"  quarantine   : {len(quarantine)} kayıt")


if __name__ == "__main__":
    main()
