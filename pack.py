#!/usr/bin/env python3
"""MONOCLE — one pack, three sources, no opinions.

Reads three public feeds and composes a data-only brief. The master prompt lives in prompt.md and is prepended
verbatim by build.py. Nothing in a section may express judgement: numbers, stamps and status words only.

    python pack.py            # build pack.md + pack.json (via build.py is preferred)
    python pack.py --section cycle|tactical|regime    # print one section, for verification

Stdlib only. No secrets. Never writes upstream.
"""
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

CYCLE_URL = "https://aikeluargalee-tech.github.io/btc-onchain-dashboard/data.json"
TACTICAL_URL = ("https://raw.githubusercontent.com/aikeluargalee-tech/Metric33/"
                "master/data/metric33_latest.json")
REGIME_URL = ("https://raw.githubusercontent.com/aikeluargalee-tech/btc-swing-engine/"
              "main/docs/btc_data_hub_latest.md")

PACK_VERSION = "monocle v1.2"
TOLERANCE_H = {"cycle": 26.0, "tactical": 6.0, "regime": 6.0}
UA = {"User-Agent": "monocle/1.0 (+btc-monocle)"}


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace")


def fetch_json(url):
    return json.loads(fetch(url))


def now_utc():
    return datetime.now(timezone.utc)


def dual(dt=None, stamp_str=None):
    """Every date-time this project prints carries UTC and SGT. Wilee's standing rule, 2026-11-30."""
    if dt is None:
        dt = parse_stamp(stamp_str) if stamp_str else None
    if dt is None:
        return str(stamp_str) if stamp_str else "unstamped"
    sgt = dt + timedelta(hours=8)
    # both sides carry a date: after 16:00 UTC the SGT day is already tomorrow, and a bare time would lie
    return (f"{dt.strftime('%Y-%m-%d %H:%M:%S')} UTC / {sgt.strftime('%Y-%m-%d %H:%M:%S')} SGT")


def parse_stamp(s):
    """Best-effort UTC datetime from the many stamp shapes the upstreams use."""
    if s is None:
        return None
    t = str(s).strip().replace("Z", "").replace(" UTC", "")
    for f in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(t[:len(f) + 2].strip(), f).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def age_h(dt):
    if dt is None:
        return None
    return (now_utc() - dt).total_seconds() / 3600.0


def fmt_num(v, dp=2):
    if v is None:
        return "UNAVAILABLE"
    if isinstance(v, str):
        return v
    if abs(v) >= 1e9:
        return f"{v / 1e9:,.{dp}f}B"
    if abs(v) >= 1e6:
        return f"{v / 1e6:,.{dp}f}M"
    if abs(v) >= 1e4:
        return f"{v:,.{dp}f}"
    return f"{v:,.4g}" if abs(v) < 1 else f"{v:,.{dp}f}"


# ---------------------------------------------------------------- cycle

CYCLE_SERIES = [
    ("mvrv_ratio", "MVRV ratio", 3),
    ("mvrv_z_std", "MVRV Z-score", 4),
    ("sopr_usd_all", "SOPR all", 4),
    ("sopr_usd_sth", "SOPR STH", 4),
    ("nvt_ratio", "NVT ratio", 2),
    ("realized_price_usd", "Realized price USD", 2),
    ("btc_price_usd", "BTC price USD", 2),
    ("supply_in_profit_btc", "Supply in profit BTC", 2),
    ("supply_in_loss_btc", "Supply in loss BTC", 2),
    ("lth_supply_btc_soft", "LTH supply BTC (soft)", 2),
    ("sth_supply_btc_soft", "STH supply BTC (soft)", 2),
    ("supply_share_ge_1y_pct", "Supply last active >=1y %", 2),
    ("supply_share_ge_5y_pct", "Supply last active >=5y %", 2),
    ("hashrate_ehs", "Hashrate EH/s", 2),
    ("feerate_p50_svb", "Median fee sat/vB", 4),
    ("active_addresses_tx", "Active addresses (tx)", 0),
    ("fee_sum_blocks_usd", "Block fees USD", 0),
]


