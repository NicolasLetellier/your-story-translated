#!/usr/bin/env python3
"""Split a project's source into ~4000-character chunks, and reassemble translations.

Usage:
  python3 scripts/chunks.py split <author>/<project> [--size 4000]
  python3 scripts/chunks.py status <author>/<project> [<target language>]
  python3 scripts/chunks.py assemble <author>/<project> [<target language>]

A project lives in authors/<author>/projects/<project>/ (a bare <project> is
accepted when only one author has a project of that name). Its project.json
gives the source language and the list of target languages:
  {"source": {"language": "French", "code": "fr"},
   "targets": [{"language": "Catalan", "code": "ca"}]}
<target language> is a target's name in lowercase with hyphens for spaces
(e.g. catalan, brazilian-portuguese), which is also its folder in the project;
it can be left out when the project has one target.

Source convention: one paragraph per line, a blank line between sections.
Leading one-line blocks (title, author) are front matter and go into chunk 01.

split    writes <project>/source/chunks/NN.<src>.txt and manifest.json, shared by
         all targets. Each paragraph is labelled [§s.p] (as in the briefs and
         glossaries). Chunks are cut between sections; a section longer than
         --size is cut between paragraphs. Refuses to overwrite existing chunks.
status   lists chunks and whether <project>/<target>/chunks/NN.<tgt>.txt exists.
assemble joins those into <project>/<target>/translation/<title>.<ext>, where
         <title> is the target's translated title for that source file
         ("titles" in project.json: {"<source file>": "<translated title>"}).
         Without a recorded title, the source file name is kept.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUTHORS = ROOT / "authors"


def project_dir(ref):
    """Resolve '<author>/<project>' (or a unique bare '<project>')."""
    if "/" in ref:
        author, project = ref.split("/", 1)
        pdir = AUTHORS / author / "projects" / project
        if not pdir.is_dir():
            sys.exit(f"no project {pdir.relative_to(ROOT)}")
        return pdir
    hits = [h for h in sorted(AUTHORS.glob(f"*/projects/{ref}")) if h.is_dir()]
    if len(hits) != 1:
        found = ", ".join(f"{h.parent.parent.name}/{ref}" for h in hits) or "none"
        sys.exit(f"give <author>/<project> for '{ref}' (found: {found})")
    return hits[0]


def config(pdir):
    pj = pdir / "project.json"
    if not pj.exists():
        sys.exit(f"{pj.relative_to(ROOT)} missing: run /setup <author>/<project>")
    return json.loads(pj.read_text(encoding="utf-8"))


def source_code(pdir):
    code = config(pdir).get("source", {}).get("code")
    if not code:
        sys.exit("project.json has no source code: run /setup <author>/<project>")
    return code


def slug(language):
    """'Brazilian Portuguese' -> 'brazilian-portuguese' (folder and command name)."""
    return "-".join(language.lower().replace("_", " ").split())


def target_entry(pdir, name):
    """project.json entry of a target language (by name; the only one if None)."""
    targets = config(pdir).get("targets", [])
    names = {slug(t["language"]): t for t in targets}
    if name is None:
        if len(names) != 1:
            sys.exit(f"give the target language ({', '.join(names) or 'none in project.json'})")
        name = next(iter(names))
    name = slug(name)
    if name not in names:
        sys.exit(f"'{name}' is not a target in project.json "
                 f"({', '.join(names) or 'none'}): run /setup <author>/<project> <target>")
    return name, names[name]


def target(pdir, name):
    """(target folder, target code) for a target language name."""
    name, entry = target_entry(pdir, name)
    return pdir / name, entry["code"]


def output_name(source, titles):
    """File name for an assembled translation: the translated title if recorded."""
    title = titles.get(source)
    if not title:
        return source
    safe = "".join(c for c in title if c not in '/\\:*?"<>|').strip().rstrip(".")
    return safe + Path(source).suffix if safe else source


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
    pdir = project_dir(project)
    src_code = source_code(pdir)
    cdir = pdir / "source" / "chunks"
    if cdir.exists() and any(cdir.glob(f"*.{src_code}.txt")):
        sys.exit(f"{cdir} already has chunks; delete them first to re-split.")
    sources = sorted(p for p in (pdir / "source").iterdir()
                     if p.is_file() and p.suffix in (".txt", ".md") and not p.name.startswith("."))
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
            (cdir / f"{cid}.{src_code}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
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
    pdir = project_dir(project)
    cdir = pdir / "source" / "chunks"
    mf = cdir / "manifest.json"
    if not mf.exists():
        sys.exit(f"no chunks yet: run split {project}")
    return pdir, cdir, json.loads(mf.read_text(encoding="utf-8"))


def status(project, tname=None):
    pdir, _, manifest = load(project)
    tdir, tgt = target(pdir, tname)
    for m in manifest:
        done = (tdir / "chunks" / f"{m['chunk']}.{tgt}.txt").exists()
        print(f"{m['chunk']}  {m['range']:<14} {'translated' if done else '—'}")


def assemble(project, tname=None):
    pdir, _, manifest = load(project)
    tdir, tgt = target(pdir, tname)
    titles = target_entry(pdir, tname)[1].get("titles", {})
    out = {}
    for m in manifest:
        tr = tdir / "chunks" / f"{m['chunk']}.{tgt}.txt"
        if not tr.exists():
            print(f"stopping at chunk {m['chunk']}: not translated yet")
            break
        text = tr.read_text(encoding="utf-8").strip("\n")
        acc = out.setdefault(m["source"], [])
        if acc:
            acc.append("\n\n" if m["starts_section"] else "\n")
        acc.append(text)
    odir = tdir / "translation"
    odir.mkdir(parents=True, exist_ok=True)
    has_title = {m["source"] for m in manifest if m.get("front")}
    for source, parts in out.items():
        if source in has_title and source not in titles:
            print(f"note: no translated title recorded for {source} "
                  "(project.json \"titles\"): keeping the source file name")
        name = output_name(source, titles)
        (odir / name).write_text("".join(parts) + "\n", encoding="utf-8")
        print(f"wrote {(odir / name).relative_to(ROOT)}")


if __name__ == "__main__":
    args = sys.argv[1:]
    size = 4000
    if "--size" in args:
        k = args.index("--size")
        size = int(args[k + 1])
        del args[k:k + 2]
    if len(args) < 2 or args[0] not in ("split", "status", "assemble"):
        sys.exit(__doc__)
    cmd, ref, rest = args[0], args[1], args[2:]
    if cmd == "split":
        split(ref, size)
    else:
        {"status": status, "assemble": assemble}[cmd](ref, rest[0] if rest else None)
