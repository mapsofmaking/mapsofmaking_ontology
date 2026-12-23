"""Checks the record standards in standards/ and writes their pages.

- Every examples/good*.ttl and every list passes; every examples/bad*.ttl is refused.
- Every lab:, eq:, mat:, skill: and mom: term used in standards/ is defined here.
- Every <name>/<version>/README.md matches its shape.ttl.

Run: python scripts/standards.py           check
     python scripts/standards.py --write   rewrite the pages from the shapes
     python scripts/standards.py --file x.ttl   check one record from a pod
Needs rdflib and pyshacl."""
import pathlib
import sys

from pyshacl import validate
from rdflib import RDF, RDFS, Graph, Namespace, URIRef

ROOT = pathlib.Path(__file__).resolve().parent.parent
STD = ROOT / "standards"
SH = Namespace("http://www.w3.org/ns/shacl#")
OURS = tuple(f"https://mapsofmaking.org/ns/{n}#" for n in ("lab", "equipment", "material", "skill", "mom"))

shapes = Graph().parse(ROOT / "lab.ttl")
for f in STD.glob("*/*/shape.ttl"):
    shapes.parse(f)
lists = Graph()
for f in STD.glob("lists/*.ttl"):
    lists.parse(f)
known = Graph() + lists
for f in ROOT.glob("*.ttl"):
    known.parse(f)


def check(path):
    """(passes, messages); warnings are listed but do not refuse the record."""
    data = Graph().parse(path, publicID="https://lab.example/x/y/z/record.ttl")
    # The lists travel along, so that a link to a skill can be followed.
    ok, report, _ = validate(data + lists, shacl_graph=shapes, allow_warnings=True)
    out = []
    for r in report.subjects(SH.resultSeverity):
        level = "should" if report.value(r, SH.resultSeverity) == SH.Warning else "must"
        out.append(f"{level}: {report.value(r, SH.resultPath) or ''} {report.value(r, SH.resultMessage)}")
    return ok, sorted(out)


def page(shape_file):
    g = Graph().parse(shape_file)
    s = next(g.subjects(SH.targetClass))
    cell = lambda v: str(v).replace("|", "\\|")
    qname = lambda n: f"`{g.namespace_manager.normalizeUri(n)}`"
    rows = []
    for p in g.objects(s, SH.property):
        if not g.value(p, SH.name):
            continue
        lo, hi = g.value(p, SH.minCount), g.value(p, SH.maxCount)
        need = "never" if hi is not None and int(hi) == 0 else "required" if lo else (
            "recommended" if g.value(p, SH.severity) == SH.Warning else "optional")
        rows.append((need, str(g.value(p, SH.name)), qname(g.value(p, SH.path)), cell(g.value(p, SH.description))))
    order = ["required", "recommended", "optional", "never"]
    rows.sort(key=lambda r: (order.index(r[0]), r[1]))
    ex = sorted((shape_file.parent / "examples").glob("*.ttl"))
    return "\n".join([
        f"# {g.value(s, RDFS.label)}, version {shape_file.parent.name}", "",
        f"{g.value(s, RDFS.comment)}", "",
        f"- Address: `{s}`", f"- Type: {qname(g.value(s, SH.targetClass))}", "- Status: draft", "",
        "| Field | Property | Needed | Meaning |", "|---|---|---|---|",
        *[f"| {n} | {q} | {need} | {d} |" for need, n, q, d in rows], "",
        "An app keeps every other field it finds in the record.", "",
        "Examples: " + ", ".join(f"[{e.stem}](examples/{e.name})" for e in ex), "",
        "_Written from `shape.ttl` by `scripts/standards.py --write`._", ""])


def main():
    if "--file" in sys.argv:
        path = pathlib.Path(sys.argv[sys.argv.index("--file") + 1])
        targets = set(shapes.objects(None, SH.targetClass))
        if not targets & set(Graph().parse(path).objects(None, RDF.type)):
            print("no record of a known type in this file")
            return 1
        ok, messages = check(path)
        print("passes" if ok else "refused", *messages, sep="\n  ")
        return 0 if ok else 1
    failed = False

    def report(good, text):
        nonlocal failed
        failed |= not good
        print("ok  " if good else "FAIL", text)

    for f in sorted(STD.glob("lists/*.ttl")):
        ok, messages = check(f)
        report(ok, f"{f.relative_to(ROOT)} {'' if ok else messages}")
    for f in sorted(STD.glob("*/*/examples/*.ttl")):
        ok, messages = check(f)
        want = f.name.startswith("good")
        report(ok == want, f"{f.relative_to(ROOT)}: {'passes' if ok else 'refused, ' + messages[0]}")
    defined = set(known.subjects())
    for f in sorted(STD.rglob("*.ttl")):
        for t in {t for triple in Graph().parse(f) for t in triple if isinstance(t, URIRef)}:
            if str(t).startswith(OURS) and t not in defined:
                report(False, f"{f.relative_to(ROOT)}: undefined term {t}")
    for f in sorted(STD.glob("*/*/shape.ttl")):
        readme = f.parent / "README.md"
        if "--write" in sys.argv:
            readme.write_text(page(f))
        report(readme.exists() and readme.read_text() == page(f), f"{readme.relative_to(ROOT)} matches its shape")
    return 1 if failed else 0


sys.exit(main())
