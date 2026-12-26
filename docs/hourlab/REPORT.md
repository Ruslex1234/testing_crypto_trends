# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-03 to 2026-12-25, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 132s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **-0.0006**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.7% | +0.1 bp |
| 0.098-0.212 | 34,610 | 50.0% | +1.0 bp |
| 0.212-0.296 | 11,537 | 49.0% | -0.4 bp |
| 0.296-0.377 | 5,768 | 48.2% | -0.4 bp |
| 0.377-0.563 | 4,615 | 48.7% | -0.5 bp |
| 0.563-1.269 | 1,154 | 49.7% | -1.0 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 47% | -2.0 bp | -1.8 | -2.1 | $-0.05 | $88 |
| 0.04% (perp maker both sides) | 2% | no stop | 3.7 | 46% | -2.4 bp | -0.7 | -3.9 | $-0.11 | $163 |
| 0.04% (perp maker both sides) | all | no stop | 191.7 | 46% | -3.8 bp | -3.8 | -3.7 | $-9.02 | $5438 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 44% | -6.0 bp | -5.8 | -6.1 | $-0.15 | $109 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.7 | 43% | -6.4 bp | -4.7 | -7.9 | $-0.30 | $222 |
| 0.08% (maker in, taker out) | all | no stop | 191.7 | 43% | -7.8 bp | -7.8 | -7.7 | $-18.61 | $11201 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 42% | -10.0 bp | -9.8 | -10.1 | $-0.25 | $152 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.7 | 41% | -10.4 bp | -8.7 | -11.9 | $-0.48 | $298 |
| 0.12% (perp taker both sides) | all | no stop | 191.7 | 39% | -11.8 bp | -11.8 | -11.7 | $-28.19 | $16969 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 38% | -18.0 bp | -17.8 | -18.1 | $-0.44 | $269 |
| 0.20% (taker + slippage) | 2% | no stop | 3.7 | 37% | -18.4 bp | -16.7 | -19.9 | $-0.86 | $521 |
| 0.20% (taker + slippage) | all | no stop | 191.7 | 33% | -19.8 bp | -19.8 | -19.7 | $-47.36 | $28505 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.5 bp | +1.5 | -6.3 | $-0.38 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.2 bp | -4.0 | -9.1 | $-0.72 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.2 | -7.4 | $-5.50 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.2 | -7.5 | $-16.04 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.5 bp | -7.2 | -7.9 | $-17.93 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.8 | 43% | -7.6 bp | -5.7 | -9.3 | $-1.98 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.3 | -8.1 | $-7.38 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.8 | -8.1 | $-20.00 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.3 | -8.7 | $-6.41 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 57.2 | 43% | -8.5 bp | -7.9 | -9.4 | $-6.10 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.3 bp | -9.5 | -9.0 | $-2.05 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -15.0 | -11.2 | $-2.01 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-7.9 bp per bet**, 3.7 bets/day, $-0.30/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 351 | 36% | -8.1 bp | -10.7 |
| ETH | 294 | 43% | -5.5 bp | -3.7 |
| SOL | 252 | 42% | -8.4 bp | -7.5 |
| XRP | 291 | 44% | -7.8 bp | -15.5 |
| DOGE | 263 | 44% | -9.1 bp | -8.5 |
| ADA | 261 | 48% | -4.5 bp | -10.8 |
| AVAX | 261 | 45% | -4.3 bp | -1.7 |
| LINK | 278 | 47% | -2.9 bp | -3.5 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
