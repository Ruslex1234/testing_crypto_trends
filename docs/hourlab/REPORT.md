# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-21 to 2026-12-12, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 114s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0081**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.8% | +0.1 bp |
| 0.099-0.211 | 34,610 | 50.1% | +1.4 bp |
| 0.211-0.293 | 11,537 | 49.3% | +0.5 bp |
| 0.293-0.374 | 5,768 | 48.9% | +2.0 bp |
| 0.374-0.555 | 4,615 | 49.2% | +0.5 bp |
| 0.555-1.151 | 1,154 | 49.5% | -3.9 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 10% | no stop | 19.0 | 47% | -2.5 bp | -2.5 | -2.6 | $-0.61 | $496 |
| 0.04% (perp maker both sides) | 10% | stop 2x hourly vol | 19.0 | 46% | -2.7 bp | -2.9 | -2.6 | $-0.65 | $494 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.6 | 46% | -2.8 bp | -3.4 | -2.2 | $-1.32 | $865 |
| 0.08% (maker in, taker out) | 10% | no stop | 19.0 | 44% | -6.5 bp | -6.5 | -6.6 | $-1.56 | $994 |
| 0.08% (maker in, taker out) | 10% | stop 2x hourly vol | 19.0 | 43% | -6.7 bp | -6.9 | -6.6 | $-1.60 | $1043 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.6 | 43% | -6.8 bp | -7.4 | -6.2 | $-3.20 | $1971 |
| 0.12% (perp taker both sides) | 10% | no stop | 19.0 | 41% | -10.5 bp | -10.5 | -10.6 | $-2.51 | $1543 |
| 0.12% (perp taker both sides) | 10% | stop 2x hourly vol | 19.0 | 40% | -10.7 bp | -10.9 | -10.6 | $-2.55 | $1591 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.6 | 40% | -10.8 bp | -11.4 | -10.2 | $-5.08 | $3087 |
| 0.20% (taker + slippage) | 10% | no stop | 19.0 | 36% | -18.5 bp | -18.5 | -18.6 | $-4.41 | $2663 |
| 0.20% (taker + slippage) | 10% | stop 2x hourly vol | 19.0 | 35% | -18.7 bp | -18.9 | -18.6 | $-4.46 | $2695 |
| 0.20% (taker + slippage) | 20% | no stop | 37.6 | 35% | -18.8 bp | -19.4 | -18.2 | $-8.84 | $5328 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.6 bp | -0.9 | -4.3 | $-0.40 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.3 bp | -4.2 | -9.0 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.5 | -7.2 | $-16.01 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.3 | -7.6 | $-5.61 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.4 | -7.9 | $-18.24 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.0 | 43% | -7.8 bp | -6.7 | -8.8 | $-1.95 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.0 bp | -8.3 | -7.8 | $-7.23 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.5 | -8.0 | $-19.70 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.4 | -8.3 | $-6.26 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.1 | 42% | -8.8 bp | -8.6 | -9.2 | $-6.17 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.4 | -9.5 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.9 bp | -14.5 | -11.4 | $-1.99 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 10% of signals, no stop. Second half (unseen when choosing): **-6.6 bp per bet**, 19.0 bets/day, $-1.56/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 1579 | 40% | -6.5 bp | -6.1 |
| ETH | 1468 | 44% | -3.8 bp | -4.3 |
| SOL | 1365 | 44% | -9.7 bp | -9.8 |
| XRP | 1515 | 43% | -8.3 bp | -10.2 |
| DOGE | 1417 | 44% | -7.1 bp | -5.3 |
| ADA | 1349 | 47% | -3.6 bp | -5.6 |
| AVAX | 1344 | 44% | -4.6 bp | -3.7 |
| LINK | 1423 | 45% | -8.7 bp | -7.8 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