def build_cycle():
    d = fetch_json(CYCLE_URL)
    stamp = d.get("as_of") or d.get("generated_at")
    dt = parse_stamp(d.get("generated_at")) or parse_stamp(stamp)
    lines = []

    for key, label, dp in CYCLE_SERIES:
        s = (d.get("series") or {}).get(key)
        if not s:
            lines.append(f"- {label}: UNAVAILABLE — series missing")
            continue
        day, val = s[-1][0], s[-1][1]
        lines.append(f"- {label}: {fmt_num(val, dp)} (as of {day})")

    ms = d.get("market_structure") or {}
    for key, label in (("sma_50", "SMA50"), ("sma_200", "SMA200"), ("mayer_multiple", "Mayer multiple"),
                       ("rsi_14", "RSI14"), ("realized_vol_30d", "Realized vol 30d %"),
                       ("drawdown_ath_pct", "Drawdown from ATH %")):
        s = ms.get(key)
        lines.append(f"- {label}: {fmt_num(s[-1][1]) if s else 'UNAVAILABLE'}")

    der = d.get("derivatives") or {}
    okx, dbt = der.get("okx") or {}, der.get("deribit") or {}
    if okx:
        lines.append(f"- OKX swap: funding {okx.get('funding_rate_pct'):.4f}%/8h "
                     f"(APR {okx.get('funding_apr_pct'):.2f}%) · OI ${fmt_num(okx.get('open_interest_usd'), 2)} "
                     f"({okx.get('open_interest_btc'):,.0f} BTC) · basis {okx.get('basis_pct'):+.3f}%")
    else:
        lines.append("- OKX swap: UNAVAILABLE")
    if dbt:
        lines.append(f"- Deribit perp: funding {dbt.get('funding_8h_pct'):.4f}%/8h · "
                     f"OI ${fmt_num(dbt.get('open_interest_usd'), 2)} · basis {dbt.get('basis_pct'):+.3f}%")
    else:
        lines.append("- Deribit perp: UNAVAILABLE")

    mp = d.get("mempool") or {}
    if mp.get("fees"):
        f = mp["fees"]
        m = mp.get("mempool") or {}
        lines.append(f"- Mempool: fees fastest/30m/1h/economy = {f.get('fastestFee')}/{f.get('halfHourFee')}/"
                     f"{f.get('hourFee')}/{f.get('economyFee')} sat/vB · tx {m.get('count', 'UNAVAILABLE')} · "
                     f"vsize {fmt_num((m.get('vsize') or 0) / 1e6, 1)} MvB")
        diff = mp.get("difficulty") or {}
        if diff.get("difficultyChange") is not None:
            lines.append(f"- Difficulty: {diff.get('difficultyChange'):+.2f}% retarget estimate "
                         f"({diff.get('remainingBlocks')} blocks left)")

    hc = d.get("hodl_cohorts") or {}
    if hc:
        parts = []
        for k, v in hc.items():
            s = (d.get("series") or {}).get(k)
            if s:
                parts.append(f"{v.split('(')[0].strip()} {s[-1][1] * 100:.2f}%")
        if parts:
            lines.append("- HODL waves: " + " · ".join(parts))

    rows = d.get("status_rows") or []
    srcs = "; ".join(f"{r.get('Source')}={r.get('Status')}({r.get('Latest data')})" for r in rows)
    return {"id": "cycle", "title": "1 CYCLE · on-chain · daily", "stamp": stamp, "dt": dt,
            "lines": lines, "source_status": srcs,
            "extra_flags": [n.get("flag") for n in (d.get("metric_notes") or {}).values() if n.get("flag")],
            "macro_empty": not bool(d.get("macro"))}


# ---------------------------------------------------------------- tactical

