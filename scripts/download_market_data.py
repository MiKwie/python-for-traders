"""Download genuine historical data, validate it, and cache browser-ready CSV files.

Usage: python scripts/download_market_data.py [dataset ...]

An approved cached file is only replaced after the new download passes validation.
If a provider fails, the existing cache is kept and the script exits with status 1.
"""

import csv
import io
import json
import sys
import urllib.request
import zipfile
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from market_data_config import DATASETS, END, METADATA, PROCESSED, RAW, START
from validate_market_data import validate_rows

try:  # Use the operating system's certificate store where available.
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def save_raw(name, content):
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / name).write_bytes(content)


def number(value, digits=6):
    text = f"{float(value):.{digits}f}".rstrip("0").rstrip(".")
    return text or "0"


def load_eurusd(name):
    url = f"{DATASETS[name]['source_url']}?startPeriod={START}&endPeriod={END}&format=csvdata"
    content = fetch(url)
    save_raw("eurusd_ecb.csv", content)
    rows = csv.DictReader(io.StringIO(content.decode("utf-8")))
    return [[r["TIME_PERIOD"], number(r["OBS_VALUE"])] for r in rows if r["OBS_VALUE"]]


def binance_rows(interval, months):
    for month in months:
        filename = f"BTCUSDT-{interval}-{month}"
        content = fetch(
            f"https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/{interval}/{filename}.zip"
        )
        save_raw(f"{filename}.zip", content)
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            text = archive.read(f"{filename}.csv").decode("utf-8")
        for row in csv.reader(io.StringIO(text)):
            if not row[0].isdigit():
                continue
            opened = int(row[0])
            # Binance switched spot archives from milliseconds to microseconds in 2025.
            if opened > 10**14:
                opened //= 1000
            yield opened, [number(v) for v in row[1:6]]


def load_btcusd(name):
    months = [f"{y}-{m:02d}" for y in range(int(START[:4]), int(END[:4]) + 1) for m in range(1, 13)]
    return [
        [datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d"), *values]
        for ms, values in binance_rows("1d", months)
    ]


def load_btcusd_1h(name):
    return [[str(ms), *values] for ms, values in binance_rows("1h", ["2025-10"])]


def load_yahoo(name):
    symbol = urllib.request.quote(DATASETS[name]["symbol"])
    begin = int(datetime.fromisoformat(START).replace(tzinfo=timezone.utc).timestamp())
    finish = int(datetime.fromisoformat(END).replace(tzinfo=timezone.utc).timestamp()) + 86400
    content = fetch(
        f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
        f"?period1={begin}&period2={finish}&interval=1d"
    )
    save_raw(f"{name}_yahoo.json", content)
    result = json.loads(content)["chart"]["result"][0]
    zone = ZoneInfo(DATASETS[name]["timezone"])
    quote = result["indicators"]["quote"][0]
    rows = []
    for i, stamp in enumerate(result["timestamp"]):
        values = [quote[c][i] for c in ("open", "high", "low", "close", "volume")]
        if any(v is None for v in values):
            print(f"  {name}: provider returned an incomplete bar at index {i}; row dropped, not filled")
            continue
        day = datetime.fromtimestamp(stamp, zone).strftime("%Y-%m-%d")
        rows.append([day, *[number(v, 4) for v in values]])
    return rows


def load_treasury(name):
    fields = ["3 Mo", "2 Yr", "10 Yr", "30 Yr"]
    rows = []
    for year in range(int(START[:4]), int(END[:4]) + 1):
        content = fetch(
            "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
            f"daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve"
            f"&field_tdr_date_value={year}&page&_format=csv"
        )
        save_raw(f"treasury_{year}.csv", content)
        for r in csv.DictReader(io.StringIO(content.decode("utf-8"))):
            day = datetime.strptime(r["Date"], "%m/%d/%Y").strftime("%Y-%m-%d")
            rows.append([day, *[number(r[f]) for f in fields]])
    return rows


LOADERS = {
    "eurusd": load_eurusd,
    "btcusd": load_btcusd,
    "btcusd_1h": load_btcusd_1h,
    "aapl": load_yahoo,
    "sp500": load_yahoo,
    "gold": load_yahoo,
    "treasury": load_treasury,
}


def build(name):
    rows = sorted(LOADERS[name](name))
    if name != "btcusd_1h":
        rows = [r for r in rows if START <= r[0] <= END]
    problems = validate_rows(name, DATASETS[name]["columns"], rows)
    if problems:
        raise ValueError("; ".join(problems[:5]))

    PROCESSED.mkdir(parents=True, exist_ok=True)
    METADATA.mkdir(parents=True, exist_ok=True)
    with open(PROCESSED / f"{name}.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(DATASETS[name]["columns"])
        writer.writerows(rows)

    info = {k: v for k, v in DATASETS[name].items() if k not in ("columns", "min_rows")}
    info.update(
        dataset=name,
        columns=DATASETS[name]["columns"],
        rows=len(rows),
        date_range=[rows[0][0], rows[-1][0]],
        downloaded_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )
    if name == "btcusd_1h":
        info["date_range"] = ["2025-10-01", "2025-10-31"]
    (METADATA / f"{name}.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    return len(rows)


def main(names):
    failed = False
    for name in names or DATASETS:
        try:
            print(f"{name}: {build(name)} rows saved")
        except Exception as error:
            failed = True
            cached = (PROCESSED / f"{name}.csv").exists()
            print(f"{name}: FAILED ({error}). {'Keeping cached file.' if cached else 'NO DATASET AVAILABLE.'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))