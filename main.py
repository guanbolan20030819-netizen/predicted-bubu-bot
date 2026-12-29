"""CLI entry point for the predicted.gg low-vol bot (dry-run simulation)."""

from __future__ import annotations

from pathlib import Path
import shutil

from bot import PredictedLowVolBot

OUTPUT_PREDICTED_PATH = Path("/output/PREDICTED.json")


def copy_predicted_json(
    source_path: Path | None = None,
    dest_path: Path = OUTPUT_PREDICTED_PATH,
) -> bool:
    src = source_path if source_path is not None else Path(__file__).resolve().parent / "PREDICTED.json"
    if not src.is_file():
        return False
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest_path)
    return True


def _sample_series(start: float, step: float, count: int = 200) -> list[float]:
    return [round(start + i * step, 4) for i in range(count)]


def main() -> None:
    copy_predicted_json()
    bot = PredictedLowVolBot(dry_run=True)
    sample_prices = {
        "BTC": _sample_series(start=60000.0, step=15.0, count=200),
        "ETH": _sample_series(start=3000.0, step=-1.5, count=200),
    }

    decisions = bot.evaluate_all(sample_prices, daily_pnl_pct=0.0)
    for asset, decision in decisions.items():
        fast_str = f"{decision.fast_ema:.2f}" if decision.fast_ema is not None else "n/a"
        slow_str = f"{decision.slow_ema:.2f}" if decision.slow_ema is not None else "n/a"
        print(
            f"[DRY-RUN] {asset}: action={decision.action} "
            f"lev={decision.target_leverage:.2f}x "
            f"ema48={fast_str} ema168={slow_str} "
            f"reason={decision.reason}"
        )


if __name__ == "__main__":
    main()
