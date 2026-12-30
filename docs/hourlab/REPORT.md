# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-07 to 2026-12-29, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 138s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0040**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.4% | -0.4 bp |
| 0.099-0.211 | 34,610 | 49.7% | +0.6 bp |
| 0.211-0.294 | 11,537 | 49.9% | +2.5 bp |
| 0.294-0.376 | 5,768 | 48.2% | +0.8 bp |
| 0.376-0.569 | 4,615 | 50.4% | -0.1 bp |
| 0.569-1.438 | 1,154 | 47.9% | -4.8 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 20% | no stop | 37.4 | 47% | -2.2 bp | -3.2 | -1.1 | $-1.01 | $823 |
| 0.04% (perp maker both sides) | 20% | stop 2x hourly vol | 37.4 | 47% | -2.2 bp | -2.6 | -1.9 | $-1.05 | $774 |
| 0.04% (perp maker both sides) | 20% | stop 3x hourly vol | 37.4 | 47% | -2.4 bp | -3.2 | -1.5 | $-1.10 | $849 |
| 0.08% (maker in, taker out) | 20% | no stop | 37.4 | 44% | -6.2 bp | -7.2 | -5.1 | $-2.88 | $1787 |
| 0.08% (maker in, taker out) | 20% | stop 2x hourly vol | 37.4 | 43% | -6.2 bp | -6.6 | -5.9 | $-2.92 | $1776 |
| 0.08% (maker in, taker out) | 20% | stop 3x hourly vol | 37.4 | 44% | -6.4 bp | -7.2 | -5.5 | $-2.97 | $1823 |
| 0.12% (perp taker both sides) | 20% | no stop | 37.4 | 41% | -10.2 bp | -11.2 | -9.1 | $-4.75 | $2863 |
| 0.12% (perp taker both sides) | 20% | stop 2x hourly vol | 37.4 | 41% | -10.2 bp | -10.6 | -9.9 | $-4.79 | $2882 |
| 0.12% (perp taker both sides) | 20% | stop 3x hourly vol | 37.4 | 41% | -10.4 bp | -11.2 | -9.5 | $-4.84 | $2916 |
| 0.20% (taker + slippage) | 20% | no stop | 37.4 | 35% | -18.2 bp | -19.2 | -17.1 | $-8.49 | $5112 |
| 0.20% (taker + slippage) | 20% | stop 2x hourly vol | 37.4 | 35% | -18.2 bp | -18.6 | -17.9 | $-8.53 | $5133 |
| 0.20% (taker + slippage) | 20% | stop 3x hourly vol | 37.4 | 35% | -18.4 bp | -19.2 | -17.5 | $-8.58 | $5166 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.6 bp | +1.6 | -6.6 | $-0.39 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.2 bp | -3.6 | -9.7 | $-0.72 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.3 | -7.2 | $-5.48 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.6 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.00 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.2 | -7.9 | $-17.98 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.9 | 43% | -7.7 bp | -5.6 | -9.6 | $-2.00 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.2 bp | -8.2 | -8.3 | $-7.43 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.8 | -8.0 | $-19.97 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.2 | -8.8 | $-6.43 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.6 | 42% | -8.6 bp | -7.9 | -9.8 | $-6.10 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.5 | -9.2 | $-2.07 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -15.3 | -10.8 | $-2.00 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 20% of signals, stop 2x hourly vol. Second half (unseen when choosing): **-5.9 bp per bet**, 37.4 bets/day, $-2.92/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 3028 | 39% | -7.1 bp | -6.5 |
| ETH | 2883 | 43% | -5.0 bp | -5.5 |
| SOL | 2686 | 44% | -7.1 bp | -6.4 |
| XRP | 2892 | 43% | -8.0 bp | -7.5 |
| DOGE | 2741 | 43% | -5.9 bp | -5.0 |
| ADA | 2725 | 45% | -5.2 bp | -5.0 |
| AVAX | 2768 | 45% | -5.6 bp | -4.2 |
| LINK | 2790 | 45% | -5.9 bp | -7.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