def build_tactical():
    d = fetch_json(TACTICAL_URL)
    stamp = d.get("generated_at_utc") or d.get("header")
    dt = parse_stamp(stamp)
    m = d.get("metrics") or {}
    lines = []

    pr = m.get("price") or {}
    if pr:
        lines.append(f"- Spot: Binance {fmt_num(pr.get('binance'))} · Coinbase {fmt_num(pr.get('coinbase'))} · "
                     f"OKX {fmt_num(pr.get('okx'))}")
    lines.append(f"- Closed 1D close: {fmt_num(m.get('close_1d'))}")
    atr = m.get("atr") or {}
    if atr:
        lines.append(f"- ATR 1D/4H/1H: {fmt_num(atr.get('1d'))} / {fmt_num(atr.get('4h'))} / {fmt_num(atr.get('1h'))}")
    if m.get("pocs_30d"):
        lines.append(f"- 30d POCs: {' / '.join(fmt_num(x) for x in m['pocs_30d'])} · VWAP30d {fmt_num(m.get('vwap_30d'))}")
    if m.get("sweeps"):
        lines.append(f"- Sweeps: {m['sweeps']}")
    lines.append(f"- SMA200 {fmt_num(m.get('sma200'))} · SMA30 {fmt_num(m.get('sma30'))}")
    if m.get("structure_4h"):
        lines.append(f"- 4H structure: {m['structure_4h']}")
    bos = m.get("bos_4h") or {}
    if bos:
        lines.append(f"- 4H BOS: down={bos.get('bos_down')} up={bos.get('bos_up')}")
    adx, rsi = m.get("adx") or {}, m.get("rsi14") or {}
    if adx:
        lines.append(f"- ADX 1D/4H: {fmt_num(adx.get('1d'), 1)} / {fmt_num(adx.get('4h'), 1)} · "
                     f"RSI14 1D/4H: {fmt_num(rsi.get('1d'), 1)} / {fmt_num(rsi.get('4h'), 1)}")
    cvd = m.get("cvd_30d") or {}
    if cvd:
        lines.append(f"- CVD 30d: spot {fmt_num(cvd.get('spot_btc'), 0)} BTC · futures {fmt_num(cvd.get('futures_btc'), 0)} BTC")
    rv, dv = m.get("realised_vol_30d") or {}, m.get("implied_dvol") or {}
    if rv:
        lines.append(f"- Realized vol 30d {fmt_num(rv.get('pct'), 2)}% (p{rv.get('percentile_1y')}) · "
                     f"DVOL {fmt_num(dv.get('pct'), 2)}% (p{dv.get('percentile_240d')}) · "
                     f"variance premium {fmt_num(m.get('variance_premium'), 2)}")

    # row-level context that is not in the metrics dict
    import re as _re
    wanted = ("funding", "open interest", "oi ", "liquidat", "etf", "coinbase premium", "taker",
              "next levels", "liq key levels")
    for row in d.get("rows") or []:
        low = str(row).lower()
        if any(w in low for w in wanted):
            cleaned = _re.sub(r"^\s*\d+\s+", "", str(row).strip())
            cleaned = _re.sub(r"\s{2,}", " · ", cleaned)
            lines.append(f"- {cleaned}")

    return {"id": "tactical", "title": "2 TACTICAL · Metric33 · 4H", "stamp": stamp, "dt": dt,
            "lines": lines, "source_status": "", "extra_flags": [], "macro_empty": False}


# ---------------------------------------------------------------- regime

DD_URL = ("https://raw.githubusercontent.com/aikeluargalee-tech/btc-swing-engine/"
          "main/docs/dd_latest.json")

# The on-chain dashboard's FRED block is empty, but the swing hub carries the same macro series in
# panel 5. Reading it there is what stops MACRO being UNAVAILABLE in the pack.
MACRO_ROWS = [
    ("DXY / US 10Y", "dxy / us 10y"),
    ("Real yield / BEI", "tips real"),
    ("S&P 500 / Nasdaq", "s&p 500"),
    ("VIX / Brent", "vix / brent"),
    ("BTC-SPX corr 20D/60D", "btc-spx corr"),
    ("Fear&Greed / BTC dominance", "fear & greed"),
    ("SOFR / ON RRP", "sofr"),
    ("Credit HYG/LQD 5D", "credit spread"),
]

QUANT_ROWS = [
    ("Rough path A_SP / MM", "rough path"),
    ("Hurst / Kalman / FracDiff", "hurst"),
]

REGIME_WANTED = [
    ("Binance Spot / Perp", "Binance spot/perp"),
    ("Coinbase Premium", "Coinbase premium"),
    ("CVD (4h / 24h)", "CVD 4h/24h"),
    ("L2 Depth", "L2 depth / OBI"),
    ("Cross-Exch Perp OI & Funding", "Cross-exchange OI & funding"),
    ("Funding 8H%", "Funding 8h/ann/90d pct"),
    ("Options IV Term & Skew", "Options IV & 25d skew"),
    ("US Spot ETF Flow", "US spot ETF flow"),
    ("Exchange Netflow 24H", "Exchange netflow 24h"),
    ("Stablecoin Net Issuance", "Stablecoin net issuance"),
    ("Upcoming Macro Event Caution", "Macro event caution"),
    ("Closed 4H Market Structure", "Closed 4H structure"),
]


