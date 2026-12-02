prompt v1.2 · built 2026-12-02 05:42:13 UTC / 2026-12-02 13:42:13 SGT · DO NOT edit without bumping the version line above; packs from different prompt versions are not comparable.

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

# PACK · as of 2026-12-01 14:27:00 UTC / 2026-12-01 22:27:00 SGT (oldest source) · monocle v1.2 · PARTIAL

## SOURCES
- cycle 2026-12-01 14:27:00 UTC / 2026-12-01 22:27:00 SGT OK · tactical 2026-12-01 15:50:44 UTC / 2026-12-01 23:50:44 SGT STALE · regime 2026-12-02 03:57:16 UTC / 2026-12-02 11:57:16 SGT OK

## FLAGS
- OnChainLab MVRV excluded — stale (2026-10-16)
- Adjusted NVT excluded — see disputed note
- LTH SOPR — direction only, not comparable
- SOURCE_DRIFT — tactical is 12.1h behind regime (2026-12-01 15:50:44 UTC / 2026-12-01 23:50:44 SGT vs 2026-12-02 03:57:16 UTC / 2026-12-02 11:57:16 SGT). Cross-section comparisons over 1h are void; read structure from the newer feed only.
- Macro (FRED) in the on-chain source is empty — macro above is read from the swing hub instead
- tactical: STALE — 13.9h old (tolerance 6.0h)
- Daily series are provisional until 00:00 UTC; a pack built mid-day is not a settled close

## 1 CYCLE · on-chain · daily
- MVRV ratio: 1.146 (as of 2026-12-01)
- MVRV Z-score: 0.2487 (as of 2026-12-01)
- SOPR all: 0.9916 (as of 2026-12-01)
- SOPR STH: 1.0030 (as of 2026-12-01)
- NVT ratio: 17.93 (as of 2026-12-01)
- Realized price USD: 52,865.96 (as of 2026-12-01)
- BTC price USD: 60,562.29 (as of 2026-12-01)
- Supply in profit BTC: 9.62M (as of 2026-12-01)
- Supply in loss BTC: 10.50M (as of 2026-12-01)
- LTH supply BTC (soft): 16.02M (as of 2026-12-01)
- STH supply BTC (soft): 4.10M (as of 2026-12-01)
- Supply last active >=1y %: 68.32 (as of 2026-12-01)
- Supply last active >=5y %: 34.03 (as of 2026-12-01)
- Hashrate EH/s: 987.66 (as of 2026-12-01)
- Median fee sat/vB: 1.2059 (as of 2026-12-01)
- Active addresses (tx): 766,811 (as of 2026-12-01)
- Block fees USD: 215,775 (as of 2026-12-01)
- SMA50: 72,406.86
- SMA200: 71,405.80
- Mayer multiple: 0.8481
- RSI14: 33.43
- Realized vol 30d %: 47.67
- Drawdown from ATH %: -51.44
- OKX swap: funding 0.0100%/8h (APR 10.95%) · OI $2.08B (34,338 BTC) · basis -0.027%
- Deribit perp: funding 0.0029%/8h · OI $904.19M · basis +0.024%
- Mempool: fees fastest/30m/1h/economy = 2/1/1/1 sat/vB · tx 76598 · vsize 31.6 MvB
- Difficulty: -7.90% retarget estimate (1436 blocks left)
- HODL waves: < 1 day 0.95% · 1 day - 1 week 2.02% · 1 week - 1 month 5.49% · 1 - 3 months 7.12% · 3 - 6 months 5.90% · 6 months - 1 year 10.20% · 1 - 2 years 19.03% · 2 - 3 years 7.10% · 3 - 5 years 8.16% · 5 - 7 years 7.63% · 7 - 10 years 8.45% · > 10 years 17.95%

