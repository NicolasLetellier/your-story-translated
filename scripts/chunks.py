#!/usr/bin/env python3
"""Split a project's source into ~4000-character chunks, and reassemble translations.

Usage:
  python3 scripts/chunks.py split <project> [--size 4000]
  python3 scripts/chunks.py status <project>
  python3 scripts/chunks.py assemble <project>

Source convention: one paragraph per line, a blank line between sections.
Leading one-line blocks (title, author) are front matter and go into chunk 01.

split    writes projects/<p>/chunks/NN.fr.txt and chunks/manifest.json. Each
         paragraph is labelled [§s.p] (as in brief.md/glossary.md). Chunks are
         cut between sections; a section longer than --size is cut between
         paragraphs. Refuses to overwrite existing chunks.
status   lists chunks and whether NN.ca.txt exists.
assemble joins chunks/NN.ca.txt into projects/<p>/translation/<source file>.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def blocks(text):
    out, cur = [], []
    for line in text.splitlines():
        if line.strip():
            cur.append(line.rstrip())
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def split(project, size):
    pdir = ROOT / "projects" / project
    cdir = pdir / "chunks"
    if cdir.exists() and any(cdir.glob("*.fr.txt")):
        sys.exit(f"{cdir} already has chunks; delete them first to re-split.")
    sources = sorted(p for p in (pdir / "source").iterdir()
                     if p.suffix in (".txt", ".md") and not p.name.startswith("."))
    if not sources:
        sys.exit("no source file")
    cdir.mkdir(exist_ok=True)
    manifest, n = [], 0
    for src in sources:
        bl = blocks(src.read_text(encoding="utf-8"))
        front = []
        while bl and len(bl[0]) == 1 and len(bl[0][0]) < 80:
            front.append(bl.pop(0)[0])
        # units: (section index, list of (label, text))
        sections = [[(f"§{s}.{p}", t) for p, t in enumerate(b, 1)]
                    for s, b in enumerate(bl, 1)]
        # cut long sections into parts at paragraph boundaries
        parts = []  # (section no, paras, starts_section)
        for s, paras in enumerate(sections, 1):
            cur, length, first = [], 0, True
            for lab, t in paras:
                if cur and length + len(t) > size:
                    parts.append((s, cur, first))
                    cur, length, first = [], 0, False
                cur.append((lab, t))
                length += len(t) + 1
            parts.append((s, cur, first))
        # group parts greedily into chunks (10% tolerance)
        chunks, cur, length = [], [], 0
        for part in parts:
            plen = sum(len(t) + 1 for _, t in part[1])
            if cur and length + plen > size * 1.1:
                chunks.append(cur)
                cur, length = [], 0
            cur.append(part)
            length += plen
        if cur:
            chunks.append(cur)
        for i, ch in enumerate(chunks):
            n += 1
            cid = f"{n:02d}"
            first_lab, last_lab = ch[0][1][0][0], ch[-1][1][-1][0]
            lines = [f"# chunk {cid} · source: {src.name} · {first_lab}–{last_lab}"]
            if i == 0 and front:
                for f in front:
                    lines += [f"[front] {f}", ""]
            for j, (s, paras, starts) in enumerate(ch):
                if j and starts:
                    lines.append("")
                lines += [f"[{lab}] {t}" for lab, t in paras]
            (cdir / f"{cid}.fr.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
            manifest.append({"chunk": cid, "source": src.name,
                             "range": f"{first_lab}–{last_lab}",
                             "front": bool(i == 0 and front),
                             "starts_section": ch[0][2],
                             "chars": sum(len(t) for _, p, _ in ch for _, t in p)})
    (cdir / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False),
                                        encoding="utf-8")
    for m in manifest:
        print(f"{m['chunk']}  {m['range']:<14} {m['chars']:>5} chars")


def load(project):
    cdir = ROOT / "projects" / project / "chunks"
    mf = cdir / "manifest.json"
    if not mf.exists():
        sys.exit(f"no chunks yet: run split {project}")
    return cdir, json.loads(mf.read_text(encoding="utf-8"))


def status(project):
    cdir, manifest = load(project)
    for m in manifest:
        done = (cdir / f"{m['chunk']}.ca.txt").exists()
        print(f"{m['chunk']}  {m['range']:<14} {'translated' if done else '—'}")


def assemble(project):
    cdir, manifest = load(project)
    out = {}
    for m in manifest:
        ca = cdir / f"{m['chunk']}.ca.txt"
        if not ca.exists():
            print(f"stopping at chunk {m['chunk']}: not translated yet")
            break
        text = ca.read_text(encoding="utf-8").strip("\n")
        acc = out.setdefault(m["source"], [])
        if acc:
            acc.append("\n\n" if m["starts_section"] else "\n")
        acc.append(text)
    tdir = ROOT / "projects" / project / "translation"
    tdir.mkdir(exist_ok=True)
    for name, parts in out.items():
        (tdir / name).write_text("".join(parts) + "\n", encoding="utf-8")
        print(f"wrote {tdir / name}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 2 or args[0] not in ("split", "status", "assemble"):
        sys.exit(__doc__)
    size = int(args[args.index("--size") + 1]) if "--size" in args else 4000
    {"split": lambda p: split(p, size), "status": status, "assemble": assemble}[args[0]](args[1])
