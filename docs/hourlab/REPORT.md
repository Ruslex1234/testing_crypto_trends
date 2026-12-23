# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-31 to 2026-12-21, 138,152 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 82s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0044**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,588 | 49.7% | +0.3 bp |
| 0.099-0.211 | 34,553 | 49.7% | +0.8 bp |
| 0.211-0.293 | 11,518 | 49.4% | +0.8 bp |
| 0.293-0.375 | 5,759 | 49.3% | +2.0 bp |
| 0.375-0.564 | 4,607 | 50.4% | -1.5 bp |
| 0.564-1.279 | 1,152 | 48.3% | -1.5 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 2% | no stop | 3.8 | 48% | -2.6 bp | -3.2 | -2.0 | $-0.12 | $159 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.6 | 47% | -3.1 bp | -5.4 | -0.8 | $-1.43 | $1095 |
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.6 | 46% | -3.3 bp | -5.2 | -1.6 | $-1.57 | $1112 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.8 | 45% | -6.6 bp | -7.2 | -6.0 | $-0.32 | $227 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.6 | 44% | -7.1 bp | -9.4 | -4.8 | $-3.31 | $2070 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.6 | 43% | -7.3 bp | -9.2 | -5.6 | $-3.44 | $2122 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.8 | 42% | -10.6 bp | -11.2 | -10.0 | $-0.51 | $317 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.6 | 41% | -11.1 bp | -13.4 | -8.8 | $-5.19 | $3136 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.6 | 40% | -11.3 bp | -13.2 | -9.6 | $-5.32 | $3206 |
| 0.20% (taker + slippage) | 2% | no stop | 3.8 | 37% | -18.6 bp | -19.2 | -18.0 | $-0.89 | $537 |
| 0.20% (taker + slippage) | 20% | no stop | 37.6 | 35% | -19.1 bp | -21.4 | -16.8 | $-8.95 | $5377 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.6 | 35% | -19.3 bp | -21.2 | -17.6 | $-9.08 | $5457 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -3.0 bp | +0.8 | -6.7 | $-0.46 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.3 bp | -4.1 | -9.1 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.2 | -7.4 | $-15.94 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.4 | 40% | -7.4 bp | -7.4 | -7.4 | $-5.59 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.5 | -7.8 | $-18.15 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.6 | 43% | -7.8 bp | -6.8 | -8.7 | $-2.02 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.2 bp | -8.2 | -8.1 | $-7.35 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.5 | -8.1 | $-19.76 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.4 | 43% | -8.4 bp | -8.1 | -8.6 | $-6.31 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.9 | 42% | -8.6 bp | -8.0 | -9.5 | $-6.13 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.5 bp | -9.6 | -9.4 | $-2.11 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.4 bp | -14.1 | -10.7 | $-1.90 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-6.0 bp per bet**, 3.8 bets/day, $-0.32/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 350 | 41% | -6.5 bp | -7.6 |
| ETH | 303 | 46% | -3.1 bp | +5.5 |
| SOL | 273 | 50% | +0.8 bp | -1.2 |
| XRP | 291 | 44% | -7.2 bp | -11.4 |
| DOGE | 266 | 46% | -8.4 bp | -4.7 |
| ADA | 288 | 45% | -9.7 bp | -14.3 |
| AVAX | 256 | 48% | -5.5 bp | -1.3 |
| LINK | 279 | 43% | -13.2 bp | -12.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
