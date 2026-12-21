import pytest

from tradingos.backtest import Bar, run_backtest


class BuyAndHold:
    def target_quantity(self, history):
        return 1.0


def test_signal_is_filled_at_next_open_and_final_position_liquidated():
    bars = [
        Bar("d1", 100, 101, 99, 100),
        Bar("d2", 110, 112, 109, 111),
        Bar("d3", 120, 121, 119, 120),
    ]
    result = run_backtest(bars, BuyAndHold(), initial_cash=1_000, fee_bps=0, slippage_bps=0)
    assert result.final_equity == pytest.approx(1_010)
    assert result.trades == 2  # entry and final liquidation


def test_backtest_requires_two_bars():
    with pytest.raises(ValueError):
        run_backtest([Bar("d1", 100, 101, 99, 100)], BuyAndHold())
