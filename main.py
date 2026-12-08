#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis: direction, key catalyst,
exact invalidation level) to /output/entry.txt.

The call is grounded in the live market as of 2026-12-08 ~08:00 CST
(00:00 UTC): BTC ~$47,420, up ~8.6% in 24h after a weekend slide to
~$40,900. The bounce was driven by a $3.65B derivatives open-interest
unwind (largest single-day contraction since October, CryptoQuant Dec 7)
and short liquidations, while the Fed's Dec 9 FOMC decision has a
quarter-point hike priced at 95.6% (CME FedWatch) - i.e. the hike is
already in the price, so the decision removes uncertainty rather than
adding it. Resistance sits at $48,413 and $50,000; support at $45,000.

The program runs in a sandbox with no network, so the call is fixed at
build time from the live data above and written verbatim.
"""

import os
import sys

# Live market snapshot at build time (2026-12-08 ~00:05 UTC).
REFERENCE_PRICE_USD = 47420
PRIOR_DAY_LOW_USD = 40900
RESISTANCE_USD = 48413
TARGET_USD = 50000
INVALIDATION_USD = 45000  # daily close below this kills the call

CALL = (
    "From $47,420, BTC breaks $48,413 and runs to $50,000 tomorrow: "
    "$3.65B of leveraged shorts have already unwound and the Fed's Dec 9 "
    "quarter-point hike is priced at 95.6%, so the decision removes "
    "uncertainty instead of adding it. "
    "The call is dead on a daily close below $45,000."
)


def build_call() -> str:
    """Compose the call from the grounded market snapshot."""
    assert REFERENCE_PRICE_USD > PRIOR_DAY_LOW_USD, "reference must be above the low"
    assert TARGET_USD > RESISTANCE_USD > REFERENCE_PRICE_USD > INVALIDATION_USD
    text = CALL.strip()
    if not 1 <= len(text) <= 400:
        raise ValueError(f"call must be 1-400 chars, got {len(text)}")
    sentences = [s for s in text.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"call must be 1-2 sentences, got {len(sentences)}")
    return text


def main() -> int:
    text = build_call()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
