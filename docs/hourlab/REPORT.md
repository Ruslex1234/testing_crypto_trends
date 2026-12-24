# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-01 to 2026-12-23, 138,320 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 137s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0050**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.100 | 57,672 | 49.2% | -0.3 bp |
| 0.100-0.213 | 34,603 | 49.7% | +0.5 bp |
| 0.213-0.296 | 11,534 | 50.6% | +1.6 bp |
| 0.296-0.377 | 5,767 | 48.2% | -1.5 bp |
| 0.377-0.566 | 4,614 | 49.2% | +0.6 bp |
| 0.566-1.360 | 1,154 | 49.9% | +3.1 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 1.9 | 49% | -0.1 bp | +0.4 | -0.5 | $-0.00 | $73 |
| 0.04% (perp maker both sides) | 2% | no stop | 3.8 | 49% | -1.3 bp | -1.0 | -1.6 | $-0.06 | $155 |
| 0.04% (perp maker both sides) | 1% | stop 2x hourly vol | 1.9 | 48% | -2.0 bp | -3.3 | -0.8 | $-0.05 | $62 |
| 0.08% (maker in, taker out) | 1% | no stop | 1.9 | 48% | -4.1 bp | -3.6 | -4.5 | $-0.10 | $106 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.8 | 46% | -5.3 bp | -5.0 | -5.6 | $-0.25 | $223 |
| 0.08% (maker in, taker out) | 1% | stop 2x hourly vol | 1.9 | 46% | -6.0 bp | -7.3 | -4.8 | $-0.14 | $95 |
| 0.12% (perp taker both sides) | 1% | no stop | 1.9 | 44% | -8.1 bp | -7.6 | -8.5 | $-0.20 | $143 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.8 | 43% | -9.3 bp | -9.0 | -9.6 | $-0.45 | $295 |
| 0.12% (perp taker both sides) | 1% | stop 2x hourly vol | 1.9 | 43% | -10.0 bp | -11.3 | -8.8 | $-0.24 | $149 |
| 0.20% (taker + slippage) | 1% | no stop | 1.9 | 40% | -16.1 bp | -15.6 | -16.5 | $-0.39 | $236 |
| 0.20% (taker + slippage) | 2% | no stop | 3.8 | 39% | -17.3 bp | -17.0 | -17.6 | $-0.83 | $507 |
| 0.20% (taker + slippage) | 1% | stop 2x hourly vol | 1.9 | 39% | -18.0 bp | -19.3 | -16.8 | $-0.44 | $263 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.8 bp | +0.9 | -6.5 | $-0.43 |
| OI up + price up: follow | stop 2x hourly vol | 9.3 | 43% | -6.3 bp | -4.0 | -9.4 | $-0.74 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.3 | -7.3 | $-15.98 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.4 bp | -7.3 | -7.4 | $-5.55 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.4 | -7.9 | $-18.08 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.7 | 43% | -7.8 bp | -6.2 | -9.2 | $-2.01 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.2 bp | -8.3 | -8.1 | $-7.39 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.3 bp | -8.6 | -8.1 | $-19.83 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.4 bp | -8.2 | -8.6 | $-6.35 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.9 | 42% | -8.6 bp | -8.1 | -9.3 | $-6.11 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.3 bp | -9.4 | -9.1 | $-2.06 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.7 bp | -14.5 | -11.0 | $-1.96 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **-4.5 bp per bet**, 1.9 bets/day, $-0.10/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 193 | 45% | -2.4 bp | -4.6 |
| ETH | 147 | 50% | +9.3 bp | +12.7 |
| SOL | 137 | 50% | -7.8 bp | -3.7 |
| XRP | 141 | 45% | -8.7 bp | -20.4 |
| DOGE | 127 | 48% | -4.8 bp | -5.7 |
| ADA | 123 | 49% | -13.0 bp | -27.0 |
| AVAX | 148 | 47% | -2.7 bp | +11.9 |
| LINK | 150 | 48% | -4.9 bp | -2.4 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
