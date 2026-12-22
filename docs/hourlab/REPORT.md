# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-30 to 2026-12-21, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 130s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0068**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.5% | -0.4 bp |
| 0.098-0.210 | 34,610 | 49.5% | +0.7 bp |
| 0.210-0.294 | 11,537 | 50.1% | +1.2 bp |
| 0.294-0.375 | 5,768 | 50.3% | +2.1 bp |
| 0.375-0.558 | 4,615 | 49.0% | +1.6 bp |
| 0.558-1.208 | 1,154 | 47.5% | -4.0 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 20% | no stop | 37.4 | 47% | -2.1 bp | -3.9 | -0.5 | $-1.00 | $825 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.6 | 47% | -2.2 bp | -4.3 | -0.2 | $-0.26 | $235 |
| 0.04% (perp maker both sides) | 20% | stop 3x hourly vol | 37.4 | 47% | -2.4 bp | -4.0 | -0.9 | $-1.13 | $864 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.4 | 44% | -6.1 bp | -7.9 | -4.5 | $-2.88 | $1765 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.6 | 44% | -6.2 bp | -8.3 | -4.2 | $-0.74 | $490 |
| 0.08% (maker in, taker out) | 20% | stop 3x hourly vol | 37.4 | 44% | -6.4 bp | -8.0 | -4.9 | $-3.00 | $1828 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.4 | 41% | -10.1 bp | -11.9 | -8.5 | $-4.75 | $2869 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.6 | 41% | -10.2 bp | -12.3 | -8.2 | $-1.22 | $763 |
| 0.12% (perp taker both sides) | 20% | stop 3x hourly vol | 37.4 | 40% | -10.4 bp | -12.0 | -8.9 | $-4.87 | $2942 |
| 0.20% (taker + slippage) | 20% | no stop | 37.4 | 35% | -18.1 bp | -19.9 | -16.5 | $-8.49 | $5114 |
| 0.20% (taker + slippage) | 5% | no stop | 9.6 | 37% | -18.2 bp | -20.3 | -16.2 | $-2.17 | $1322 |
| 0.20% (taker + slippage) | 20% | stop 3x hourly vol | 37.4 | 35% | -18.4 bp | -20.0 | -16.9 | $-8.61 | $5187 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -3.0 bp | +0.8 | -6.7 | $-0.46 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.3 bp | -4.2 | -9.1 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.2 | -7.4 | $-15.93 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.4 bp | -7.3 | -7.5 | $-5.59 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.4 | -7.8 | $-18.15 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.5 | 43% | -7.8 bp | -6.9 | -8.7 | $-2.02 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.1 bp | -8.2 | -8.1 | $-7.33 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.5 | -8.1 | $-19.77 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.4 bp | -8.2 | -8.5 | $-6.31 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 55.3 | 42% | -8.7 bp | -8.1 | -9.6 | $-6.03 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.5 bp | -9.5 | -9.4 | $-2.10 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.4 bp | -14.1 | -10.7 | $-1.90 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, stop 2x hourly vol. Second half (unseen when choosing): **-15.1 bp per bet**, 2.0 bets/day, $-0.28/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 186 | 38% | -9.1 bp | -9.5 |
| ETH | 145 | 41% | -10.7 bp | -14.0 |
| SOL | 135 | 43% | -8.7 bp | -22.0 |
| XRP | 156 | 42% | -8.7 bp | -8.3 |
| DOGE | 144 | 39% | -24.9 bp | -28.3 |
| ADA | 132 | 47% | -3.8 bp | -8.1 |
| AVAX | 141 | 39% | -20.0 bp | -22.5 |
| LINK | 149 | 44% | -4.8 bp | -11.8 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