## 2 TACTICAL · Metric33 · 4H  [STALE]
- Spot: Binance 60,826.61 · Coinbase 60,768.41 · OKX 60,832.40
- Closed 1D close: 59,612.76
- ATR 1D/4H/1H: 2,867.93 / 1,070.81 / 530.82
- 30d POCs: 60,125.99 / 64,904.75 · VWAP30d 65,947.27
- Sweeps: support sweep 59,649-60,623
- SMA200 71,561.45 · SMA30 67,487.25
- 4H structure: DOWNTREND (LH/LL)
- 4H BOS: down=False up=True
- ADX 1D/4H: 49.6 / 17.6 · RSI14 1D/4H: 29.4 / 59.4
- CVD 30d: spot -4,944 BTC · futures -42,958 BTC
- Realized vol 30d 45.85% (p74.5) · DVOL 48.32% (p93.8) · variance premium 2.47
- next levels · below 59648-60623 (conf 24) · above 61512-62430 (conf 29)
- funding 8h, Binance · UNAVAILABLE
- funding, market avg · +0.0073% (24h ago +0.0044%)
- funding per venue · 2 venues · lowest Deribit · highest OKX
- OI Binance · UNAVAILABLE
- OI BTC venues / all perps · BTC 1-venue $2.1B · all-crypto perps $298.3B (+6.34% 24h, CMC)
- liquidations 24h · $344.3M (longs $109.5M / 32% · shorts $234.8M · 24h +10.2%)
- liq key levels · 24H max pain above 62256 · below 60231 · 1W magnet 63420 · 1M 54960 · 39.2% above
- ETF netflow · 1D $-424M · 5D $-1499M · 20D $-5132M
- Coinbase premium · $-58.20 (-9.57 bps)
- taker buy ratio · 50.33% of last closed 1D (net +151 BTC, BINANCE SPOT)
- 4H OI change · -717 BTC (-2.06%) · 24h +1063 BTC (OKX fallback)

## 3 REGIME · swing hub · 4H
- artifact stamps: hub 2026-12-02 03:57:16 UTC · dd 2026-12-02 03:57:16 UTC
- Binance spot/perp: $59,921.67 / $59,890.80
- Coinbase premium: -74.2$ (-0.124%, Z=-0.78)
- CVD 4h/24h: 4h:+237.5/+640.8 | 24h:+1668.8/+789.9 BTC
- L2 depth / OBI: 1%:1.42x · 2%:4.54x · Spr:0.0017bps · OBI:+17.5%
- Cross-exchange OI & funding: 171,048 BTC ($10.21B) · F:+0.0025% [BN+BYB+OKX 3/3]
- Funding 8h/ann/90d pct: +0.0020% (+2.2%/yr) · 90D Pct:77.8%
- Options IV & 25d skew: F:46.7% · B:44.2% · 25dSk:+7.6%
- US spot ETF flow: 1D:+$84.0M | 3D:-$728.5M | 5D:-$1.41B
- Exchange netflow 24h: Net:+5,691.3 BTC (+$339.2M) | In:22,758 Out:17,066
- Stablecoin net issuance: 7D:-1.28B · 30D:-8.95B
- Macro event caution: CLEAR (>24h / NONE)
- Closed 4H structure: DOWNTREND (LH/LL)
- macro (swing hub §5):
- DXY / US 10Y: 104.74 (RISING (+0.93 over 5d)) | 10Y:5.05%
- Real yield / BEI: DATA UNAVAILABLE [UNAVAILABLE]
- S&P 500 / Nasdaq: SPX:7,404 (+0.81%) | NDX:24,800
- VIX / Brent: VIX:19.26 | Brent:$92.44
- BTC-SPX corr 20D/60D: 20D:+0.43 | 60D:+0.76
- Fear&Greed / BTC dominance: F&G:12 (Extreme Fear) | Dom:57.70%
- SOFR / ON RRP: 4.03% (Vol:$3,445B)
- Credit HYG/LQD 5D: 0.7413 (+0.68% 5D)
- Rough path A_SP / MM: 4H A_SP:-4.5041 | MM PriceFlow:-0.1127 · Rough:2.930
- Hurst / Kalman / FracDiff: H:0.615 · KVel:+0.00 · d:0.15
- Gate 0 route: MACRO_DOWNTREND_DISTRIBUTION · cond A/B YES/YES · 4H DOWNTREND (LH/LL) · NO (BOS Up > $61,000.00 (12-01 08:00))

## COMPARABILITY
- Spot price: NOT COMPARABLE — tactical 2026-12-01 15:50:44 UTC / 2026-12-01 23:50:44 SGT vs regime 2026-12-02 03:57:16 UTC / 2026-12-02 11:57:16 SGT (12.1h apart). Any spread below is time, not disagreement.
- On-chain price 60,562.29: NOT COMPARABLE — daily series (2026-12-01 14:27:00 UTC / 2026-12-01 22:27:00 SGT) against intraday spot. Never read the gap as a premium.
- ETF flow: NOT COMPARABLE — Metric33 [ETF netflow · 1D $-424M · 5D $-1499M · 20D $-5132M] vs swing [1D:+$84.0M | 3D:-$728.5M | 5D:-$1.41B]
- Funding: NOT COMPARABLE — cycle quotes 8h % per venue; Metric33 quotes market-average and venue spread; swing quotes 8H% with annualised and 90D percentile. Do not average.
