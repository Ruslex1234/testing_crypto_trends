# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-13 to 2026-12-04, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 125s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0059**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,684 | 49.5% | -0.1 bp |
| 0.097-0.208 | 34,610 | 49.9% | +1.0 bp |
| 0.208-0.292 | 11,537 | 50.0% | +1.0 bp |
| 0.292-0.374 | 5,768 | 50.2% | +1.3 bp |
| 0.374-0.554 | 4,615 | 48.7% | -0.7 bp |
| 0.554-1.185 | 1,154 | 49.0% | +3.4 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 1.9 | 48% | +2.3 bp | +1.7 | +2.8 | $+0.06 | $75 |
| 0.04% (perp maker both sides) | 1% | stop 2x hourly vol | 1.9 | 46% | -0.1 bp | -0.1 | -0.2 | $-0.00 | $85 |
| 0.04% (perp maker both sides) | 1% | stop 3x hourly vol | 1.9 | 47% | -0.4 bp | -2.5 | +1.5 | $-0.01 | $82 |
| 0.08% (maker in, taker out) | 1% | no stop | 1.9 | 46% | -1.7 bp | -2.3 | -1.2 | $-0.04 | $94 |
| 0.08% (maker in, taker out) | 1% | stop 2x hourly vol | 1.9 | 44% | -4.1 bp | -4.1 | -4.2 | $-0.10 | $103 |
| 0.08% (maker in, taker out) | 1% | stop 3x hourly vol | 1.9 | 45% | -4.4 bp | -6.5 | -2.5 | $-0.10 | $100 |
| 0.12% (perp taker both sides) | 1% | no stop | 1.9 | 44% | -5.7 bp | -6.3 | -5.2 | $-0.14 | $112 |
| 0.12% (perp taker both sides) | 1% | stop 2x hourly vol | 1.9 | 42% | -8.1 bp | -8.1 | -8.2 | $-0.20 | $128 |
| 0.12% (perp taker both sides) | 1% | stop 3x hourly vol | 1.9 | 43% | -8.4 bp | -10.5 | -6.5 | $-0.20 | $131 |
| 0.20% (taker + slippage) | 1% | no stop | 1.9 | 40% | -13.7 bp | -14.3 | -13.2 | $-0.33 | $207 |
| 0.20% (taker + slippage) | 1% | stop 2x hourly vol | 1.9 | 39% | -16.1 bp | -16.1 | -16.2 | $-0.39 | $242 |
| 0.20% (taker + slippage) | 1% | stop 3x hourly vol | 1.9 | 39% | -16.4 bp | -18.5 | -14.5 | $-0.39 | $245 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -1.4 | +2.7 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.3 bp | -1.3 | -3.3 | $-0.36 |
| OI up + price up: follow | stop 2x hourly vol | 9.5 | 43% | -5.8 bp | -4.7 | -7.3 | $-0.69 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.3 | 43% | -7.3 bp | -7.3 | -7.3 | $-15.98 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.5 bp | -7.4 | -7.6 | $-5.68 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.5 | -7.8 | $-18.19 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.4 | 43% | -7.7 bp | -7.8 | -7.5 | $-1.85 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -7.9 bp | -8.3 | -7.5 | $-7.13 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.3 bp | -8.1 | -8.3 | $-6.22 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.4 | -8.2 | $-19.72 |
| Hour of day seasonality (past only) | stop 2x hourly vol | 57.6 | 43% | -8.4 bp | -7.9 | -9.1 | $-6.02 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.1 bp | -9.8 | -8.4 | $-2.01 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.2 bp | -14.0 | -12.5 | $-2.04 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-1.2 bp per bet**, 1.9 bets/day, $-0.04/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 167 | 40% | -3.4 bp | -3.7 |
| ETH | 148 | 49% | +4.5 bp | +4.6 |
| SOL | 145 | 48% | +7.2 bp | +14.1 |
| XRP | 150 | 44% | -3.8 bp | -8.8 |
| DOGE | 142 | 46% | -5.6 bp | -7.7 |
| ADA | 126 | 45% | -9.3 bp | -14.7 |
| AVAX | 142 | 47% | -3.9 bp | +6.6 |
| LINK | 140 | 46% | -0.3 bp | -0.2 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
