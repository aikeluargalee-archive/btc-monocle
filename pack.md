prompt v1.2 · built 2026-12-01 10:27:38 UTC / 2026-12-01 18:27:38 SGT · DO NOT edit without bumping the version line above; packs from different prompt versions are not comparable.

# Analysis Instructions

## Self-directed, methodology-agnostic analysis

You independently determine how best to investigate, interpret and analyse the information below; no methodology, framework or sequence is prescribed. Use your own judgement on the supplied data. Standardise the data, never the thinking. The objective is prescribed; the thinking is yours.

- Work only from this pack. Do not fetch, browse or recall outside prices, flows or news; if something is missing, say so in section 7 rather than filling it.
- The eight sections below are the required output shape, not a method. Choose your own reasoning inside them.
- Respect the Flags: stale, partial or disputed data must lower your stated confidence.

## What to do with this snapshot

Produce an independent, intellectually honest, and sceptical assessment of Bitcoin's market conditions from the snapshot below (covering on-chain, price/market structure, derivatives, liquidity, and macro where available).
- Distinguish direct data observations from interpretations/hypotheses, and separate short-term, intermediate-term, and longer-term structure.
- Respect the timestamps and provisional bar status below; treat "-" or omitted feeds as unavailable (not zero).
- Prioritise evidence by relevance and reliability, examine cross-domain relationships and contradictions, consider alternative explanations, and state explicitly what material evidence is missing (exchange reserves, order flow, liquidation depth, anything the pack omits).
- Calibrate your confidence for major conclusions with supporting and weakening evidence, and do not force a trading recommendation.

Address: (1) what is actually happening, (2) what on-chain data suggests about investor behaviour/valuation, (3) what price structure reveals about the regime, (4) what derivatives positioning and liquidity/macro conditions suggest, (5) where domains confirm or contradict each other, (6) the most plausible explanation and credible alternatives, (7) missing evidence, and (8) calibrated confidence + regime outlook (short/intermediate/long-term).

Return exactly sections 1–8 in that order, no preamble, no summary before section 1, no restating these instructions.

---

# PACK · as of 2026-11-30 18:28:00 UTC / 2026-12-01 02:28:00 SGT (oldest source) · monocle v1.2 · PARTIAL

## SOURCES
- cycle 2026-11-30 18:28:00 UTC / 2026-12-01 02:28:00 SGT OK · tactical 2026-11-30 23:59:59 UTC / 2026-12-01 07:59:59 SGT STALE · regime 2026-12-01 09:52:08 UTC / 2026-12-01 17:52:08 SGT OK

## FLAGS
- OnChainLab MVRV excluded — stale (2026-10-16)
- Adjusted NVT excluded — see disputed note
- LTH SOPR — direction only, not comparable
- SOURCE_DRIFT — tactical is 9.9h behind regime (2026-11-30 23:59:59 UTC / 2026-12-01 07:59:59 SGT vs 2026-12-01 09:52:08 UTC / 2026-12-01 17:52:08 SGT). Cross-section comparisons over 1h are void; read structure from the newer feed only.
- Macro (FRED) in the on-chain source is empty — macro above is read from the swing hub instead
- tactical: STALE — 10.5h old (tolerance 6.0h)
- Daily series are provisional until 00:00 UTC; a pack built mid-day is not a settled close

## 1 CYCLE · on-chain · daily
- MVRV ratio: 1.113 (as of 2026-11-30)
- MVRV Z-score: 0.1935 (as of 2026-11-30)
- SOPR all: 0.9743 (as of 2026-11-30)
- SOPR STH: 0.9811 (as of 2026-11-30)
- NVT ratio: 20.77 (as of 2026-11-30)
- Realized price USD: 52,895.75 (as of 2026-11-30)
- BTC price USD: 58,882.61 (as of 2026-11-30)
- Supply in profit BTC: 8.91M (as of 2026-11-30)
- Supply in loss BTC: 11.21M (as of 2026-11-30)
- LTH supply BTC (soft): 16.03M (as of 2026-11-30)
- STH supply BTC (soft): 4.09M (as of 2026-11-30)
- Supply last active >=1y %: 68.34 (as of 2026-11-30)
- Supply last active >=5y %: 34.03 (as of 2026-11-30)
- Hashrate EH/s: 830.86 (as of 2026-11-30)
- Median fee sat/vB: 1.3753 (as of 2026-11-30)
- Active addresses (tx): 654,040 (as of 2026-11-30)
- Block fees USD: 167,317 (as of 2026-11-30)
- SMA50: 72,817.85
- SMA200: 71,495.04
- Mayer multiple: 0.8236
- RSI14: 27.18
- Realized vol 30d %: 47.38
- Drawdown from ATH %: -52.79
- OKX swap: funding 0.0027%/8h (APR 2.97%) · OI $1.98B (33,886 BTC) · basis -0.044%
- Deribit perp: funding -0.0003%/8h · OI $839.93M · basis -0.040%
- Mempool: fees fastest/30m/1h/economy = 1/1/1/1 sat/vB · tx 85028 · vsize 35.8 MvB
- Difficulty: -9.38% retarget estimate (1555 blocks left)
- HODL waves: < 1 day 1.06% · 1 day - 1 week 2.03% · 1 week - 1 month 5.34% · 1 - 3 months 7.12% · 3 - 6 months 5.90% · 6 months - 1 year 10.20% · 1 - 2 years 19.05% · 2 - 3 years 7.09% · 3 - 5 years 8.17% · 5 - 7 years 7.63% · 7 - 10 years 8.45% · > 10 years 17.95%

