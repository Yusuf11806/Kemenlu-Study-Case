import os
import time
import requests
import mysql.connector

API_URL = "https://comtradeapi.un.org/data/v1/get/C/A/HS"
SUBSCRIPTION_KEY = os.getenv("COMTRADE_API_KEY", "349cf65116fbd09582e2104c0e1f4f6")

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "", 
}

PARTNER_NAMES = {
    156: "China",
    392: "Japan",
    699: "India",
    842: "USA",
    410: "South Korea",
}

YEARS = [2020, 2021, 2022, 2023, 2024, 2025]
FLOWS = {"X": "Export", "M": "Import"}


def fetch_chunk(year, flow_code, max_retries=3):
    params = {
        "period": str(year),
        "reporterCode": "360",
        "partnerCode": "156,392,699,842,410",
        "flowCode": flow_code,
        "cmdCode": "AG4",
        "customsCode": "C00",
        "motCode": "0",
        "partner2Code": "0",
        "breakdownMode": "plus",
        "includeDesc": "True",
    }
    headers = {"Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY}

    for attempt in range(1, max_retries + 1):
        try:
            resp = requests.get(API_URL, params=params, headers=headers, timeout=60)
            if resp.status_code == 200:
                return resp.json().get("data", [])
            if resp.status_code in (429, 500, 502, 503, 504):
                wait = 2 ** attempt
                print(f"  [HTTP {resp.status_code}] Retrying in {wait}s...", flush=True)
                time.sleep(wait)
                continue
            resp.raise_for_status()
        except requests.RequestException as exc:
            wait = 2 ** attempt
            print(f"  [Error] {exc} — retrying in {wait}s...", flush=True)
            time.sleep(wait)

    raise RuntimeError(f"Failed to fetch {year} | {flow_code} after {max_retries} attempts.")


def init_db(cursor):
    cursor.execute("CREATE DATABASE IF NOT EXISTS kemlu_trade_db")
    cursor.execute("USE kemlu_trade_db")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trade_data (
            id INT AUTO_INCREMENT PRIMARY KEY,
            Reporter_Code INT NOT NULL,
            Partner_Code INT NOT NULL,
            Partner VARCHAR(100) NOT NULL,
            HS_Code VARCHAR(10) NOT NULL,
            Produk_Label VARCHAR(255) NOT NULL,
            Year INT NOT NULL,
            Trade_Flow VARCHAR(10) NOT NULL,
            Trade_Value DOUBLE NOT NULL DEFAULT 0,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            UNIQUE KEY uq_trade_record (Reporter_Code, Partner_Code, HS_Code, Year, Trade_Flow)
        )
    """)


def main():
    if SUBSCRIPTION_KEY == "your-subscription-key":
        print("ERROR: Set COMTRADE_API_KEY first before running ingest.py.")
        return

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    init_db(cursor)

    sql = """
        INSERT INTO trade_data
            (Reporter_Code, Partner_Code, Partner, HS_Code, Produk_Label, Year, Trade_Flow, Trade_Value)
        VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            Produk_Label = VALUES(Produk_Label),
            Trade_Value  = VALUES(Trade_Value)
    """

    total = 0
    try:
        for year in YEARS:
            for flow_code, flow_label in FLOWS.items():
                print(f"Fetching {year} | {flow_label}...", flush=True)
                records = fetch_chunk(year, flow_code)
                rows = []
                for r in records:
                    p_code = r.get("partnerCode")
                    partner_name = PARTNER_NAMES.get(p_code, r.get("partnerDesc") or str(p_code))
                    hs_code = str(r.get("cmdCode", "")).strip()
                    label = (r.get("cmdDesc") or f"HS {hs_code}").strip()[:255]
                    val = float(r.get("primaryValue") or 0.0)
                    rows.append((360, int(p_code), partner_name, hs_code, label, year, flow_label, val))

                if rows:
                    cursor.executemany(sql, rows)
                    conn.commit()
                    total += len(rows)
                print(f"  Saved {len(rows)} rows (Total: {total})", flush=True)
                time.sleep(1.5)
    finally:
        cursor.close()
        conn.close()

    print(f"\nDone! Total rows saved: {total}")


if __name__ == "__main__":
    main()