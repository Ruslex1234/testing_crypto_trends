# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-15 to 2026-12-06, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 123s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0020**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.7% | -0.2 bp |
| 0.098-0.210 | 34,610 | 48.9% | -0.9 bp |
| 0.210-0.291 | 11,537 | 48.8% | -0.5 bp |
| 0.291-0.375 | 5,768 | 50.7% | +1.5 bp |
| 0.375-0.555 | 4,615 | 50.8% | +3.7 bp |
| 0.555-1.194 | 1,154 | 49.0% | -1.0 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.3 | 47% | -0.8 bp | +1.0 | -2.5 | $-0.09 | $299 |
| 0.04% (perp maker both sides) | 10% | no stop | 18.9 | 47% | -1.4 bp | -1.8 | -0.9 | $-0.32 | $447 |
| 0.04% (perp maker both sides) | 10% | stop 2x hourly vol | 18.9 | 47% | -1.8 bp | -2.0 | -1.6 | $-0.43 | $438 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.3 | 44% | -4.8 bp | -3.0 | -6.5 | $-0.56 | $466 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.9 | 45% | -5.4 bp | -5.8 | -4.9 | $-1.26 | $880 |
| 0.08% (maker in, taker out) | 10% | stop 2x hourly vol | 18.9 | 44% | -5.8 bp | -6.0 | -5.6 | $-1.37 | $927 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.3 | 42% | -8.8 bp | -7.0 | -10.5 | $-1.03 | $698 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.9 | 42% | -9.4 bp | -9.8 | -8.9 | $-2.21 | $1431 |
| 0.12% (perp taker both sides) | 10% | stop 2x hourly vol | 18.9 | 41% | -9.8 bp | -10.0 | -9.6 | $-2.31 | $1481 |
| 0.20% (taker + slippage) | 5% | no stop | 9.3 | 37% | -16.8 bp | -15.0 | -18.5 | $-1.96 | $1248 |
| 0.20% (taker + slippage) | 10% | no stop | 18.9 | 36% | -17.4 bp | -17.8 | -16.9 | $-4.09 | $2540 |
| 0.20% (taker + slippage) | 10% | stop 2x hourly vol | 18.9 | 36% | -17.8 bp | -18.0 | -17.6 | $-4.20 | $2590 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -2.6 | +10.8 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.6 bp | -1.7 | -3.5 | $-0.40 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.3 bp | -4.9 | -8.1 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.4 | 43% | -7.4 bp | -7.3 | -7.4 | $-16.03 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.6 bp | -7.5 | -7.7 | $-5.69 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.7 | -7.7 | $-18.33 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.0 bp | -8.2 | -7.8 | $-7.21 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.6 | 43% | -8.0 bp | -8.0 | -8.0 | $-1.97 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.2 bp | -8.2 | -8.2 | $-6.18 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.2 bp | -8.3 | -8.2 | $-19.60 |
| Hour of day seasonality (past only) | stop 2x hourly vol | 57.9 | 42% | -8.6 bp | -8.1 | -9.5 | $-6.23 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.8 | -9.0 | $-2.08 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -13.6 | -12.3 | $-1.99 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 5% of signals, no stop. Second half (unseen when choosing): **-6.5 bp per bet**, 9.3 bets/day, $-0.56/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 814 | 39% | -7.9 bp | -8.1 |
| ETH | 686 | 47% | -1.0 bp | -3.7 |
| SOL | 653 | 45% | -4.5 bp | -5.5 |
| XRP | 741 | 44% | -5.6 bp | -8.1 |
| DOGE | 686 | 45% | -5.5 bp | -9.2 |
| ADA | 665 | 48% | -1.2 bp | -2.8 |
| AVAX | 671 | 43% | -8.0 bp | -6.8 |
| LINK | 707 | 46% | -4.0 bp | -7.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
