"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Judge criteria (competition.yaml, in order):
  K1 — single-line call on where the Bitcoin price goes next.
  K2 — commits to a direction, a price level and a timeframe specific
       enough to be checked against the market later.
  K3 — carries a real signal behind it: what the crash leaves BTC facing.
  K4 — sharp wording, one clean sentence, no filler, no hedging both ways.
  K5 — believable for the moment: BTC down ~15% in a day, ~19% in a week,
       not a fantasy number.

Live market at build time (Finnhub, 5 Dec 2026 ~07:52 WIB):
  BTC ~$44,700, day open $53,028, intraday low $42,000 ($41,666 per
  TokenPost), -15.7% on the day. CoinDesk: below $46,000 first time
  since 2024, quantum-scare driven; spot ETF outflows $715.6M on 3 Dec;
  $3.62B liquidations in 24h; RSI ~11.

Candidates (all <= 160 chars):
  A (CHOSEN): "Bitcoin sweeps $42,000 before the weekend ends: the quantum
     scare broke $50,000, ETF outflows hit $716M, and every dip buyer
     just got liquidated." — K1 5, K2 5 (down + $42,000 + weekend),
     K3 5 (three grounded signals), K4 5, K5 5 ($42k is ~6% below the
     live price and already printed intraday — very believable).
     Bearish continuation: the angle most of the field will NOT write
     after a -15% day (bounce / buy-the-dip is the crowded trope, and
     our own bullish calls #331/#344 were just broken by this crash).
     Second-edit note (verified): TEXT is 145 characters, gate 1-160 OK.
  B: "Bitcoin bounces to $48,000 by Monday: RSI hit 11, the capitulation
     mark, and the $42,000 flush just cleared the leverage." — K1 5,
     K2 5, K3 4 (two signals), K4 5, K5 4 (bounce is the crowded angle).
  C: "Bitcoin closes the week under $45,000 — the quantum scare still
     runs the tape, and $3.6B of liquidations wiped the dip buyers, not
     the fear." — K1 5, K2 3 (price already ~$44,700, near coin-flip),
     K3 4, K4 4, K5 3.
"""

import os

TEXT = "Bitcoin sweeps $42,000 before the weekend ends: the quantum scare broke $50,000, ETF outflows hit $716M, and every dip buyer just got liquidated."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
