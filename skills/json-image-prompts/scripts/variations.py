#!/usr/bin/env python3
"""Expand a base JSON prompt along permutation axes and write one file per variation.

  python3 variations.py base.json axes.json --out batch/ --limit 60

base.json   locked prompt fields
axes.json   {"field": ["option A", "option B"], ...}  2 or 3 axes at most
"""
import argparse, itertools, json, os, sys, hashlib


def flatten(d, sep=" · "):
    """Prose version of the JSON, for models that ignore structure."""
    parts = []
    for k, v in d.items():
        if v in (None, "", [], {}):
            continue
        if k in ("seed", "aspect_ratio"):
            continue
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v)
        parts.append(str(v) if k != "constraints" else f"no {v}")
    return sep.join(parts)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("base")
    p.add_argument("axes")
    p.add_argument("--out", default="batch")
    p.add_argument("--limit", type=int, default=60)
    p.add_argument("--fixed-seed", type=int, default=None,
                   help="same seed everywhere, isolates the effect of each field")
    a = p.parse_args()

    base = json.load(open(a.base, encoding="utf-8"))
    axes = json.load(open(a.axes, encoding="utf-8"))

    if len(axes) > 3:
        print(f"warning: {len(axes)} axes. Past 3, images differ in everything "
              f"and stop being comparable.", file=sys.stderr)

    fields = list(axes)
    combos = list(itertools.product(*(axes[f] for f in fields)))
    if len(combos) > a.limit:
        print(f"warning: {len(combos)} combinations, keeping {a.limit}.", file=sys.stderr)
        combos = combos[:a.limit]

    os.makedirs(a.out, exist_ok=True)
    index = []
    for i, combo in enumerate(combos, 1):
        v = dict(base)
        v.update(dict(zip(fields, combo)))
        if a.fixed_seed is not None:
            v["seed"] = a.fixed_seed
        elif "seed" not in v:
            h = hashlib.sha1(json.dumps(v, sort_keys=True).encode()).hexdigest()
            v["seed"] = int(h[:8], 16) % 10**8

        name = f"{i:03d}.json"
        with open(os.path.join(a.out, name), "w", encoding="utf-8") as f:
            json.dump(v, f, ensure_ascii=False, indent=2)
        index.append({"file": name, **dict(zip(fields, combo)), "prose": flatten(v)})

    with open(os.path.join(a.out, "_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    print(f"{len(combos)} variations in {a.out}/")
    print(f"permuted axes: {', '.join(fields)}")
    print(f"index with prose versions: {a.out}/_index.json")


if __name__ == "__main__":
    main()
