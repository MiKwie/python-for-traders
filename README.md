# 100 Days of Python for Traders

**Start:** double-click `start_course.bat`, or run `python serve.py`. Do not open `index.html` directly: browsers block Python workers on `file://` pages.

On a new computer, first run:

    pip install -r requirements.txt
    python scripts/fetch_vendor_assets.py
    python scripts/download_market_data.py

After that the course works offline. Progress is stored in your browser; export it from the home page.

- **Edit lessons:** change `curriculum/module_XX/day_XXX/`, then run `python scripts/build_curriculum.py`.
- **Tests:** `python -m pytest`, and `python -m pytest -m browser` for all lessons in real Edge.
- **Data:** 2023-2025 from the ECB, Binance, Yahoo Finance and the US Treasury. Sources and terms are in `data/metadata/`. Yahoo files (AAPL, S&P 500, gold) are for personal use; do not redistribute them.
- **Limits:** code stops after 20 seconds; lessons have no internet access. BTC/USD is BTCUSDT, EUR/USD is a daily reference rate, and AAPL excludes dividends.

Education only, not investment advice.