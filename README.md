[![make.fun · predicted-crypto-week-02](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/guanbolan20030819-netizen/predicted-bubu-bot/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/guanbolan20030819-netizen/predicted-bubu-bot/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02)

# predicted-bot-recorded

Dry-run rebuild of a low-volatility BTC + ETH trend-following bot for `predicted.gg`.

## Strategy Parameters

- **Universe**: `BTC`, `ETH`
- **Signal**: Hourly `EMA48` vs `EMA168` (`LONG` when `EMA48 > EMA168`, otherwise `FLAT`)
- **Position sizing**: `0.15x` per coin (max `0.30x` combined)
- **Daily risk guardrails**:
  - Take-profit: `+2.0%` daily PnL -> flatten (`0.0x`)
  - Stop-loss: `-1.0%` daily PnL -> flatten (`0.0x`)

## Safety Boundaries

- Strictly **dry-run only** (`PredictedLowVolBot(dry_run=True)` refuses live execution).
- Contains **no API keys, credentials, or secrets**.

## Files

- `strategy.py` — EMA calculation, input validation, and `signal()` decision logic.
- `bot.py` — Dry-run bot orchestrator over BTC and ETH price series.
- `main.py` — Sample dry-run CLI entry point.
- `result.md` — Execution record, test output, and Antigravity transcript path.

## Quick Run

```bash
python main.py
```
