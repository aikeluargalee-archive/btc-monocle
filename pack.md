prompt v1.1 · built 2026-11-30 05:25:24 UTC / 13:25:24 SGT · DO NOT edit without bumping the version line above; packs from different prompt versions are not comparable.

# Analysis Instructions

Produce an independent, intellectually honest, and sceptical assessment of Bitcoin's market conditions from the snapshot below (covering on-chain, price/market structure, derivatives, liquidity, and macro where available).
- Use independent judgement; do not force a predetermined framework or bullish/bearish conclusion, and do not manufacture a narrative if evidence is mixed or insufficient.
- Distinguish direct data observations from interpretations/hypotheses, and separate short-term, intermediate-term, and longer-term structure.
- Respect the Flags, timestamps, and provisional bar status below; assess data quality, freshness, and comparability before relying on any metric, and treat "-" or omitted feeds as unavailable (not zero).
- Prioritise evidence by relevance/reliability, examine cross-domain relationships and contradictions, consider alternative explanations, and explicitly state what material evidence is missing (e.g., ETF flows, exchange reserves, order flow, liquidations).
- Calibrate your confidence for major conclusions with supporting/weakening evidence, and do not force a trading recommendation.

Address: (1) what is actually happening, (2) what on-chain data suggests about investor behaviour/valuation, (3) what price structure reveals about the regime, (4) what derivatives positioning and liquidity/macro conditions suggest, (5) where domains confirm or contradict each other, (6) the most plausible explanation and credible alternatives, (7) missing evidence, and (8) calibrated confidence + regime outlook (short/intermediate/long-term).

Return exactly sections 1–8 in that order, no preamble, no summary before section 1, no restating these instructions.

---

# PACK · as of 2026-11-30 01:04:39 UTC / 09:04:39 SGT (oldest source) · monocle v1 · COMPLETE

## SOURCES
- cycle 2026-11-30 04:15:00 UTC / 12:15:00 SGT OK · tactical 2026-11-30 01:04:39 UTC / 09:04:39 SGT OK · regime 2026-11-30 04:36:55 UTC / 12:36:55 SGT OK

## FLAGS
- OnChainLab MVRV excluded — stale (2026-10-16)
- Adjusted NVT excluded — see disputed note
- LTH SOPR — direction only, not comparable
- Macro (FRED) block is empty in the on-chain source — macro conditions are UNAVAILABLE
- Daily series are provisional until 00:00 UTC; a pack built mid-day is not a settled close

## 1 CYCLE · on-chain · daily
- MVRV ratio: 1.140 (as of 2026-11-30)
- MVRV Z-score: 0.2395 (as of 2026-11-30)
- SOPR all: 1.0009 (as of 2026-11-30)
- SOPR STH: 1.0017 (as of 2026-11-30)
- NVT ratio: 34.21 (as of 2026-11-30)
- Realized price USD: 52,958.71 (as of 2026-11-30)
- BTC price USD: 60,369.27 (as of 2026-11-30)
- Supply in profit BTC: 9.34M (as of 2026-11-30)
- Supply in loss BTC: 10.78M (as of 2026-11-30)
- LTH supply BTC (soft): 16.05M (as of 2026-11-30)
- STH supply BTC (soft): 4.07M (as of 2026-11-30)
- Supply last active >=1y %: 68.37 (as of 2026-11-30)
- Supply last active >=5y %: 34.03 (as of 2026-11-30)
- Hashrate EH/s: 938.31 (as of 2026-11-30)
- Median fee sat/vB: 0.1214 (as of 2026-11-30)
- Active addresses (tx): 569,592 (as of 2026-11-30)
- Block fees USD: 178,959 (as of 2026-11-30)
- SMA50: 72,847.58
- SMA200: 71,502.47
- Mayer multiple: 0.8443
- RSI14: 31.20
- Realized vol 30d %: 47.57
- Drawdown from ATH %: -51.60
- OKX swap: funding 0.0046%/8h (APR 5.01%) · OI $1.92B (31,872 BTC) · basis -0.053%
- Deribit perp: funding 0.0000%/8h · OI $827.79M · basis +0.014%
- Mempool: fees fastest/30m/1h/economy = 1/1/1/1 sat/vB · tx 69413 · vsize 32.1 MvB
- Difficulty: -10.91% retarget estimate (1626 blocks left)
- HODL waves: < 1 day 0.33% · 1 day - 1 week 2.38% · 1 week - 1 month 5.45% · 1 - 3 months 7.27% · 3 - 6 months 5.91% · 6 months - 1 year 10.28% · 1 - 2 years 19.07% · 2 - 3 years 7.10% · 3 - 5 years 8.17% · 5 - 7 years 7.63% · 7 - 10 years 8.45% · > 10 years 17.95%

