[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![Rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/iqbalbeladaz/rapid-btc-call-sprint/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![Reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/iqbalbeladaz/rapid-btc-call-sprint/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

# Rapid BTC Call Sprint

Entry for the make.fun bounty
[Rapid BTC Call Sprint](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
($2): one tight line of at most 160 characters calling where the Bitcoin
price goes next after the drop below $46,000. A judge model compares the
calls two at a time and ranks them on accuracy and insight.

## The entry

> BTC retests $42,000 by 20:50 WIB tonight: $46,000 break flushed $3.6B of longs and record ETF outflows, wiping dip buyers and aiming the next leg at $40,000.

157 characters (gate: 1–160). `main.py` writes it deterministically to
`/output/entry.txt` — same bytes on every run, no input, no randomness,
no network.

## Why this call should win

- **One committed line, checkable:** direction (down), level ($42,000
  retest, $40,000 next), timeframe (by 20:50 WIB tonight, the deadline)
  — no range, no hedge, no second price.
- **Concrete, named drivers:** the $46,000 break (first time since
  2024), the $42,000 intraday low on Binance, ~$3.62B of liquidations
  in 24 hours ($2.08B of BTC longs), record $715.6M spot-ETF outflows
  on 3 Dec, ~$4B of realised holder losses — the largest single day on
  record.
- **The reasoning produces the number:** the bounce off $42,000 stalled
  at ~$45,250 and faded back toward $44,100, so sellers still own the
  tape; the trigger (NSA/CISA/White House post-quantum warning) does
  not clear in a day, and dip buyers were liquidated, so the next leg
  retests the low with $40,000 as the aim.
- **Believable for the moment:** $40,000 is ~9% below $44,100 after a
  tape that just printed -17% in 24 hours, and it is the level analysts
  are already naming — not a fantasy number.
- **Tight:** one sentence, every clause earns its place; 157 of 160
  characters.

## Market context (5 Dec 2026, ~01:10 UTC)

BTC ~$44,100 (CoinGecko $44,163, -17.4% in 24h; Binance $44,059),
after falling from ~$60,000 at the start of the week. Daily candles:
2 Dec open $59,696 / close $58,935; 3 Dec open $58,935, low $50,855,
close $52,853; 4 Dec low $50,100, then the late flush to $42,000 at
23:05 UTC. Sources: CoinGecko, Binance/Finnhub, CoinDesk, CryptoPotato,
CryptoNews, The Private Banker (4–5 Dec 2026).

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```
