# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-27 to 2026-12-18, 138,320 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 90s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0080**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,672 | 49.6% | -0.1 bp |
| 0.098-0.211 | 34,603 | 49.9% | +0.9 bp |
| 0.211-0.294 | 11,534 | 49.2% | +0.2 bp |
| 0.294-0.376 | 5,767 | 49.9% | +2.1 bp |
| 0.376-0.559 | 4,614 | 49.0% | +0.0 bp |
| 0.559-1.291 | 1,154 | 51.9% | +5.3 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 50% | +2.2 bp | +6.2 | -1.5 | $+0.05 | $82 |
| 0.04% (perp maker both sides) | 1% | stop 3x hourly vol | 2.0 | 49% | -1.0 bp | +0.3 | -2.2 | $-0.03 | $87 |
| 0.04% (perp maker both sides) | 1% | stop 2x hourly vol | 2.0 | 48% | -1.1 bp | +2.3 | -4.2 | $-0.03 | $95 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 47% | -1.8 bp | +2.2 | -5.5 | $-0.05 | $102 |
| 0.08% (maker in, taker out) | 1% | stop 3x hourly vol | 2.0 | 46% | -5.0 bp | -3.7 | -6.2 | $-0.13 | $117 |
| 0.08% (maker in, taker out) | 1% | stop 2x hourly vol | 2.0 | 45% | -5.1 bp | -1.7 | -8.2 | $-0.13 | $116 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 45% | -5.8 bp | -1.8 | -9.5 | $-0.15 | $130 |
| 0.12% (perp taker both sides) | 1% | stop 3x hourly vol | 2.0 | 44% | -9.0 bp | -7.7 | -10.2 | $-0.23 | $167 |
| 0.12% (perp taker both sides) | 1% | stop 2x hourly vol | 2.0 | 43% | -9.1 bp | -5.7 | -12.2 | $-0.23 | $166 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 40% | -13.8 bp | -9.8 | -17.5 | $-0.35 | $225 |
| 0.20% (taker + slippage) | 1% | stop 3x hourly vol | 2.0 | 40% | -17.0 bp | -15.7 | -18.2 | $-0.43 | $268 |
| 0.20% (taker + slippage) | 1% | stop 2x hourly vol | 2.0 | 39% | -17.1 bp | -13.7 | -20.2 | $-0.43 | $267 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -3.0 bp | -0.2 | -5.7 | $-0.46 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.2 bp | -4.2 | -8.9 | $-0.73 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.3 | -7.3 | $-15.97 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.4 bp | -7.4 | -7.4 | $-5.59 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.5 | -7.8 | $-18.08 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.4 | 43% | -7.7 bp | -7.3 | -8.0 | $-1.96 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.1 bp | -8.2 | -8.0 | $-7.31 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.3 bp | -8.1 | -8.5 | $-6.28 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.5 | -8.2 | $-19.84 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 55.9 | 43% | -8.6 bp | -8.1 | -9.3 | $-5.98 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.4 bp | -9.4 | -9.5 | $-2.09 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.5 bp | -13.6 | -11.3 | $-1.92 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-5.5 bp per bet**, 2.0 bets/day, $-0.05/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 187 | 40% | -7.0 bp | -11.3 |
| ETH | 154 | 48% | +3.0 bp | -6.1 |
| SOL | 141 | 52% | +1.2 bp | -4.4 |
| XRP | 159 | 45% | -3.9 bp | -17.3 |
| DOGE | 138 | 48% | -7.6 bp | -8.5 |
| ADA | 140 | 46% | -6.6 bp | -8.7 |
| AVAX | 137 | 51% | +3.4 bp | +15.6 |
| LINK | 149 | 47% | +4.3 bp | +1.4 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