## 2 TACTICAL · Metric33 · 4H
- Spot: Binance 60,102.02 · Coinbase 60,025.40 · OKX 60,096.10
- Closed 1D close: 60,013.02
- ATR 1D/4H/1H: 2,874.78 / 998.83 / 523.86
- 30d POCs: 60,125.99 / 64,904.75 · VWAP30d 66,312.43
- Sweeps: resistance sweep 59,647-60,654
- SMA200 71,668.84 · SMA30 68,086.23
- 4H structure: DOWNTREND (EMA50 falling, pivots expanding)
- 4H BOS: down=False up=False
- ADX 1D/4H: 49.8 / 18.0 · RSI14 1D/4H: 29.3 / 50.0
- CVD 30d: spot -3,646 BTC · futures -41,858 BTC
- Realized vol 30d 46.02% (p75.1) · DVOL 53.90% (p98.8) · variance premium 7.88
- funding 8h, Binance · UNAVAILABLE
- funding, market avg · +0.0074% (24h ago +0.0034%)
- funding per venue · 2 venues · lowest Deribit · highest OKX
- OI Binance · UNAVAILABLE
- OI BTC venues / all perps · BTC 1-venue $1.9B · all-crypto perps $271.1B (+7.56% 24h, CMC)
- liquidations 24h · $363.2M (longs $185.5M / 51% · shorts $177.7M · 24h +170.2%)
- ETF netflow · 1D $-389M · 5D $-1645M · 20D $-5107M
- Coinbase premium · $-76.62 (-12.75 bps)
- taker buy ratio · 50.19% of last closed 1D (net +69 BTC, BINANCE SPOT)
- 4H OI change · -12 BTC (-0.04%) · 24h -1355 BTC (OKX fallback)

## 3 REGIME · swing hub · 4H
- Binance spot/perp: $60,316.01 / $60,279.90
- Coinbase premium: -95.3$ (-0.158%, Z=-1.79)
- CVD 4h/24h: 4h:+279.7/-731.6 | 24h:+370.9/-431.9 BTC
- L2 depth / OBI: 1%:0.32x · 2%:0.40x · Spr:0.0017bps · OBI:-51.1%
- Cross-exchange OI & funding: 165,930 BTC ($9.99B) · F:+0.0083% [BN+BYB+OKX 3/3]
- Funding 8h/ann/90d pct: +0.0090% (+9.9%/yr) · 90D Pct:52.6%
- Options IV & 25d skew: F:52.9% · B:47.1% · 25dSk:+6.1%
- US spot ETF flow: 1D:-$389.0M | 3D:-$1.07B | 5D:-$2.31B
- Exchange netflow 24h: Net:-1,345.3 BTC (-$80.3M) | In:8,580 Out:9,926
- Stablecoin net issuance: 7D:-0.51B · 30D:-9.02B
- Macro event caution: CLEAR (>24h / NONE)
- Closed 4H structure: UPTREND (HH/HL)

## COMPARABILITY
- Spot price: AGREE — spread 0.57% · Binance 60,102.02 · Coinbase 60,025.40 · OKX 60,096.10 · Binance(regime) 60,316.01 · on-chain 60,369.27
- ETF flow: NOT COMPARABLE — Metric33 [ETF netflow · 1D $-389M · 5D $-1645M · 20D $-5107M] vs swing [1D:-$389.0M | 3D:-$1.07B | 5D:-$2.31B]
- Funding: NOT COMPARABLE — cycle quotes 8h % per venue; Metric33 quotes market-average and venue spread; swing quotes 8H% with annualised and 90D percentile. Do not average.
