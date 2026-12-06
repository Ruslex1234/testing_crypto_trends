# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-14 to 2026-12-05, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 125s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0012**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.7% | +0.1 bp |
| 0.098-0.210 | 34,610 | 49.6% | +0.3 bp |
| 0.210-0.292 | 11,537 | 49.4% | -0.3 bp |
| 0.292-0.372 | 5,768 | 49.4% | -0.2 bp |
| 0.372-0.554 | 4,615 | 49.5% | +0.0 bp |
| 0.554-1.135 | 1,154 | 48.0% | -3.1 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.3 | 46% | -3.7 bp | -4.8 | -2.6 | $-1.71 | $1138 |
| 0.04% (perp maker both sides) | 20% | stop 3x hourly vol | 37.3 | 46% | -3.8 bp | -5.4 | -2.3 | $-1.76 | $1168 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.3 | 47% | -3.9 bp | -5.5 | -2.3 | $-1.80 | $1175 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.3 | 43% | -7.7 bp | -8.8 | -6.6 | $-3.58 | $2204 |
| 0.08% (maker in, taker out) | 20% | stop 3x hourly vol | 37.3 | 43% | -7.8 bp | -9.4 | -6.3 | $-3.62 | $2220 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.3 | 43% | -7.9 bp | -9.5 | -6.3 | $-3.66 | $2232 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.3 | 40% | -11.7 bp | -12.8 | -10.6 | $-5.44 | $3308 |
| 0.12% (perp taker both sides) | 20% | stop 3x hourly vol | 37.3 | 40% | -11.8 bp | -13.4 | -10.3 | $-5.49 | $3324 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.3 | 40% | -11.9 bp | -13.5 | -10.3 | $-5.53 | $3344 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.3 | 34% | -19.7 bp | -20.8 | -18.6 | $-9.17 | $5529 |
| 0.20% (taker + slippage) | 20% | stop 3x hourly vol | 37.3 | 35% | -19.8 bp | -21.4 | -18.3 | $-9.22 | $5556 |
| 0.20% (taker + slippage) | 20% | no stop | 37.3 | 35% | -19.9 bp | -21.5 | -18.3 | $-9.25 | $5580 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -2.2 | +6.5 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.6 bp | -1.5 | -3.6 | $-0.40 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.3 bp | -4.9 | -8.1 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.3 | 43% | -7.3 bp | -7.3 | -7.3 | $-15.90 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.4 | -7.6 | $-5.67 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.6 | -7.7 | $-18.24 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.5 | 43% | -7.8 bp | -7.9 | -7.7 | $-1.91 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.0 bp | -8.3 | -7.6 | $-7.16 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.2 bp | -8.2 | -8.2 | $-6.20 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.3 | -8.2 | $-19.68 |
| Hour of day seasonality (past only) | stop 2x hourly vol | 58.3 | 42% | -8.5 bp | -8.0 | -9.1 | $-6.16 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.3 bp | -9.8 | -8.7 | $-2.05 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -13.8 | -12.2 | $-2.00 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-13.1 bp per bet**, 3.7 bets/day, $-0.42/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 327 | 40% | -5.7 bp | -4.8 |
| ETH | 269 | 47% | -4.0 bp | -5.0 |
| SOL | 257 | 46% | -7.6 bp | -10.7 |
| XRP | 299 | 39% | -16.6 bp | -23.5 |
| DOGE | 250 | 45% | -7.4 bp | -15.5 |
| ADA | 258 | 45% | -9.7 bp | -18.0 |
| AVAX | 284 | 46% | -9.7 bp | -11.6 |
| LINK | 280 | 44% | -11.4 bp | -16.9 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
