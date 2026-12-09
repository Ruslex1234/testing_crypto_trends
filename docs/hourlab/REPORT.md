# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-17 to 2026-12-08, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 137s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0082**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,684 | 49.3% | -0.0 bp |
| 0.097-0.208 | 34,610 | 49.9% | +1.1 bp |
| 0.208-0.290 | 11,537 | 50.0% | +0.2 bp |
| 0.290-0.371 | 5,768 | 49.8% | +0.9 bp |
| 0.371-0.561 | 4,615 | 51.2% | +3.3 bp |
| 0.561-1.112 | 1,154 | 45.5% | -5.7 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.7 | 48% | -2.2 bp | -3.7 | -0.7 | $-0.26 | $279 |
| 0.04% (perp maker both sides) | 10% | no stop | 19.2 | 47% | -2.5 bp | -3.7 | -1.4 | $-0.60 | $552 |
| 0.04% (perp maker both sides) | 10% | stop 3x hourly vol | 19.2 | 47% | -2.8 bp | -4.0 | -1.6 | $-0.66 | $588 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.7 | 45% | -6.2 bp | -7.7 | -4.7 | $-0.75 | $499 |
| 0.08% (maker in, taker out) | 10% | no stop | 19.2 | 44% | -6.5 bp | -7.7 | -5.4 | $-1.56 | $1040 |
| 0.08% (maker in, taker out) | 10% | stop 3x hourly vol | 19.2 | 44% | -6.8 bp | -8.0 | -5.6 | $-1.62 | $1064 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.7 | 42% | -10.2 bp | -11.7 | -8.7 | $-1.24 | $767 |
| 0.12% (perp taker both sides) | 10% | no stop | 19.2 | 41% | -10.5 bp | -11.7 | -9.4 | $-2.52 | $1573 |
| 0.12% (perp taker both sides) | 10% | stop 3x hourly vol | 19.2 | 41% | -10.8 bp | -12.0 | -9.6 | $-2.58 | $1597 |
| 0.20% (taker + slippage) | 5% | no stop | 9.7 | 37% | -18.2 bp | -19.7 | -16.7 | $-2.21 | $1337 |
| 0.20% (taker + slippage) | 10% | no stop | 19.2 | 36% | -18.5 bp | -19.7 | -17.4 | $-4.43 | $2694 |
| 0.20% (taker + slippage) | 10% | stop 3x hourly vol | 19.2 | 36% | -18.8 bp | -20.0 | -17.6 | $-4.49 | $2725 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.5 bp | -1.5 | -3.4 | $-0.38 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.2 bp | -4.6 | -8.2 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.4 | 43% | -7.4 bp | -7.3 | -7.4 | $-16.08 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.4 | -7.6 | $-5.65 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.8 | 43% | -7.6 bp | -7.8 | -7.5 | $-1.88 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.6 | -7.8 | $-18.21 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.0 bp | -8.4 | -7.7 | $-7.23 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.3 | -8.3 | $-6.22 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.4 | -8.2 | $-19.72 |
| Hour of day seasonality (past only) | stop 2x hourly vol | 55.8 | 42% | -8.8 bp | -8.5 | -9.2 | $-6.11 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.7 | -9.2 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -13.8 | -12.4 | $-2.01 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 5% of signals, no stop. Second half (unseen when choosing): **-4.7 bp per bet**, 9.7 bets/day, $-0.75/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 800 | 42% | -5.2 bp | -3.8 |
| ETH | 752 | 47% | -1.1 bp | -0.9 |
| SOL | 675 | 45% | -7.8 bp | -6.3 |
| XRP | 770 | 43% | -8.6 bp | -3.6 |
| DOGE | 706 | 47% | -2.9 bp | -0.7 |
| ADA | 683 | 44% | -9.1 bp | -12.4 |
| AVAX | 737 | 45% | -8.0 bp | -3.9 |
| LINK | 734 | 45% | -7.0 bp | -7.2 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
