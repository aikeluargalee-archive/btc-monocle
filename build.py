#!/usr/bin/env python3
"""MONOCLE build — prompt first, data second, nothing else.

    python build.py            writes pack.md and pack.json beside this file
    python build.py --check    builds and prints a summary, writes nothing (CI smoke test)

The prompt is read from prompt.md verbatim. If its first line does not start with "prompt v", the build fails rather
than shipping a pack whose questions cannot be versioned.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pack  # noqa: E402


def main():
    check = "--check" in sys.argv
    prompt = (HERE / "prompt.md").read_text(encoding="utf-8").strip()
    first = prompt.splitlines()[0]
    if not first.startswith("prompt v"):
        print(f"REFUSING: prompt.md must declare a version on line 1, got: {first[:60]!r}")
        return 2

    md_body, meta = pack.build(progress=lambda m: print(f"  {m}", file=sys.stderr))
    built = pack.dual(pack.now_utc())
    prompt = prompt.replace("{BUILT}", built)
    md = prompt + "\n\n---\n\n" + md_body
    meta["prompt_version"] = first.split("·")[0].strip()
    meta["built"] = built

    data_lines = sum(len(s["lines"]) for s in meta["sections"])
    print(f"  {meta['prompt_version']} · {meta['as_of']} · "
          f"{'COMPLETE' if meta['complete'] else 'PARTIAL'} · {data_lines} data lines · "
          f"{len(meta['flags'])} flags", file=sys.stderr)

    if check:
        bad = [l for l in md_body.splitlines()
               if any(w in l.lower() for w in (" cheap", "expensive", "exhausted", "bullish", "bearish",
                                               "likely", "suggests", "should ", "we expect"))]
        if bad:
            print("  JUDGEMENT WORDS IN DATA SECTION:", file=sys.stderr)
            for b in bad[:10]:
                print("   ", b, file=sys.stderr)
            return 3
        print("  no judgement words in data section", file=sys.stderr)
        return 0

    (HERE / "pack.md").write_text(md, encoding="utf-8")
    (HERE / "pack.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"  wrote pack.md ({len(md)} B) and pack.json", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