def parse_md_tables(text):
    """label -> (value, status) from every markdown table row in the document.

    The swing hub's tables are not uniform: some have | Metric | Value | Source Tabs | Status |, the router table has
    | Field | Value | Rule |. So the status is whichever cell is a bare status token — never assumed by position,
    otherwise a rule description gets printed as if it were the feed's health.
    """
    import re as _re
    STATUS_RE = _re.compile(r"^(OK|UNAVAILABLE|STALE|PROXY|STATIC|PARTIAL|GLOBAL|N/A|—|-)$", _re.I)

    def safe_cells(row):
        """Split a table row on '|' but never inside a backtick span — the hub writes `1D:-$389M | 5D:-$2.31B`
        inside one cell, and a naive split truncates it."""
        cells, buf, tick = [], [], False
        for ch in row.strip().strip("|"):
            if ch == "`":
                tick = not tick
                buf.append(ch)
            elif ch == "|" and not tick:
                cells.append("".join(buf))
                buf = []
            else:
                buf.append(ch)
        cells.append("".join(buf))
        return [c.strip().strip("`").strip() for c in cells]

    out = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = safe_cells(line)
        if len(cells) < 2:
            continue
        label, value = cells[0], cells[1]
        status = next((c for c in cells[2:] if STATUS_RE.match(c)), "")
        if label and value:
            out[label] = (value, status)
    return out


def build_regime():
    text = fetch(REGIME_URL)
    rows = parse_md_tables(text)
    stamp = None
    for line in text.splitlines()[:8]:
        if "Retrieval Time" in line:
            stamp = line.split("`")[1] if "`" in line else None
            break
    dt = parse_stamp(stamp)
    lines, missing = [], []
    for needle, label in REGIME_WANTED:
        hit = next((k for k in rows if needle.lower() in k.lower()), None)
        if hit:
            val, status = rows[hit]
            suffix = f" [{status}]" if status and status.upper() not in ("OK", "") else ""
            lines.append(f"- {label}: {val}{suffix}")
        else:
            missing.append(label)
            lines.append(f"- {label}: UNAVAILABLE — row not matched")
    coverage = next((v for k, v in rows.items() if "Coverage" in k), None)

    # ---- macro, quant and the Gate 0 route come from the same repo's structured artifact.
    dd_stamp, dd_dt = None, None
    try:
        dd = fetch_json(DD_URL)
        dd_stamp = dd.get("retrieval_utc")
        dd_dt = parse_stamp(dd_stamp)

        def panel(frag):
            for k, v in (dd.get("panels") or {}).items():
                if frag in k.lower():
                    return v
            return None

        def row_of(pn, needle):
            for r in (pn or {}).get("rows", []):
                if needle in str(r.get("label", "")).lower():
                    return r
            return None

        p5, p6 = panel("macro"), panel("quant")
        lines.append("- macro (swing hub §5):")
        for label, needle in MACRO_ROWS:
            r = row_of(p5, needle)
            if r:
                bad = "" if str(r.get("status", "OK")).upper() == "OK" else f" [{r.get('status')}]"
                lines.append(f"- {label}: {r.get('value')}{bad}")
            else:
                missing.append(label)
                lines.append(f"- {label}: UNAVAILABLE — row not matched")
        for label, needle in QUANT_ROWS:
            r = row_of(p6, needle)
            if r:
                lines.append(f"- {label}: {r.get('value')}")
            else:
                missing.append(label)
                lines.append(f"- {label}: UNAVAILABLE — row not matched")
        veto = dd.get("section_0_veto") or {}
        if veto.get("active_route"):
            lines.append(f"- Gate 0 route: {veto.get('active_route')} · cond A/B {veto.get('cond_a')}/"
                         f"{veto.get('cond_b')} · 4H {veto.get('struct_4h_str')} · {veto.get('bos_4h_str')}")
        lines.insert(0, f"- artifact stamps: hub {stamp or 'unstamped'} · dd {dd_stamp or 'unstamped'}")
    except Exception as e:
        lines.append(f"- macro / quant / gate: UNAVAILABLE — {type(e).__name__}")

    return {"id": "regime", "title": "3 REGIME · swing hub · 4H", "stamp": stamp, "dt": dt,
            "lines": lines, "source_status": "", "extra_flags": [], "macro_empty": False,
            "row_misses": missing, "coverage": coverage, "dd_stamp": dd_stamp, "dd_dt": dd_dt}


