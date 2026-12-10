# Hour Lab: betting for or against each coin over the next hour (auto-generated)

Data: binance, 2024-12-18 to 2026-12-09, 138,344 coin-hours across 8 coins. Walk forward, retrained weekly on past data only. Runtime 129s.

Prediction quality (information coefficient, correlation of prediction with the next hour): **+0.0029**. Anything under +0.02 is too weak to pay fees.

## Does a stronger signal mean a better bet? (gross, before fees)

| Signal strength bucket | Bets | Hit rate | Avg move captured |
|---|---|---|---|
| 0.000-0.099 | 57,684 | 49.3% | -0.3 bp |
| 0.099-0.211 | 34,610 | 49.7% | +0.9 bp |
| 0.211-0.294 | 11,537 | 49.9% | -0.3 bp |
| 0.294-0.375 | 5,768 | 48.8% | -1.5 bp |
| 0.375-0.562 | 4,615 | 49.9% | +0.8 bp |
| 0.562-1.263 | 1,154 | 49.5% | +2.1 bp |

1 bp = 0.01%. Round trip fees are 4 to 20 bp, so a bucket needs a gross edge above that.

## Best model settings at each fee level

| Fees | Take top | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 | Max DD $ |
|---|---|---|---|---|---|---|---|---|---|
| 0.04% (perp maker both sides) | 5% | stop 2x hourly vol | 9.6 | 46% | -3.1 bp | -2.2 | -3.9 | $-0.37 | $299 |
| 0.04% (perp maker both sides) | 5% | stop 3x hourly vol | 9.6 | 47% | -3.1 bp | -2.7 | -3.5 | $-0.38 | $303 |
| 0.04% (perp maker both sides) | 5% | no stop | 9.6 | 47% | -3.2 bp | -3.3 | -3.0 | $-0.38 | $316 |
| 0.08% (maker in, taker out) | 5% | stop 2x hourly vol | 9.6 | 43% | -7.1 bp | -6.2 | -7.9 | $-0.85 | $566 |
| 0.08% (maker in, taker out) | 5% | stop 3x hourly vol | 9.6 | 44% | -7.1 bp | -6.7 | -7.5 | $-0.86 | $566 |
| 0.08% (maker in, taker out) | 5% | no stop | 9.6 | 44% | -7.2 bp | -7.3 | -7.0 | $-0.86 | $573 |
| 0.12% (perp taker both sides) | 5% | stop 2x hourly vol | 9.6 | 41% | -11.1 bp | -10.2 | -11.9 | $-1.33 | $837 |
| 0.12% (perp taker both sides) | 5% | stop 3x hourly vol | 9.6 | 42% | -11.1 bp | -10.7 | -11.5 | $-1.34 | $838 |
| 0.12% (perp taker both sides) | 5% | no stop | 9.6 | 42% | -11.2 bp | -11.3 | -11.0 | $-1.34 | $843 |
| 0.20% (taker + slippage) | 5% | stop 2x hourly vol | 9.6 | 36% | -19.1 bp | -18.2 | -19.9 | $-2.29 | $1400 |
| 0.20% (taker + slippage) | 5% | stop 3x hourly vol | 9.6 | 37% | -19.1 bp | -18.7 | -19.5 | $-2.30 | $1399 |
| 0.20% (taker + slippage) | 5% | no stop | 9.6 | 37% | -19.2 bp | -19.3 | -19.0 | $-2.31 | $1406 |

## Simple rules (no machine learning), at 0.08% fees

| Rule | Stop | Bets/day | Win | Avg net | 1st half | 2nd half | $/day on $1,000 |
|---|---|---|---|---|---|---|---|
| Funding contrarian (|funding|>0.03%) | stop 3x hourly vol | 0.8 | 49% | +0.1 bp | -1.8 | +10.8 | $+0.00 |
| Follow strong last hour (|z|>2) | no stop | 12.3 | 44% | -2.4 bp | -1.1 | -3.7 | $-0.37 |
| OI up + price up: follow | stop 2x hourly vol | 9.4 | 43% | -6.1 bp | -4.3 | -8.3 | $-0.71 |
| Crowd contrarian (fade crowd long/short) | stop 2x hourly vol | 174.4 | 43% | -7.4 bp | -7.3 | -7.4 | $-16.09 |
| Taker flow: follow aggressive side | stop 2x hourly vol | 60.2 | 40% | -7.5 bp | -7.4 | -7.6 | $-5.65 |
| Momentum: follow last hour | stop 2x hourly vol | 190.2 | 41% | -7.7 bp | -7.5 | -7.9 | $-18.20 |
| BTC leads: alts follow BTC's last hour | stop 2x hourly vol | 19.8 | 43% | -7.8 bp | -7.4 | -8.1 | $-1.93 |
| CRT 1h sweep (trade the reclaim) | stop 2x hourly vol | 72.1 | 43% | -8.0 bp | -8.4 | -7.7 | $-7.23 |
| Taker flow: fade aggressive side | stop 2x hourly vol | 60.2 | 43% | -8.3 bp | -8.3 | -8.2 | $-6.22 |
| Reversal: fade last hour | no stop | 190.2 | 44% | -8.3 bp | -8.5 | -8.1 | $-19.75 |
| Hour of day seasonality (past only) | stop 3x hourly vol | 56.6 | 43% | -8.8 bp | -8.5 | -9.4 | $-6.25 |
| CRT 4h sweep (trade the reclaim) | no stop | 17.7 | 41% | -9.5 bp | -9.5 | -9.5 | $-2.10 |
| Fade strong last hour (|z|>2) | stop 2x hourly vol | 12.3 | 45% | -13.1 bp | -14.3 | -12.0 | $-2.02 |

## Honest pick

Chosen on the FIRST half only (fees 0.08%): take top 5% of signals, stop 2x hourly vol. Second half (unseen when choosing): **-7.9 bp per bet**, 9.6 bets/day, $-0.85/day on $1,000 over the whole period.

| Coin | Bets | Win | Avg net | 2nd half |
|---|---|---|---|---|
| BTC | 817 | 39% | -6.9 bp | -6.3 |
| ETH | 759 | 43% | -6.4 bp | -4.2 |
| SOL | 689 | 46% | -5.0 bp | -6.3 |
| XRP | 753 | 44% | -9.3 bp | -8.2 |
| DOGE | 666 | 44% | -6.5 bp | -8.8 |
| ADA | 672 | 45% | -5.8 bp | -5.8 |
| AVAX | 713 | 43% | -10.4 bp | -15.2 |
| LINK | 725 | 45% | -6.0 bp | -8.9 |

**Live decision:** NO TRADE: no setting kept a positive edge after 0.08% fees on data it was not tuned on.
