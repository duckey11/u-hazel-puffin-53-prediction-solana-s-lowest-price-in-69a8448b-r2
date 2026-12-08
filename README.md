# Prediction: Solana's Lowest Price in the Next 24 Hours — Round 2

[![make.fun bounty](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/duckey11/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-r2/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/duckey11/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-r2/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): one line calling SOL's lowest price in USD over the next 24 hours, with a short reason.

## The call

> SOL bottoms at $58.85 in the next 24 hours, holding the $58.63 shelf tested twice in 48 hours as the 7-day -18.6% flush runs out of sellers.

## Why this number

The floor is rising and holding, not retesting lower. The $58.60s shelf was tested and held twice in 48 hours: the 24-hour low printed at $58.63, with hourly closes at $58.76 and $58.88 in the same band. The 7-day flush already ran -18.6%, so sellers are spent, and the next 24-hour low prints just above the shelf that already held: $58.85.

Data basis (CoinGecko, 8 Dec 2026 ~22:45 UTC): SOL $59.96-59.99, 24h low $58.63, 24h high $61.09, 24h +0.94%, 7-day -18.56%; daily closes 5 Dec $57.54, 6 Dec $56.57, 7 Dec $61.15, 8 Dec 00:00 UTC $59.16.

## Run

```sh
python3 main.py
```

Writes one line to `/output/entry.txt`. Deterministic: no network, no clock, no randomness, so repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