# ---------------------------------------------------------------- assembly

def section_age(sec):
    return age_h(sec["dt"])


def status_of(sec):
    a = section_age(sec)
    if a is None:
        return "UNSTAMPED", None
    if any("UNAVAILABLE — row not matched" in l for l in sec["lines"]):
        tol = TOLERANCE_H.get(sec["id"], 6.0)
        return ("STALE" if a > tol else "PARTIAL"), a
    return ("OK" if a <= TOLERANCE_H.get(sec["id"], 6.0) else "STALE"), a


def comparability(secs):
    out = []
    # spot price: same definition, different venue -> CONFLICT if >1% apart
    tac = next(s for s in secs if s["id"] == "tactical")
    reg = next(s for s in secs if s["id"] == "regime")
    cyc = next(s for s in secs if s["id"] == "cycle")
    vals = {}
    for line in tac["lines"]:
        if line.startswith("- Spot:"):
            for part in line.replace("- Spot:", "").split("·"):
                bits = part.strip().split()
                if len(bits) >= 2:
                    try:
                        vals[bits[0]] = float(bits[1].replace(",", ""))
                    except ValueError:
                        pass
    for line in reg["lines"]:
        if line.startswith("- Binance spot/perp:"):
            v = line.split(":", 1)[1].strip().split()[0].replace("$", "").replace(",", "")
            try:
                vals["Binance(regime)"] = float(v)
            except ValueError:
                pass
    # A price comparison is only valid if both prices were taken at roughly the same moment.
    # A 5h gap between feeds manufactures a "conflict" that is just time passing.
    gap_hr = None
    if tac["dt"] and reg["dt"]:
        gap_hr = abs((tac["dt"] - reg["dt"]).total_seconds()) / 3600
    if gap_hr is not None and gap_hr > 1.0:
        out.append(f"- Spot price: NOT COMPARABLE — tactical {dual(tac['dt'])} vs regime {dual(reg['dt'])} "
                   f"({gap_hr:.1f}h apart). Any spread below is time, not disagreement.")
    elif len(vals) >= 2:
        lo, hi = min(vals.values()), max(vals.values())
        spread = (hi - lo) / lo * 100
        word = "CONFLICT" if spread > 1.0 else "AGREE"
        detail = " · ".join(f"{k} {v:,.2f}" for k, v in vals.items())
        out.append(f"- Spot price: {word} — spread {spread:.2f}% · same session · {detail}")

    cyc_price = next((float(l.split(":")[1].split()[0].replace(",", "")) for l in cyc["lines"]
                      if l.startswith("- BTC price USD:")), None)
    if cyc_price:
        out.append(f"- On-chain price {cyc_price:,.2f}: NOT COMPARABLE — daily series "
                   f"({dual(cyc['dt'])}) against intraday spot. Never read the gap as a premium.")

    # ETF flow: different windows -> NOT COMPARABLE
    tac_etf = next((l for l in tac["lines"] if "etf" in l.lower()), None)
    reg_etf = next((l for l in reg["lines"] if "ETF flow" in l), None)
    if tac_etf or reg_etf:
        out.append("- ETF flow: NOT COMPARABLE — "
                   f"Metric33 [{tac_etf.lstrip('- ').split(':', 1)[-1].strip() if tac_etf else 'UNAVAILABLE'}] vs "
                   f"swing [{reg_etf.split(':', 1)[1].strip() if reg_etf else 'UNAVAILABLE'}]")

    # funding: different definitions/windows -> NOT COMPARABLE
    out.append("- Funding: NOT COMPARABLE — cycle quotes 8h % per venue; Metric33 quotes market-average and "
               "venue spread; swing quotes 8H% with annualised and 90D percentile. Do not average.")
    return out


