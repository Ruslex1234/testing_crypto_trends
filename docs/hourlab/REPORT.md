# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2025-01-02 to 2026-12-24, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 111s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0015**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.098 | 57,684 | 49.7% | -0.0 bp |
| 0.098-0.213 | 34,610 | 49.4% | -0.3 bp |
| 0.213-0.296 | 11,537 | 49.8% | +0.6 bp |
| 0.296-0.380 | 5,768 | 48.9% | -0.7 bp |
| 0.380-0.562 | 4,615 | 47.6% | -1.1 bp |
| 0.562-1.336 | 1,154 | 52.7% | +4.5 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 2% | no stop | 3.8 | 48% | +1.4 bp | -0.1 | +2.9 | $+0.07 | $111 |
| 0.04% (perp maker both sides) | 1% | no stop | 2.0 | 50% | +0.8 bp | -2.9 | +4.3 | $+0.02 | $110 |
| 0.04% (perp maker both sides) | 2% | stop 3x hourly vol | 3.8 | 48% | -1.3 bp | -4.8 | +2.0 | $-0.06 | $153 |
| 0.08% (maker in, taker out) | 2% | no stop | 3.8 | 46% | -2.6 bp | -4.1 | -1.1 | $-0.12 | $161 |
| 0.08% (maker in, taker out) | 1% | no stop | 2.0 | 47% | -3.2 bp | -6.9 | +0.3 | $-0.08 | $121 |
| 0.08% (maker in, taker out) | 2% | stop 3x hourly vol | 3.8 | 46% | -5.3 bp | -8.8 | -2.0 | $-0.25 | $223 |
| 0.12% (perp taker both sides) | 2% | no stop | 3.8 | 43% | -6.6 bp | -8.1 | -5.1 | $-0.32 | $242 |
| 0.12% (perp taker both sides) | 1% | no stop | 2.0 | 44% | -7.2 bp | -10.9 | -3.7 | $-0.18 | $148 |
| 0.12% (perp taker both sides) | 2% | stop 3x hourly vol | 3.8 | 43% | -9.3 bp | -12.8 | -6.0 | $-0.45 | $315 |
| 0.20% (taker + slippage) | 2% | no stop | 3.8 | 38% | -14.6 bp | -16.1 | -13.1 | $-0.70 | $428 |
| 0.20% (taker + slippage) | 1% | no stop | 2.0 | 38% | -15.2 bp | -18.9 | -11.7 | $-0.37 | $237 |
| 0.20% (taker + slippage) | 2% | stop 3x hourly vol | 3.8 | 38% | -17.3 bp | -20.8 | -14.0 | $-0.83 | $507 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.9 | +15.0 | $+0.00 |
| Follow strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 43% | -2.5 bp | +1.2 | -6.2 | $-0.39 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.2 bp | -4.0 | -9.1 | $-0.73 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.3 | 40% | -7.3 bp | -7.3 | -7.3 | $-5.52 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.7 | 43% | -7.3 bp | -7.3 | -7.4 | $-16.01 |
| Momentum: follow last hour | stop 2x hourly vol | 190.1 | 41% | -7.6 bp | -7.3 | -7.9 | $-18.01 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 20.7 | 43% | -7.7 bp | -6.1 | -9.1 | $-2.00 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.0 | 43% | -8.2 bp | -8.3 | -8.2 | $-7.41 |
| Reversal: fade last hour | no stop | 190.1 | 44% | -8.4 bp | -8.7 | -8.1 | $-19.93 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.3 | 43% | -8.5 bp | -8.2 | -8.7 | $-6.38 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 57.4 | 43% | -8.5 bp | -7.9 | -9.4 | $-6.11 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.3 bp | -9.5 | -9.1 | $-2.05 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.0 bp | -14.8 | -11.3 | $-2.00 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 2% of signals, no stop. Second half (unseen when choosing): **-1.1 bp per bet**, 3.8 bets/day, $-0.12/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 350 | 40% | -6.3 bp | -3.5 |
| ETH | 304 | 50% | +3.2 bp | +6.6 |
| SOL | 278 | 46% | -6.9 bp | -5.0 |
| XRP | 282 | 50% | +3.3 bp | -1.5 |
| DOGE | 278 | 45% | -2.5 bp | -3.6 |
| ADA | 259 | 47% | -4.0 bp | -10.8 |
| AVAX | 271 | 46% | -2.7 bp | +7.3 |
| LINK | 295 | 45% | -4.3 bp | +0.3 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
