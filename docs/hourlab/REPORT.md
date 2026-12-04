# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-12 to 2026-12-02, 138,152 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 112s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0009**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.097 | 57,588 | 49.5% | -0.4 bp |
| 0.097-0.209 | 34,553 | 49.4% | -0.5 bp |
| 0.209-0.291 | 11,518 | 50.6% | +0.7 bp |
| 0.291-0.373 | 5,759 | 50.2% | -0.5 bp |
| 0.373-0.551 | 4,607 | 48.2% | -1.1 bp |
| 0.551-1.259 | 1,152 | 50.5% | +3.2 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 1% | no stop | 1.9 | 50% | +4.0 bp | +2.8 | +5.0 | $+0.10 | $68 |
| 0.04% (perp maker both sides) | 1% | stop 3x hourly vol | 1.9 | 49% | -0.1 bp | -4.6 | +3.9 | $-0.00 | $68 |
| 0.04% (perp maker both sides) | 2% | no stop | 3.8 | 47% | -0.2 bp | -1.5 | +0.8 | $-0.01 | $95 |
| 0.08% (maker in, taker out) | 1% | no stop | 1.9 | 47% | -0.0 bp | -1.2 | +1.0 | $-0.00 | $72 |
| 0.08% (maker in, taker out) | 1% | stop 3x hourly vol | 1.9 | 47% | -4.1 bp | -8.6 | -0.1 | $-0.10 | $83 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.8 | 45% | -4.2 bp | -5.5 | -3.2 | $-0.20 | $151 |
| 0.12% (perp taker both sides) | 1% | no stop | 1.9 | 44% | -4.0 bp | -5.2 | -3.0 | $-0.10 | $98 |
| 0.12% (perp taker both sides) | 1% | stop 3x hourly vol | 1.9 | 43% | -8.1 bp | -12.6 | -4.1 | $-0.20 | $128 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.8 | 42% | -8.2 bp | -9.5 | -7.2 | $-0.39 | $246 |
| 0.20% (taker + slippage) | 1% | no stop | 1.9 | 39% | -12.0 bp | -13.2 | -11.0 | $-0.29 | $178 |
| 0.20% (taker + slippage) | 1% | stop 3x hourly vol | 1.9 | 39% | -16.1 bp | -20.6 | -12.1 | $-0.39 | $237 |
| 0.20% (taker + slippage) | 2% | no stop | 3.8 | 37% | -16.2 bp | -17.5 | -15.2 | $-0.77 | $471 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 48% | -0.6 bp | -7.7 | +17.0 | $-0.01 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -3.0 bp | -0.8 | -5.2 | $-0.46 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.0 bp | -4.5 | -7.9 | $-0.71 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.3 | 43% | -7.5 bp | -7.3 | -7.6 | $-16.29 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.7 bp | -7.4 | -7.9 | $-5.80 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.5 | -8.0 | $-18.42 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -7.9 bp | -8.5 | -7.4 | $-7.16 |
| Taker flow: fade aggressive side | stop 3x hourly vol | 60.3 | 44% | -8.1 bp | -8.1 | -8.0 | $-6.09 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.2 bp | -8.4 | -8.0 | $-19.46 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 57.9 | 43% | -8.3 bp | -8.1 | -8.8 | $-6.04 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.1 | 43% | -8.8 bp | -8.6 | -9.0 | $-2.10 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.0 bp | -9.8 | -8.1 | $-1.99 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -12.6 bp | -14.5 | -10.8 | $-1.94 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 1% of signals, no stop. Second half (unseen when choosing): **+1.0 bp per bet**, 1.9 bets/day, $-0.00/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 187 | 42% | -4.3 bp | -3.4 |
| ETH | 148 | 51% | +1.7 bp | +4.8 |
| SOL | 137 | 51% | +1.0 bp | +9.8 |
| XRP | 139 | 47% | -4.6 bp | -5.8 |
| DOGE | 143 | 48% | -0.6 bp | -2.2 |
| ADA | 122 | 50% | +2.9 bp | -2.3 |
| AVAX | 138 | 43% | -1.8 bp | +3.5 |
| LINK | 141 | 50% | +7.2 bp | +5.4 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