def flags(secs):
    out = []
    for s in secs:
        for f in s.get("extra_flags") or []:
            if f:
                out.append(f"- {f}")
    tac = next((s for s in secs if s["id"] == "tactical"), None)
    reg = next((s for s in secs if s["id"] == "regime"), None)
    if tac and reg and tac["dt"] and reg["dt"]:
        gap = abs((tac["dt"] - reg["dt"]).total_seconds()) / 3600
        if gap > 1.5:
            older, newer = (tac, reg) if tac["dt"] < reg["dt"] else (reg, tac)
            out.append(f"- SOURCE_DRIFT — {older['id']} is {gap:.1f}h behind {newer['id']} "
                       f"({dual(older['dt'])} vs {dual(newer['dt'])}). Cross-section comparisons over 1h are void; "
                       f"read structure from the newer feed only.")
    if any(s.get("macro_empty") for s in secs):
        out.append("- Macro (FRED) in the on-chain source is empty — macro above is read from the swing hub instead")
    for s in secs:
        st, a = status_of(s)
        if st == "STALE":
            out.append(f"- {s['id']}: STALE — {a:.1f}h old (tolerance {TOLERANCE_H.get(s['id'], 6)}h)")
        if st == "PARTIAL" and s.get("row_misses"):
            out.append(f"- {s['id']}: PARTIAL — rows not matched: {', '.join(s['row_misses'])}")
    out.append("- Daily series are provisional until 00:00 UTC; a pack built mid-day is not a settled close")
    return out


def build(progress=None):
    secs = []
    for fn in (build_cycle, build_tactical, build_regime):
        try:
            secs.append(fn())
        except Exception as e:
            ident = {"build_cycle": ("cycle", "1 CYCLE · on-chain · daily"),
                     "build_tactical": ("tactical", "2 TACTICAL · Metric33 · 4H"),
                     "build_regime": ("regime", "3 REGIME · swing hub · 4H")}[fn.__name__]
            secs.append({"id": ident[0], "title": ident[1], "stamp": None, "dt": None,
                         "lines": [f"- UNAVAILABLE — fetch failed: {type(e).__name__}: {e}"],
                         "source_status": "", "extra_flags": [], "macro_empty": False})
        if progress:
            progress(f"{secs[-1]['id']} built ({len(secs[-1]['lines'])} lines)")

    ages = [section_age(s) for s in secs if section_age(s) is not None]
    # COMPLETE means every section is present AND inside its freshness tolerance. A 10h-old tactical
    # feed under a COMPLETE badge is the kind of quiet lie this pack exists to prevent.
    complete = all(status_of(s)[0] == "OK" for s in secs)
    oldest = max(ages) if ages else None
    oldest_dt = (now_utc() - timedelta(hours=oldest)) if oldest is not None else None
    as_of = dual(oldest_dt) if oldest_dt else dual(now_utc())

    head = [f"# PACK · as of {as_of} (oldest source) · {PACK_VERSION} · "
            f"{'COMPLETE' if complete else 'PARTIAL'}", ""]
    # stamps, not ages: an age changes every run and would produce a commit an hour for no new data
    src_line = []
    for s in secs:
        st, _ = status_of(s)
        src_line.append(f"{s['id']} {dual(s['dt']) if s['dt'] else (s['stamp'] or 'unstamped')} {st}")
    head += ["## SOURCES", "- " + " · ".join(src_line), ""]

    fl = flags(secs)
    head += ["## FLAGS"] + (fl or ["- none"]) + [""]

    body = []
    for s in secs:
        st, a = status_of(s)
        body.append(f"## {s['title']}" + (f"  [{st}]" if st != "OK" else ""))
        body += s["lines"]
        body.append("")

    cmp_lines = comparability(secs)
    body += ["## COMPARABILITY"] + (cmp_lines or ["- none"]) + [""]

    md = "\n".join(head + body).rstrip() + "\n"
    return md, {"as_of": as_of, "complete": complete, "sections": [
        {"id": s["id"], "stamp": s["stamp"], "age_h": section_age(s), "status": status_of(s)[0],
         "lines": s["lines"]} for s in secs], "flags": fl, "comparability": cmp_lines}


if __name__ == "__main__":
    if "--section" in sys.argv:
        which = sys.argv[sys.argv.index("--section") + 1]
        fn = {"cycle": build_cycle, "tactical": build_tactical, "regime": build_regime}[which]
        s = fn()
        print(f"## {s['title']} · stamp {s['stamp']}")
        print("\n".join(s["lines"]))
        raise SystemExit(0)
    md, meta = build(progress=lambda m: print(f"  {m}", file=sys.stderr))
    print(md)
