# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-22 to 2026-12-13, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 115s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0011**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.3% | -0.5 bp |
| 0.098-0.212 | 34,610 | 49.4% | -0.2 bp |
| 0.212-0.294 | 11,537 | 48.6% | -0.6 bp |
| 0.294-0.378 | 5,768 | 50.0% | +0.2 bp |
| 0.378-0.559 | 4,615 | 49.8% | +3.0 bp |
| 0.559-1.173 | 1,154 | 48.4% | -3.3 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 10% | no stop | 18.8 | 47% | -2.3 bp | -3.5 | -1.3 | $-0.55 | $478 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.3 | 46% | -2.6 bp | -2.2 | -3.0 | $-0.31 | $282 |
| 0.04% (perp maker both sides) | 10% | stop 2x hourly vol | 18.8 | 46% | -3.1 bp | -4.3 | -1.9 | $-0.72 | $560 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.8 | 44% | -6.3 bp | -7.5 | -5.3 | $-1.49 | $1003 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.3 | 44% | -6.6 bp | -6.2 | -7.0 | $-0.77 | $532 |
| 0.08% (maker in, taker out) | 10% | stop 2x hourly vol | 18.8 | 43% | -7.1 bp | -8.3 | -5.9 | $-1.66 | $1092 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.8 | 41% | -10.3 bp | -11.5 | -9.3 | $-2.43 | $1540 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.3 | 41% | -10.6 bp | -10.2 | -11.0 | $-1.24 | $800 |
| 0.12% (perp taker both sides) | 10% | stop 2x hourly vol | 18.8 | 41% | -11.1 bp | -12.3 | -9.9 | $-2.60 | $1629 |
| 0.20% (taker + slippage) | 10% | no stop | 18.8 | 36% | -18.3 bp | -19.5 | -17.3 | $-4.31 | $2613 |
| 0.20% (taker + slippage) | 5% | no stop | 9.3 | 36% | -18.6 bp | -18.2 | -19.0 | $-2.17 | $1342 |
| 0.20% (taker + slippage) | 10% | stop 2x hourly vol | 18.8 | 35% | -19.1 bp | -20.3 | -17.9 | $-4.47 | $2703 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.6 bp | -0.7 | -4.4 | $-0.40 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.3 bp | -4.1 | -9.2 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.8 | 43% | -7.3 bp | -7.4 | -7.3 | $-16.04 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.2 | -7.7 | $-5.63 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.4 | -8.0 | $-18.28 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.1 | 43% | -7.9 bp | -6.6 | -9.0 | $-1.98 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.1 bp | -8.3 | -7.8 | $-7.26 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.6 | -8.0 | $-19.67 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.4 | -8.2 | $-6.24 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.4 | 42% | -8.9 bp | -8.5 | -9.5 | $-6.26 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.3 | -9.6 | $-2.08 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.9 bp | -14.6 | -11.3 | $-1.99 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-12.8 bp per bet**, 2.0 bets/day, $-0.21/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 187 | 42% | +0.2 bp | -4.4 |
| ETH | 151 | 47% | -0.1 bp | -9.9 |
| SOL | 127 | 43% | -16.3 bp | -15.0 |
| XRP | 151 | 40% | -7.1 bp | -15.2 |
| DOGE | 143 | 44% | -6.1 bp | -17.8 |
| ADA | 138 | 43% | -11.3 bp | -14.2 |
| AVAX | 144 | 46% | -17.6 bp | -14.0 |
| LINK | 147 | 41% | -14.9 bp | -14.2 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