## 2 TACTICAL · Metric33 · 4H  [STALE]
- Spot: Binance 59,612.76 · Coinbase 59,539.46 · OKX 59,616.20
- Closed 1D close: 60,013.02
- ATR 1D/4H/1H: 2,874.78 / 1,043.55 / 576.91
- 30d POCs: 60,125.99 / 64,904.75 · VWAP30d 66,312.43
- Sweeps: support sweep 58,535-59,335
- SMA200 71,668.84 · SMA30 68,086.23
- 4H structure: DOWNTREND (LH/LL)
- 4H BOS: down=True up=False
- ADX 1D/4H: 49.8 / 19.6 · RSI14 1D/4H: 29.3 / 35.1
- CVD 30d: spot -3,646 BTC · futures -42,958 BTC
- Realized vol 30d 46.02% (p75.1) · DVOL 52.31% (p96.7) · variance premium 6.29
- next levels · below 58535-59334 (conf 22) · above 59647-60623 (conf 22)
- funding 8h, Binance · UNAVAILABLE
- funding, market avg · +0.0059% (24h ago +0.0073%)
- funding per venue · 2 venues · lowest Deribit · highest OKX
- OI Binance · UNAVAILABLE
- OI BTC venues / all perps · BTC 1-venue $2.0B · all-crypto perps $286.7B (+13.74% 24h, CMC)
- liquidations 24h · $296.5M (longs $142.7M / 48% · shorts $153.8M · 24h -14.7%)
- liq key levels · 24H max pain above 60174 · below 58578 · 1W magnet 63597 · 1M 54960 · 30.5% above
- ETF netflow · 1D $-389M · 5D $-1645M · 20D $-5107M
- Coinbase premium · $-73.30 (-12.30 bps)
- taker buy ratio · 50.19% of last closed 1D (net +69 BTC, BINANCE SPOT)
- 4H OI change · -322 BTC (-0.94%) · 24h +2320 BTC (OKX fallback)

## 3 REGIME · swing hub · 4H
- artifact stamps: hub 2026-12-01 09:52:08 UTC · dd 2026-12-01 09:52:08 UTC
- Binance spot/perp: $61,126.83 / $61,095.00
- Coinbase premium: -55.4$ (-0.091%, Z=+1.44)
- CVD 4h/24h: 4h:+35.3/+1947.0 | 24h:+1367.1/+1069.3 BTC
- L2 depth / OBI: 1%:0.61x · 2%:0.54x · Spr:0.0016bps · OBI:-23.8%
- Cross-exchange OI & funding: 173,373 BTC ($10.59B) · F:+0.0092% [BN+BYB+OKX 3/3]
- Funding 8h/ann/90d pct: +0.0099% (+10.8%/yr) · 90D Pct:68.1%
- Options IV & 25d skew: F:47.7% · B:44.5% · 25dSk:+6.4%
- US spot ETF flow: 1D:-$423.5M | 3D:-$1.27B | 5D:-$2.07B
- Exchange netflow 24h: Net:+9,207.3 BTC (+$548.6M) | In:29,874 Out:20,667
- Stablecoin net issuance: 7D:-1.67B · 30D:-9.11B
- Macro event caution: CLEAR (>24h / NONE)
- Closed 4H structure: DOWNTREND (LH/LL)
- macro (swing hub §5):
- DXY / US 10Y: 104.20 (NEUTRAL / FLAT (-0.12 over 5d)) | 10Y:4.92%
- Real yield / BEI: Real:+2.78% | BEI:2.14%
- S&P 500 / Nasdaq: SPX:7,345 (+0.65%) | NDX:24,479
- VIX / Brent: VIX:21.18 | Brent:$88.98
- BTC-SPX corr 20D/60D: 20D:+0.45 | 60D:+0.76
- Fear&Greed / BTC dominance: F&G:12 (Extreme Fear) | Dom:58.70%
- SOFR / ON RRP: 3.98% (Vol:$3,110B)
- Credit HYG/LQD 5D: 0.7369 (+0.11% 5D)
- Rough path A_SP / MM: 4H A_SP:-0.5048 | MM PriceFlow:-0.7127 · Rough:0.620
- Hurst / Kalman / FracDiff: H:0.561 · KVel:-3.00 · d:0.15
- Gate 0 route: MACRO_DOWNTREND_DISTRIBUTION · cond A/B YES/YES · 4H DOWNTREND (LH/LL) · YES (BOS Down < $58,237.00 (11-30 16:00))

## COMPARABILITY
- Spot price: NOT COMPARABLE — tactical 2026-11-30 23:59:59 UTC / 2026-12-01 07:59:59 SGT vs regime 2026-12-01 09:52:08 UTC / 2026-12-01 17:52:08 SGT (9.9h apart). Any spread below is time, not disagreement.
- On-chain price 58,882.61: NOT COMPARABLE — daily series (2026-11-30 18:28:00 UTC / 2026-12-01 02:28:00 SGT) against intraday spot. Never read the gap as a premium.
- ETF flow: NOT COMPARABLE — Metric33 [ETF netflow · 1D $-389M · 5D $-1645M · 20D $-5107M] vs swing [1D:-$423.5M | 3D:-$1.27B | 5D:-$2.07B]
- Funding: NOT COMPARABLE — cycle quotes 8h % per venue; Metric33 quotes market-average and venue spread; swing quotes 8H% with annualised and 90D percentile. Do not average.
