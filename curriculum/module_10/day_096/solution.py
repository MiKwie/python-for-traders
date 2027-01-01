def run_backtest(signals, config):
    """Simulate the signal column with a one-day delay and costs."""
    out = signals.copy()
    out["position"] = out["signal"].shift(1).fillna(0)
    out["returns"] = out["close"].pct_change().fillna(0)
    turnover = out["position"].diff().abs().fillna(0)
    out["cost"] = turnover * config.cost_bps / 10_000
    out["net"] = out["position"] * out["returns"] - out["cost"]
    out["equity"] = (1 + out["net"]).cumprod()
    out["hold"] = (1 + out["returns"]).cumprod()
    return out


# --- Try it ---
from research_kit import StrategyConfig, add_indicators, generate_signals, load_prices

config = StrategyConfig("Trend")
features = add_indicators(load_prices("data/aapl.csv"), config.fast, config.slow)
result = run_backtest(generate_signals(features, config), config)
print(result[["position", "net", "equity", "hold"]].tail(3).round(4))
