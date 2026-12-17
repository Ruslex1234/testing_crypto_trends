# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-25 to 2026-12-16, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 118s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0012**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.3% | -0.3 bp |
| 0.099-0.212 | 34,610 | 49.5% | +0.3 bp |
| 0.212-0.296 | 11,537 | 50.1% | +0.4 bp |
| 0.296-0.378 | 5,768 | 48.3% | -2.4 bp |
| 0.378-0.562 | 4,615 | 50.6% | +0.9 bp |
| 0.562-1.175 | 1,154 | 48.4% | +1.2 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 49% | -0.8 bp | +0.0 | -1.6 | $-0.02 | $63 |
| 0.04% (perp maker both sides) | 2% | no stop | 4.0 | 48% | -2.0 bp | -1.9 | -2.2 | $-0.10 | $136 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.6 | 47% | -2.6 bp | -3.7 | -1.6 | $-0.32 | $297 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 47% | -4.8 bp | -4.0 | -5.6 | $-0.12 | $96 |
| 0.08% (maker in, taker out) | 2% | no stop | 4.0 | 46% | -6.0 bp | -5.9 | -6.2 | $-0.30 | $215 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.6 | 44% | -6.6 bp | -7.7 | -5.6 | $-0.80 | $542 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 44% | -8.8 bp | -8.0 | -9.6 | $-0.22 | $151 |
| 0.12% (perp taker both sides) | 2% | no stop | 4.0 | 43% | -10.0 bp | -9.9 | -10.2 | $-0.50 | $317 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.6 | 42% | -10.6 bp | -11.7 | -9.6 | $-1.28 | $809 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 40% | -16.8 bp | -16.0 | -17.6 | $-0.43 | $266 |
| 0.20% (taker + slippage) | 2% | no stop | 4.0 | 39% | -18.0 bp | -17.9 | -18.2 | $-0.90 | $553 |
| 0.20% (taker + slippage) | 5% | no stop | 9.6 | 37% | -18.6 bp | -19.7 | -17.6 | $-2.25 | $1365 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 43% | -2.9 bp | -1.5 | -4.3 | $-0.44 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.3 bp | -4.5 | -8.6 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.8 | 43% | -7.3 bp | -7.3 | -7.3 | $-15.89 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.4 bp | -7.4 | -7.5 | $-5.61 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.7 bp | -7.5 | -7.8 | $-18.20 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.3 | 43% | -7.8 bp | -7.4 | -8.2 | $-1.98 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.2 | -8.1 | $-7.35 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.5 | -8.1 | $-19.73 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.2 | -8.4 | $-6.26 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 53.6 | 42% | -9.0 bp | -8.6 | -9.6 | $-6.03 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.8 | 42% | -9.3 bp | -9.1 | -9.4 | $-2.06 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.6 bp | -13.8 | -11.5 | $-1.94 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-5.6 bp per bet**, 2.0 bets/day, $-0.12/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 201 | 43% | -3.6 bp | -4.6 |
| ETH | 156 | 53% | +5.0 bp | +13.3 |
| SOL | 145 | 51% | -3.0 bp | -6.6 |
| XRP | 144 | 43% | -13.4 bp | -22.2 |
| DOGE | 145 | 50% | -2.7 bp | -7.8 |
| ADA | 126 | 45% | -19.0 bp | -27.7 |
| AVAX | 155 | 49% | -0.2 bp | +11.0 |
| LINK | 154 | 45% | -4.9 bp | -4.3 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
