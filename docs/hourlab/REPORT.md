# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-16 to 2026-12-07, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 139s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0085**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.7% | +0.0 bp |
| 0.098-0.210 | 34,610 | 49.6% | +0.3 bp |
| 0.210-0.291 | 11,537 | 50.3% | +1.1 bp |
| 0.291-0.373 | 5,768 | 49.7% | +1.3 bp |
| 0.373-0.555 | 4,615 | 51.0% | +3.3 bp |
| 0.555-1.159 | 1,154 | 45.4% | -6.4 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | no stop | 9.5 | 47% | -2.1 bp | -3.4 | -0.9 | $-0.25 | $258 |
| 0.04% (perp maker both sides) | 10% | no stop | 18.9 | 47% | -2.3 bp | -3.5 | -1.2 | $-0.54 | $461 |
| 0.04% (perp maker both sides) | 20% | no stop | 37.5 | 47% | -2.3 bp | -4.3 | -0.4 | $-1.08 | $980 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.5 | 44% | -6.1 bp | -7.4 | -4.9 | $-0.73 | $513 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.9 | 44% | -6.3 bp | -7.5 | -5.2 | $-1.49 | $981 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.5 | 44% | -6.3 bp | -8.3 | -4.4 | $-2.95 | $1915 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.5 | 41% | -10.1 bp | -11.4 | -8.9 | $-1.20 | $788 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.9 | 41% | -10.3 bp | -11.5 | -9.2 | $-2.43 | $1541 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.5 | 41% | -10.3 bp | -12.3 | -8.4 | $-4.83 | $3009 |
| 0.20% (taker + slippage) | 5% | no stop | 9.5 | 37% | -18.1 bp | -19.4 | -16.9 | $-2.16 | $1353 |
| 0.20% (taker + slippage) | 10% | no stop | 18.9 | 36% | -18.3 bp | -19.5 | -17.2 | $-4.32 | $2667 |
| 0.20% (taker + slippage) | 20% | no stop | 37.5 | 35% | -18.3 bp | -20.3 | -16.4 | $-8.58 | $5237 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -2.6 | +10.8 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.5 bp | -1.5 | -3.6 | $-0.39 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.2 bp | -4.6 | -8.1 | $-0.72 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.4 | 43% | -7.4 bp | -7.3 | -7.4 | $-16.03 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.4 | -7.7 | $-5.68 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.7 | 43% | -7.6 bp | -7.4 | -7.9 | $-1.88 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.5 | -7.8 | $-18.27 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.0 bp | -8.4 | -7.7 | $-7.23 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.2 bp | -8.3 | -8.2 | $-6.19 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.4 | -8.1 | $-19.67 |
| Hour of day seasonality (past only) | stop 2x hourly vol | 56.4 | 42% | -8.8 bp | -8.5 | -9.3 | $-6.19 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.8 | -9.1 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -13.9 | -12.2 | $-2.00 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-9.1 bp per bet**, 3.8 bets/day, $-0.35/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 336 | 38% | -5.3 bp | -5.8 |
| ETH | 281 | 43% | -7.6 bp | -6.8 |
| SOL | 290 | 45% | -6.5 bp | -7.0 |
| XRP | 289 | 42% | -6.9 bp | -10.4 |
| DOGE | 270 | 44% | -7.9 bp | -12.3 |
| ADA | 260 | 48% | -2.6 bp | -3.2 |
| AVAX | 273 | 42% | -12.6 bp | -15.8 |
| LINK | 303 | 43% | -8.4 bp | -11.8 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
