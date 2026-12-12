# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-20 to 2026-12-11, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 87s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0008**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.4% | -0.5 bp |
| 0.099-0.212 | 34,610 | 49.6% | -0.0 bp |
| 0.212-0.294 | 11,537 | 48.5% | -0.4 bp |
| 0.294-0.376 | 5,768 | 50.7% | +1.1 bp |
| 0.376-0.559 | 4,615 | 49.3% | +0.9 bp |
| 0.559-1.181 | 1,154 | 47.7% | -2.0 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 47% | +1.4 bp | +6.0 | -2.9 | $+0.04 | $90 |
| 0.04% (perp maker both sides) | 2% | no stop | 3.9 | 46% | -2.1 bp | +2.0 | -5.8 | $-0.10 | $153 |
| 0.04% (perp maker both sides) | 10% | no stop | 18.8 | 47% | -3.1 bp | -4.7 | -1.5 | $-0.72 | $512 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 44% | -2.6 bp | +2.0 | -6.9 | $-0.07 | $111 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.9 | 44% | -6.1 bp | -2.0 | -9.8 | $-0.29 | $192 |
| 0.08% (maker in, taker out) | 10% | no stop | 18.8 | 44% | -7.1 bp | -8.7 | -5.5 | $-1.66 | $1034 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 42% | -6.6 bp | -2.0 | -10.9 | $-0.17 | $132 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.9 | 41% | -10.1 bp | -6.0 | -13.8 | $-0.49 | $300 |
| 0.12% (perp taker both sides) | 10% | no stop | 18.8 | 41% | -11.1 bp | -12.7 | -9.5 | $-2.60 | $1570 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 38% | -14.6 bp | -10.0 | -18.9 | $-0.37 | $223 |
| 0.20% (taker + slippage) | 2% | no stop | 3.9 | 37% | -18.1 bp | -14.0 | -21.8 | $-0.87 | $530 |
| 0.20% (taker + slippage) | 10% | no stop | 18.8 | 36% | -19.1 bp | -20.7 | -17.5 | $-4.47 | $2699 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.6 bp | -0.8 | -4.3 | $-0.39 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.2 bp | -4.2 | -8.8 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.6 | 43% | -7.3 bp | -7.4 | -7.3 | $-16.03 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.3 | -7.6 | $-5.62 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.4 | -7.9 | $-18.23 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.0 | 43% | -7.8 bp | -6.6 | -8.8 | $-1.95 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.0 bp | -8.3 | -7.7 | $-7.21 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.6 | -8.0 | $-19.71 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.4 | -8.2 | $-6.25 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.8 | 42% | -8.9 bp | -8.6 | -9.2 | $-6.30 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.5 bp | -9.4 | -9.5 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -14.6 | -11.4 | $-2.00 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-6.9 bp per bet**, 2.0 bets/day, $-0.07/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 190 | 39% | -4.5 bp | -9.9 |
| ETH | 149 | 46% | -0.4 bp | -9.4 |
| SOL | 136 | 46% | -2.6 bp | -0.8 |
| XRP | 162 | 43% | -0.5 bp | -14.5 |
| DOGE | 138 | 44% | -7.6 bp | -9.0 |
| ADA | 147 | 44% | -1.3 bp | -9.7 |
| AVAX | 146 | 49% | +1.2 bp | +4.6 |
| LINK | 147 | 44% | -5.1 bp | -4.1 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
