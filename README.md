# MONOCLE

One pack. Three sources. No opinions.

MONOCLE merges three public BTC feeds into a single paste-ready document: the analysis prompt first, the market data
second. You copy it into an AI and get a verdict. It is a document with a copy button, not an analysis engine.

**Page:** https://aikeluargalee-tech.github.io/btc-monocle/

## What it reads

| section | source | cadence |
|---|---|---|
| CYCLE | [BTC On-Chain Dashboard](https://aikeluargalee-tech.github.io/btc-onchain-dashboard/data.json) | daily series, 6h builds |
| TACTICAL | [Metric33](https://github.com/aikeluargalee-tech/Metric33) | 4H |
| REGIME | [btc-swing-engine data hub](https://github.com/aikeluargalee-tech/btc-swing-engine) | 4H |

All three are public GETs. MONOCLE holds no keys and writes nothing upstream.

## What it refuses to do

- **No verdicts, scores or probabilities.** The AI you paste into produces the judgement.
- **No opinion below the prompt.** The data section holds numbers, stamps and status words only. `build.py --check`
  fails the build if a judgement word appears there.
- **No averaging.** Where two sources disagree, both values are printed with both stamps, under one of three words:
  `CONFLICT` (same metric, same definition, >1% apart) · `NOT COMPARABLE` (same name, different window or definition)
  · `STALE` (different day).
- **No silence about gaps.** A dead feed prints `UNAVAILABLE — <reason>`, the pack is marked `PARTIAL`, and the build
  still succeeds. A labelled gap beats no pack.

## Files

```
prompt.md     the analysis prompt, versioned on line 1 — edit it, bump the version
pack.py       three fetchers + composer, stdlib only
build.py      prompt + pack → pack.md + pack.json  (--check for the CI smoke test)
index.html    static page: status chips, Copy Pack, Refresh
pack.md       the artefact you paste
pack.json     the same content, structured
```

## Local use

```bash
python build.py            # writes pack.md + pack.json
python build.py --check    # verify no judgement words leaked into the data
python pack.py --section cycle     # inspect one source
```

No dependencies. Python 3.11+.

## Time convention

Every date-time MONOCLE prints carries **UTC and SGT** — the prompt version line (built stamp), the pack as-of line,
each source stamp, and the page clock. `{BUILT}` in `prompt.md` is replaced at build time with
`YYYY-MM-DD HH:MM:SS UTC / HH:MM:SS SGT`.

## Refresh

The **Refresh** button opens the GitHub build workflow in a new tab and then re-reads the published pack. A page
cannot trigger a rebuild without a token, so the workflow page is where the rebuild actually happens; the page also
re-checks itself every five minutes and always prints the clock of its last read.

## Freshness rule

The as-of stamp at the top is the **oldest** of the three sources, because a pack is only as fresh as its weakest
input. Per-source ages are shown as chips on the page. Tolerances: cycle 26h, tactical 6h, regime 6h.
