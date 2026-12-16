# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-24 to 2026-12-15, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 135s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0024**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.6% | +0.1 bp |
| 0.098-0.211 | 34,610 | 49.6% | +0.5 bp |
| 0.211-0.293 | 11,537 | 49.5% | +0.7 bp |
| 0.293-0.375 | 5,768 | 48.2% | +0.1 bp |
| 0.375-0.561 | 4,615 | 51.9% | +1.5 bp |
| 0.561-1.264 | 1,154 | 48.0% | -5.3 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 20% | no stop | 37.7 | 47% | -2.7 bp | -5.0 | -0.6 | $-1.30 | $1036 |
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.7 | 47% | -2.8 bp | -4.3 | -1.4 | $-1.33 | $1016 |
| 0.04% (perp maker both sides) | 20% | stop 3x hourly vol | 37.7 | 47% | -2.9 bp | -4.9 | -1.0 | $-1.39 | $1083 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.7 | 44% | -6.7 bp | -9.0 | -4.6 | $-3.18 | $2028 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.7 | 43% | -6.8 bp | -8.3 | -5.4 | $-3.22 | $2041 |
| 0.08% (maker in, taker out) | 20% | stop 3x hourly vol | 37.7 | 44% | -6.9 bp | -8.9 | -5.0 | $-3.28 | $2081 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.7 | 41% | -10.7 bp | -13.0 | -8.6 | $-5.07 | $3108 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.7 | 40% | -10.8 bp | -12.3 | -9.4 | $-5.10 | $3132 |
| 0.12% (perp taker both sides) | 20% | stop 3x hourly vol | 37.7 | 41% | -10.9 bp | -12.9 | -9.0 | $-5.16 | $3157 |
| 0.20% (taker + slippage) | 20% | no stop | 37.7 | 35% | -18.7 bp | -21.0 | -16.6 | $-8.85 | $5345 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.7 | 35% | -18.8 bp | -20.3 | -17.4 | $-8.88 | $5366 |
| 0.20% (taker + slippage) | 20% | stop 3x hourly vol | 37.7 | 35% | -18.9 bp | -20.9 | -17.0 | $-8.94 | $5401 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -2.9 bp | -1.6 | -4.2 | $-0.45 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.4 bp | -4.5 | -8.9 | $-0.75 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.8 | 43% | -7.3 bp | -7.3 | -7.2 | $-15.93 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.5 | -7.5 | $-5.64 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.7 bp | -7.6 | -7.8 | $-18.27 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.2 | 43% | -8.0 bp | -7.3 | -8.5 | $-2.01 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.3 | -8.1 | $-7.37 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.1 | -8.4 | $-6.22 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.4 | -8.2 | $-19.67 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 55.4 | 42% | -8.9 bp | -8.5 | -9.6 | $-6.20 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 42% | -9.3 bp | -9.0 | -9.6 | $-2.06 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.5 bp | -13.6 | -11.5 | $-1.92 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top all of signals, stop 2x hourly vol. Second half (unseen when choosing): **-7.5 bp per bet**, 191.7 bets/day, $-18.64/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 14421 | 38% | -7.5 bp | -6.9 |
| ETH | 14421 | 41% | -7.8 bp | -7.4 |
| SOL | 14421 | 43% | -8.1 bp | -7.1 |
| XRP | 14421 | 43% | -7.6 bp | -7.7 |
| DOGE | 14421 | 43% | -8.1 bp | -8.2 |
| ADA | 14421 | 44% | -7.3 bp | -7.2 |
| AVAX | 14421 | 44% | -7.8 bp | -7.1 |
| LINK | 14421 | 43% | -8.1 bp | -8.0 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
