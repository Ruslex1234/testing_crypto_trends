# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-10 to 2027-01-01, 138,136 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 111s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **-0.0029**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,580 | 49.6% | +0.3 bp |
| 0.099-0.212 | 34,548 | 49.6% | -0.1 bp |
| 0.212-0.295 | 11,516 | 49.2% | -0.5 bp |
| 0.295-0.380 | 5,758 | 49.2% | -0.3 bp |
| 0.380-0.566 | 4,606 | 49.3% | +0.8 bp |
| 0.566-1.332 | 1,152 | 46.6% | -3.9 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 2% | no stop | 3.8 | 46% | -3.0 bp | -5.6 | -0.6 | $-0.14 | $137 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.4 | 46% | -3.9 bp | -6.2 | -1.7 | $-0.46 | $299 |
| 0.04% (perp maker both sides) | all | no stop | 191.3 | 46% | -4.0 bp | -4.0 | -4.0 | $-9.51 | $5736 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.8 | 44% | -7.0 bp | -9.6 | -4.6 | $-0.33 | $200 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.4 | 43% | -7.9 bp | -10.2 | -5.7 | $-0.93 | $562 |
| 0.08% (maker in, taker out) | all | no stop | 191.3 | 43% | -8.0 bp | -8.0 | -8.0 | $-19.08 | $11492 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.8 | 42% | -11.0 bp | -13.6 | -8.6 | $-0.52 | $314 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.4 | 40% | -11.9 bp | -14.2 | -9.7 | $-1.40 | $842 |
| 0.12% (perp taker both sides) | all | no stop | 191.3 | 39% | -12.0 bp | -12.0 | -12.0 | $-28.65 | $17249 |
| 0.20% (taker + slippage) | 2% | no stop | 3.8 | 38% | -19.0 bp | -21.6 | -16.6 | $-0.90 | $543 |
| 0.20% (taker + slippage) | 5% | no stop | 9.4 | 36% | -19.9 bp | -22.2 | -17.7 | $-2.34 | $1409 |
| 0.20% (taker + slippage) | all | no stop | 191.3 | 33% | -20.0 bp | -20.0 | -20.0 | $-47.78 | $28762 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.9 | 49% | -0.6 bp | -1.9 | +4.3 | $-0.01 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.6 bp | +1.7 | -6.9 | $-0.40 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.4 bp | -3.6 | -10.0 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.1 | 43% | -7.3 bp | -7.1 | -7.4 | $-15.79 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.4 | -7.2 | $-5.50 |
| Momentum: follow last hour | stop 2x hourly vol | 189.7 | 41% | -7.6 bp | -7.2 | -7.9 | $-17.97 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.8 | 43% | -7.6 bp | -5.4 | -9.7 | $-1.98 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 57.2 | 43% | -8.3 bp | -7.3 | -9.6 | $-5.92 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.3 bp | -8.5 | -8.2 | $-7.49 |
| Reversal: fade last hour | no stop | 189.7 | 44% | -8.4 bp | -8.8 | -8.0 | $-19.91 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.1 | -8.9 | $-6.43 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.2 bp | -9.1 | -9.3 | $-2.04 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.8 bp | -15.2 | -10.5 | $-1.96 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top all of signals, no stop. Second half (unseen when choosing): **-8.0 bp per bet**, 191.3 bets/day, $-19.08/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 14395 | 38% | -8.0 bp | -7.9 |
| ETH | 14395 | 42% | -7.7 bp | -7.8 |
| SOL | 14395 | 43% | -8.2 bp | -8.3 |
| XRP | 14395 | 42% | -8.1 bp | -8.2 |
| DOGE | 14395 | 43% | -8.5 bp | -8.2 |
| ADA | 14395 | 44% | -7.3 bp | -7.6 |
| AVAX | 14395 | 44% | -7.9 bp | -7.1 |
| LINK | 14395 | 44% | -8.2 bp | -8.7 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
