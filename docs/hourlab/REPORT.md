# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-09 to 2026-12-30, 138,152 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 117s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **-0.0029**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.100 | 57,588 | 49.3% | -0.6 bp |
| 0.100-0.214 | 34,553 | 50.0% | -0.2 bp |
| 0.214-0.295 | 11,518 | 49.6% | -1.0 bp |
| 0.295-0.379 | 5,759 | 48.6% | +0.3 bp |
| 0.379-0.564 | 4,607 | 47.6% | -2.7 bp |
| 0.564-1.207 | 1,152 | 50.3% | +0.4 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 50% | -1.9 bp | -7.3 | +2.7 | $-0.05 | $110 |
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.4 | 46% | -4.3 bp | -5.4 | -3.2 | $-2.01 | $1214 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.4 | 46% | -4.3 bp | -5.7 | -3.0 | $-2.02 | $1223 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 47% | -5.9 bp | -11.3 | -1.3 | $-0.15 | $119 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.4 | 42% | -8.3 bp | -9.4 | -7.2 | $-3.88 | $2338 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.4 | 43% | -8.3 bp | -9.7 | -7.0 | $-3.89 | $2346 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 43% | -9.9 bp | -15.3 | -5.3 | $-0.24 | $163 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.4 | 40% | -12.3 bp | -13.4 | -11.2 | $-5.76 | $3461 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.4 | 40% | -12.3 bp | -13.7 | -11.0 | $-5.76 | $3469 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 38% | -17.9 bp | -23.3 | -13.3 | $-0.44 | $265 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.4 | 34% | -20.3 bp | -21.4 | -19.2 | $-9.50 | $5710 |
| 0.20% (taker + slippage) | 20% | no stop | 37.4 | 35% | -20.3 bp | -21.7 | -19.0 | $-9.51 | $5716 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.9 | 49% | -0.6 bp | -1.9 | +4.3 | $-0.01 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.7 bp | +1.6 | -6.9 | $-0.42 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.3 bp | -3.5 | -10.0 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.5 | 43% | -7.3 bp | -7.2 | -7.4 | $-15.91 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.4 | -7.3 | $-5.53 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.2 | -8.0 | $-18.10 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.9 | 43% | -7.7 bp | -5.5 | -9.8 | $-2.02 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.3 bp | -8.3 | -8.3 | $-7.45 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.8 | -7.9 | $-19.85 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.5 | 43% | -8.5 bp | -7.9 | -9.2 | $-5.98 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.1 | -8.8 | $-6.40 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.3 bp | -9.1 | -9.5 | $-2.06 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.8 bp | -15.2 | -10.5 | $-1.97 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top all of signals, no stop. Second half (unseen when choosing): **-8.5 bp per bet**, 191.7 bets/day, $-20.46/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 14397 | 38% | -8.6 bp | -8.9 |
| ETH | 14397 | 42% | -7.8 bp | -8.5 |
| SOL | 14397 | 43% | -8.6 bp | -8.7 |
| XRP | 14397 | 43% | -8.6 bp | -8.7 |
| DOGE | 14397 | 43% | -8.9 bp | -8.9 |
| ADA | 14397 | 44% | -8.4 bp | -7.9 |
| AVAX | 14397 | 44% | -8.4 bp | -7.2 |
| LINK | 14397 | 44% | -8.9 bp | -9.0 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
