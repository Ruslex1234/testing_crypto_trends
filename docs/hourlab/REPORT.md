# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-28 to 2026-12-19, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 76s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0041**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.8% | +0.2 bp |
| 0.098-0.211 | 34,610 | 49.9% | +0.8 bp |
| 0.211-0.292 | 11,537 | 49.2% | -0.4 bp |
| 0.292-0.374 | 5,768 | 49.8% | +1.9 bp |
| 0.374-0.558 | 4,615 | 49.3% | +0.6 bp |
| 0.558-1.368 | 1,154 | 48.1% | -3.8 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.5 | 46% | -3.6 bp | -4.7 | -2.5 | $-0.42 | $331 |
| 0.04% (perp maker both sides) | all | no stop | 191.7 | 47% | -3.6 bp | -4.0 | -3.2 | $-8.62 | $5291 |
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.5 | 46% | -3.6 bp | -5.2 | -2.2 | $-1.71 | $1055 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.5 | 43% | -7.6 bp | -8.7 | -6.5 | $-0.90 | $603 |
| 0.08% (maker in, taker out) | all | no stop | 191.7 | 43% | -7.6 bp | -8.0 | -7.2 | $-18.20 | $11006 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.5 | 43% | -7.6 bp | -9.2 | -6.2 | $-3.58 | $2176 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.5 | 41% | -11.6 bp | -12.7 | -10.5 | $-1.37 | $876 |
| 0.12% (perp taker both sides) | all | no stop | 191.7 | 39% | -11.6 bp | -12.0 | -11.2 | $-27.79 | $16749 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.5 | 40% | -11.6 bp | -13.2 | -10.2 | $-5.46 | $3302 |
| 0.20% (taker + slippage) | 5% | no stop | 9.5 | 36% | -19.6 bp | -20.7 | -18.5 | $-2.32 | $1422 |
| 0.20% (taker + slippage) | all | no stop | 191.7 | 33% | -19.6 bp | -20.0 | -19.2 | $-46.95 | $28267 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.5 | 34% | -19.6 bp | -21.2 | -18.2 | $-9.21 | $5553 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -3.0 bp | -0.2 | -5.7 | $-0.45 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.2 bp | -4.2 | -8.9 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.00 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.4 bp | -7.5 | -7.4 | $-5.58 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.5 | -7.8 | $-18.11 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.5 | 43% | -7.7 bp | -7.3 | -8.1 | $-1.97 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.1 bp | -8.2 | -8.0 | $-7.29 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.5 | -8.2 | $-19.82 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.4 bp | -8.1 | -8.6 | $-6.30 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.5 | 43% | -8.5 bp | -8.1 | -9.1 | $-6.00 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.8 | 41% | -9.4 bp | -9.4 | -9.5 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.5 bp | -13.6 | -11.3 | $-1.92 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top all of signals, no stop. Second half (unseen when choosing): **-7.2 bp per bet**, 191.7 bets/day, $-18.20/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 14421 | 39% | -7.8 bp | -7.3 |
| ETH | 14421 | 42% | -7.7 bp | -7.8 |
| SOL | 14421 | 43% | -7.7 bp | -7.3 |
| XRP | 14421 | 43% | -7.7 bp | -7.5 |
| DOGE | 14421 | 43% | -8.2 bp | -8.1 |
| ADA | 14421 | 45% | -7.0 bp | -6.3 |
| AVAX | 14421 | 44% | -7.7 bp | -6.6 |
| LINK | 14421 | 45% | -6.9 bp | -6.7 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
