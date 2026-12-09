"""Sharpest ETH call for the next trading day.

Market snapshot taken at build time (2026-12-09, ~01:25 UTC):
- ETH spot $1,433.58, down about 14% on the week, after a bounce
  from near $1,245 stalled below the $1,500 area.
- The Dec. 8 session high was $1,467.20 and the low $1,407.00, so
  buyers defended $1,400 once but never reclaimed the highs.
- U.S. spot Ether ETFs had net outflows for 15 straight sessions
  through Dec. 7, including $267.6M in December's first sessions.
- The Federal Reserve announces its rate decision on Dec. 9 at
  2 p.m. ET; futures priced a 94.6% chance of a 25bp hike.

Reasoning: a priced-in hike alone is not the shock; the hawkish
2027 projections that come with it are what keep real yields up
and ETF money leaving. With the bounce already rejected under
$1,467.20, that combination points down, through the $1,400
defence, toward a roughly 5% slide. A daily close back above
the Dec. 8 high would show buyers have retaken control and
prove the call wrong, so that exact high is the invalidation.
"""

from pathlib import Path

# Build-time market data (see module docstring for sources).
SPOT = 1433.58
SESSION_HIGH = 1467.20  # Dec. 8 high: the level bulls failed at
SESSION_LOW = 1407.00
ETF_OUTFLOW_SESSIONS = 15
FED_HIKE_BP = 25
FED_HIKE_PROBABILITY = 0.946
WEEKLY_CHANGE = -0.14


def bearish_pressure() -> float:
    """Score 0..1 from trend, flows, and the priced Fed move."""
    trend = min(abs(WEEKLY_CHANGE) / 0.20, 1.0)          # steep weekly slide
    flows = min(ETF_OUTFLOW_SESSIONS / 20, 1.0)          # persistent ETF exits
    policy = FED_HIKE_PROBABILITY                        # hike almost certain
    rejection = 1.0 if SPOT < SESSION_HIGH else 0.0      # bounce was sold
    return 0.30 * trend + 0.30 * flows + 0.25 * policy + 0.15 * rejection


def build_call() -> str:
    pressure = bearish_pressure()
    assert pressure > 0.6, "data no longer supports a short call"
    # A ~5% slide from spot carries ETH through the $1,400 defence
    # and the Dec. 8 low, without needing a crash scenario.
    target = round(SPOT * (1 - 0.05 * pressure / 0.75))
    invalidation = SESSION_HIGH
    # Internal consistency: the target must clear the Dec. 8 low
    # (a real break, not a wick), and the invalidation must sit
    # above spot so reaching it genuinely proves the call wrong.
    assert target < SESSION_LOW < SPOT < invalidation
    assert (SPOT - target) / SPOT > (invalidation - SPOT) / SPOT
    call = (
        f"ETH drops to ${target:,} tomorrow as the Fed's Dec. 9 "
        f"{FED_HIKE_BP}bp hike lands with hawkish 2027 projections. "
        f"A daily close above ${invalidation:,.2f} proves this call wrong."
    )
    assert 1 <= len(call) <= 240, len(call)
    return call


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_call() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
