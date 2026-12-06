"""Facts for the Submission 2 findings report, from the lake at two snapshots.

  uv run python findings_data.py <before> <after> > findings-data.md

Lists every row the "ingest last" paper added or changed (and what changed in it), every contested
row it caused with both sources, and the pages of the kDB that changed. The report itself is
written from this; nothing here is guessed.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from kdb_tools import lake as L
from kdb_tools.actions.base import _ident
from kdb_tools.diff import lake_diff

from kdbagent import lake as KL

HERE = Path(__file__).resolve().parent
TOML, ROOT = HERE / "kdb.toml", HERE / "kdb"


def rows_at(con, table: str, n: int) -> dict[str, dict]:
    try:
        cur = con.execute(f"SELECT * FROM {_ident(table)} AT (VERSION => {int(n)})")
    except Exception:
        return {}
    names = [d[0] for d in cur.description]
    out = {}
    for r in cur.fetchall():
        row = dict(zip(names, r))
        if isinstance(row.get("evidence"), str):
            row["evidence"] = json.loads(row["evidence"])
        out[row.get("iri") or row.get("sha256")] = row
    return out


def short(iri: str | None) -> str:
    return (iri or "").rsplit("/", 1)[-1]


def main(a: int, b: int) -> None:
    cfg = KL.lake_config(TOML)
    report = lake_diff(cfg, ROOT, a, b)
    tables = report.extra["tables"]
    lake = L.Lake.open(cfg)
    con = lake.con
    try:
        papers = rows_at(con, "papers", b)
        by_sha = {p["media"]: f'{p["title"]} (arXiv {p["arxiv_id"]})' for p in papers.values()}
        models = {**rows_at(con, "models", a), **rows_at(con, "models", b)}
        old_results, new_results = rows_at(con, "results", a), rows_at(con, "results", b)

        print(f"# Findings data: lake snapshots {a} -> {b}\n")
        print(f"actions: {len(report.extra.get('actions', []))}; "
              f"unlogged changes: {sum(f.rule == 'diff.unlogged' for f in report.findings)}\n")
        print("## Rows per table\n")
        print("| table | added | changed | removed |\n|---|---|---|---|")
        for t, e in sorted(tables.items()):
            if any(e[k] for k in ("added", "changed", "removed")):
                print(f"| {t} | {len(e['added'])} | {len(e['changed'])} | {len(e['removed'])} |")

        for t, e in sorted(tables.items()):
            if t == "kdb.media" or not e["changed"]:
                continue
            old, new = rows_at(con, t, a), rows_at(con, t, b)
            print(f"\n## Changed rows in {t}\n")
            for item in e["changed"]:
                k = item["iri"]
                o, n = old.get(k, {}), new.get(k, {})
                what = []
                for col in sorted(set(o) | set(n)):
                    if o.get(col) == n.get(col):
                        continue
                    if col == "evidence":
                        added = (n.get(col) or [])[len(o.get(col) or []):]
                        srcs = sorted({by_sha.get(x.get("sha256"), x.get("sha256", "")[:10]) for x in added})
                        what.append(f"evidence +{len(added)} from {'; '.join(srcs)}")
                    elif col == "aliases":
                        what.append(f"aliases +{sorted(set(n.get(col) or []) - set(o.get(col) or []))}")
                    else:
                        what.append(f"{col}: {o.get(col)!r} -> {n.get(col)!r}")
                print(f"- `{k}` ({n.get('title') or o.get('title') or ''}): " + "; ".join(what))

        print("\n## Added rows (by table)\n")
        for t, e in sorted(tables.items()):
            if t == "kdb.media" or not e["added"]:
                continue
            new = rows_at(con, t, b)
            print(f"\n### {t} ({len(e['added'])})\n")
            if t == "results":  # totals first: by condition, and by model
                from collections import Counter
                rs = [new.get(i["iri"], {}) for i in e["added"]]
                by_cond = Counter(f"{short(r.get('suite'))} / {short(r.get('perturbation')) or 'none'}" for r in rs)
                by_model = Counter(models.get(r.get("model"), {}).get("title", short(r.get("model"))) for r in rs)
                print("by suite / perturbation: " + "; ".join(f"{k} {v}" for k, v in by_cond.most_common()) + "\n")
                print("by model: " + "; ".join(f"{k} {v}" for k, v in by_model.most_common()) + "\n")
            for item in e["added"]:
                r = new.get(item["iri"], {})
                label = r.get("title") or r.get("claim") or ""
                if t == "results":
                    label = (f"{models.get(r.get('model'), {}).get('title', short(r.get('model')))} | "
                             f"{short(r.get('suite'))} | {short(r.get('perturbation')) or '-'} | {r.get('value')} "
                             f"{r.get('metric')} | p.{(r.get('evidence') or [{}])[0].get('page')}")
                print(f"- `{short(item['iri'])}` {label}")

        print("\n## Contested rows added: both sources\n")
        new_contested = rows_at(con, "contested", b)
        for item in tables.get("contested", {}).get("added", []):
            c = new_contested.get(item["iri"], {})
            sides = []
            for ref in [c.get("claim"), *(c.get("disputed_by") or [])]:
                iri = (ref or "").split("#")[0]
                r = new_results.get(iri) or old_results.get(iri) or {}
                ev = (r.get("evidence") or [{}])[0]
                sides.append(f"{models.get(r.get('model'), {}).get('title', short(r.get('model')))} = {r.get('value')} "
                             f"on {short(r.get('suite'))}/{short(r.get('perturbation')) or '-'} "
                             f"[{by_sha.get(ev.get('sha256'), '?')}, p.{ev.get('page')}]")
            print(f"- `{short(item['iri'])}`: " + "  VS  ".join(sides))
        if not tables.get("contested", {}).get("added"):
            print("(none)")
    finally:
        lake.close()

    print("\n## Pages of the kDB that changed (git)\n")
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--stat", "before-libero-plus", "submission-2"],
                             capture_output=True, text=True, check=True).stdout
        print("```\n" + out + "```")
    except subprocess.CalledProcessError as e:
        print(f"(git diff failed: {e.stderr.strip()})")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
