"""Dataset definitions shared by the download and validation scripts."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
METADATA = ROOT / "data" / "metadata"

# A fixed window keeps every lesson's expected output reproducible.
START = "2023-01-01"
END = "2025-12-31"

OHLCV = ["date", "open", "high", "low", "close", "volume"]

YAHOO_TERMS = (
    "Yahoo Finance data is for personal, informational use under Yahoo's terms. "
    "Do not redistribute this file; each user should download their own copy."
)
YAHOO_ADJUSTMENT = "Split-adjusted by the provider; NOT adjusted for dividends."

DATASETS = {
    "eurusd": {
        "instrument": "EUR/USD ECB euro reference rate",
        "provider": "European Central Bank (ECB Data Portal)",
        "symbol": "EXR.D.USD.EUR.SP00.A",
        "frequency": "daily (TARGET business days)",
        "timezone": "Europe/Frankfurt",
        "currency": "USD per 1 EUR",
        "price_adjustment": "None. One reference rate per day (about 14:15 CET); no OHLC or volume.",
        "license": "Free reuse with the source acknowledged as the ECB. Reference rate, not a tradable quote.",
        "source_url": "https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A",
        "columns": ["date", "close"],
        "min_rows": 700,
    },
    "btcusd": {
        "instrument": "Bitcoin / Tether (BTCUSDT), used as a BTC/USD proxy",
        "provider": "Binance public data",
        "symbol": "BTCUSDT",
        "frequency": "daily (7 days a week)",
        "timezone": "UTC",
        "currency": "USDT per 1 BTC (USDT is not exactly 1 USD)",
        "price_adjustment": "None",
        "license": "Public historical archive; check Binance's terms before redistribution or commercial use.",
        "source_url": "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1d/",
        "columns": OHLCV,
        "min_rows": 1090,
    },
    "btcusd_1h": {
        "instrument": "Bitcoin / Tether (BTCUSDT), hourly, October 2025",
        "provider": "Binance public data",
        "symbol": "BTCUSDT",
        "frequency": "hourly",
        "timezone": "UTC",
        "currency": "USDT per 1 BTC (USDT is not exactly 1 USD)",
        "price_adjustment": "None",
        "license": "Public historical archive; check Binance's terms before redistribution or commercial use.",
        "source_url": "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1h/",
        "columns": ["open_time_ms", "open", "high", "low", "close", "volume"],
        "min_rows": 740,
    },
    "aapl": {
        "instrument": "Apple Inc. common stock",
        "provider": "Yahoo Finance",
        "symbol": "AAPL",
        "frequency": "daily (exchange trading days)",
        "timezone": "America/New_York",
        "currency": "USD",
        "price_adjustment": YAHOO_ADJUSTMENT,
        "license": YAHOO_TERMS,
        "source_url": "https://finance.yahoo.com/quote/AAPL/history",
        "columns": OHLCV,
        "min_rows": 740,
    },
    "sp500": {
        "instrument": "S&P 500 index (price index, no dividends)",
        "provider": "Yahoo Finance",
        "symbol": "^GSPC",
        "frequency": "daily (exchange trading days)",
        "timezone": "America/New_York",
        "currency": "USD (index points)",
        "price_adjustment": "None (price index)",
        "license": YAHOO_TERMS,
        "source_url": "https://finance.yahoo.com/quote/%5EGSPC/history",
        "columns": OHLCV,
        "min_rows": 740,
    },
    "gold": {
        "instrument": "COMEX gold futures, front-month continuous",
        "provider": "Yahoo Finance",
        "symbol": "GC=F",
        "frequency": "daily (exchange trading days)",
        "timezone": "America/New_York",
        "currency": "USD per troy ounce",
        "price_adjustment": "Unadjusted continuous front-month series; contract rolls can create price gaps.",
        "license": YAHOO_TERMS,
        "source_url": "https://finance.yahoo.com/quote/GC%3DF/history",
        "columns": OHLCV,
        "min_rows": 740,
    },
    "treasury": {
        "instrument": "US Treasury par yield curve rates",
        "provider": "US Department of the Treasury",
        "symbol": "Daily Treasury Par Yield Curve (3 Mo, 2 Yr, 10 Yr, 30 Yr)",
        "frequency": "daily (US bond market business days)",
        "timezone": "America/New_York",
        "currency": "percent per year",
        "price_adjustment": "Not applicable (yields)",
        "license": "US government data, public domain.",
        "source_url": "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve",
        "columns": ["date", "us3m", "us2y", "us10y", "us30y"],
        "min_rows": 740,
    },
}