# STUDY — ETH Tomorrow: Sharpest Price Call Wins $3

## What the judge brief says (read from the competition page + kit RULES.txt, 5 Dec 2026 ~23:30 WIB)

- Harness program/v1: the entry's program writes ONE text to `/output/entry.txt`.
  Gate: UTF-8, 1–600 characters, not only whitespace. Fail = never judged, no prize.
- Judge: z-ai/glm-5.3-flash on OpenRouter, pairwise, both orders, margin 1–5.
  Criteria, most important first:
  1. Clear call on where ETH trades tomorrow — price target/direction + thesis +
     invalidation as a concrete price/condition. No call = loses to any on-subject entry.
  2. Causal mechanism: flows, liquidity, catalysts, levels, positioning — not restating
     the call or vague market lore.
  3. One clear view argued at full strength — no hedging both ways, no stacked
     unrelated talking points.
  4. Invalidation precise and checkable.
  5. Tight — every sentence carries reasoning, no filler.
- Blind rounds (3; next cutoff 2026-12-06T00:19:25Z, final 16:40Z). 77 entries already in.
- Field scan (entry titles on the competition page): the crowd clusters on
  "bounce to $1,400" and "sweep to $1,200–$1,250", with a few "lower to $1,180".
  Direction alone cannot win — differentiation must come from mechanism specificity.

## Live ETH price check (browser.search, Finnhub/CoinGlass, 5 Dec 2026 ~16:25 UTC)

- ETH ≈ **$1,292.61** (Finnhub, Binance ETH/USDT, 16:25:38 UTC), −17.15% on the day.
- Dec 5 candle: open $1,414.4, high $1,429.4, low **$1,243.2**.
- Dec 4 candle: open $1,614.47, high $1,627.41, low $1,300, close **$1,414.43**.
- Peak-to-trough ≈ $1,627 → $1,243 (−23.6%) in ~36 hours; lowest since Jan 2023.
- Record **$3.76B** crypto positions liquidated on Dec 4; US spot ETH ETFs net
  −$155.3M on Dec 3; ETH −42.7% over 30 days.

## Candidates considered

1. **Generic bounce to $1,400 on "oversold + liquidation exhaustion"** — the modal
   field entry (dozens of near-identical titles). No mechanism edge; loses pairwise
   to any entry with a sharper causal chain. REJECTED.
2. **Sweep to $1,210–$1,250, then reclaim** — a two-step story that hedges the day's
   direction inside one call; weakens criterion 3 (single clear view). REJECTED.
3. **Continuation down to $1,180 on ETF outflows** — contrarian, but ETF flows are
   slow institutional flow, a weak next-day causal mechanism; several "lower"
   entries already exist. REJECTED.
4. **Chop/range $1,280–$1,360** — no clear view at all; fails criteria 1 and 3
   outright. REJECTED.
5. **CHOSEN — Reclaim $1,414 (the Dec 4 close, the exact level where the breakdown
   began).** Mechanism chain, each link verifiable: (a) the record $3.8B liquidation
   flushed forced sellers — they have already sold, so the marginal flow flips;
   (b) the $1,243 low was swept and held intraday; (c) a thin weekend book amplifies
   short-covering and dip-buying; (d) $1,414 is the magnet — Friday's close, reclaiming
   it unwinds the cascade. Single view (long), one mechanism, invalidation is a
   daily close below $1,243 (breaks sweep-and-hold, opens $1,180). Every sentence
   carries a checked number. This is the sharpest argument against the brief.

## Chosen entry text (≤600 chars, verified by the program at run time)

> ETH reclaims $1,414 tomorrow. The Dec 4–5 flush liquidated a record $3.8B, mostly
> longs, and drove ETH from $1,614 to $1,243 — the forced sellers have already sold,
> so the marginal flow flips to short-covering and dip-buying into a thin weekend
> book, where covering moves price fast. The $1,243 low was swept and held, and $1,414 is the Dec 4 close where the
> breakdown began: reclaiming it unwinds the cascade. Wrong on a daily close below
> $1,243, which breaks the sweep-and-hold and opens $1,180.
