"""Checks that need no LaTeX: run before every upload.

    python3 scripts/check.py

Reports unescaped percent signs, unbalanced braces and environments, labels that are missing or
defined twice, citation keys that are not in references.bib (and entries never cited), missing
input files and figures, verbatim lines that are too long for the page, and the word count of the
main text (ICML allows eight pages). Two rules of the ICML example paper are checked as well: several
keys in one citation are in order of year, and the abstract has at most six sentences.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN_SECTIONS = ["abstract", "introduction", "related_work", "method", "experiments", "limitations",
                 "conclusion"]
problems: list[str] = []


def strip(text: str, keep_verbatim: bool = False) -> str:
    """The text without comments (and without verbatim blocks, whose content is not LaTeX)."""
    if not keep_verbatim:
        text = re.sub(r"(?s)\\begin\{verbatim\}.*?\\end\{verbatim\}", "", text)
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.splitlines())


def files() -> list[Path]:
    main = (ROOT / "main.tex").read_text()
    out, seen, todo = [ROOT / "main.tex"], set(), re.findall(r"\\input\{([^}]+)\}", strip(main))
    while todo:
        name = todo.pop(0)
        path = ROOT / (name if name.endswith(".tex") else name + ".tex")
        if name in seen:
            continue
        seen.add(name)
        if not path.exists():
            problems.append(f"missing input file: {name}")
            continue
        out.append(path)
        todo += re.findall(r"\\input\{([^}]+)\}", strip(path.read_text()))
    return out


texts = {p: p.read_text() for p in files()}
labels: dict[str, str] = {}
refs: set[str] = set()
cites: set[str] = set()
for path, raw in texts.items():
    rel = path.relative_to(ROOT)
    for n, line in enumerate(raw.splitlines(), 1):
        if "\t" in line:
            problems.append(f"{rel}:{n}: tab character")
    body = strip(raw)
    in_verbatim = False
    for n, line in enumerate(raw.splitlines(), 1):               # "46%" in a sentence eats the rest of the line
        if "\\begin{verbatim}" in line:
            in_verbatim = True
        if "\\end{verbatim}" in line:
            in_verbatim = False
        first = re.search(r"(?<!\\)%", line)
        if not in_verbatim and first and first.start() and line[first.start() - 1].isdigit():
            problems.append(f"{rel}:{n}: unescaped % after a number")
    depth = 0
    for ch in re.sub(r"\\[{}]", "", body):
        depth += ch == "{"
        depth -= ch == "}"
        if depth < 0:
            break
    if depth:
        problems.append(f"{rel}: braces do not balance ({depth:+d})")
    if len(re.findall(r"(?<!\\)\$", body)) % 2:
        problems.append(f"{rel}: odd number of $")
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", strip(raw, keep_verbatim=True)):
        if m.group(1) == "begin":
            stack.append(m.group(2))
        elif not stack or stack.pop() != m.group(2):
            problems.append(f"{rel}: \\end{{{m.group(2)}}} does not match")
    if stack:
        problems.append(f"{rel}: unclosed environments {stack}")
    for lab in re.findall(r"\\label\{([^}]+)\}", body):
        if lab in labels:
            problems.append(f"label {lab} defined in {labels[lab]} and {rel}")
        labels[lab] = str(rel)
    for group in re.findall(r"\\[cC]ref\{([^}]+)\}|\\(?:eq)?ref\{([^}]+)\}", body):
        refs.update(x.strip() for g in group if g for x in g.split(","))
    for group in re.findall(r"\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]+)\}", body):
        cites.update(x.strip() for x in group.split(","))
    for fig in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", body):
        if not (ROOT / fig).exists():
            problems.append(f"{rel}: missing figure {fig}")
    for block in re.findall(r"(?s)\\begin\{verbatim\}(.*?)\\end\{verbatim\}", raw):
        for line in block.splitlines():
            if len(line) > 100:
                problems.append(f"{rel}: verbatim line of {len(line)} characters: {line[:40]}...")
    if re.search(r"[^\x00-\x7f]", raw):
        problems.append(f"{rel}: non-ASCII character {re.search(r'[^\x00-\x7f]', raw).group(0)!r}")

bib = (ROOT / "references.bib").read_text()
keys = re.findall(r"@\w+\{([^,\s]+),", bib)
problems += [f"cited but not in references.bib: {k}" for k in sorted(cites - set(keys))]
problems += [f"reference to a missing label: {r}" for r in sorted(refs - set(labels))]
problems += [f"duplicate bib key: {k}" for k in sorted({k for k in keys if keys.count(k) > 1})]
unused = sorted(set(keys) - cites)

# ICML's example paper: several keys in one \cite go in order of year; the abstract has roughly 4 to 6 sentences
years = {m.group(1): int(m.group(2)) for m in re.finditer(r"@\w+\{([^,\s]+),.*?year\s*=\s*\{?(\d{4})", bib, re.S)}
for path, raw in texts.items():
    for m in re.finditer(r"\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]+)\}", strip(raw)):
        ks = [k.strip() for k in m.group(1).split(",")]
        ys = [years.get(k, 0) for k in ks]
        if ys != sorted(ys):
            problems.append(f"{path.relative_to(ROOT)}: citation keys not in order of year: {', '.join(ks)}")
abstract = re.sub(r"\\(begin|end)\{abstract\}", "", strip((ROOT / "sections" / "abstract.tex").read_text()))
sentences = len(re.findall(r"[.!?](?=\s+[A-Z\\]|\s*$)", abstract.strip()))
if sentences > 6:
    problems.append(f"sections/abstract.tex: {sentences} sentences (the ICML example paper asks for roughly 4 to 6)")
unreferenced = sorted(k for k in set(labels) - refs if k.split(":")[0] in ("fig", "tab"))
problems += [f"figure or table never referenced: {k}" for k in unreferenced]


def words(name: str) -> int:
    t = strip((ROOT / "sections" / f"{name}.tex").read_text())
    t = re.sub(r"(?s)\\begin\{(figure\*?|table\*?|equation|align)\}.*?\\end\{\1\}", " ", t)
    t = re.sub(r"\\(?:cite[tp]?|[cC]ref|label|input|ref)\*?(?:\[[^\]]*\])*\{[^}]*\}", " ", t)
    t = re.sub(r"\$[^$]*\$", " x ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?|[{}\[\]]", " ", t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'.,%-]*", t))


counts = {s: words(s) for s in MAIN_SECTIONS}
print("words in the main text:", ", ".join(f"{k} {v}" for k, v in counts.items()), "| total", sum(counts.values()))
todo = sum(len(re.findall(r"\\todo\{", strip(t))) for t in texts.values())
pending = sum(len(re.findall(r"\\pending\b", strip(t))) for p, t in texts.items() if p.name != "macros.tex")
print(f"open items: {todo} \\todo notes, {pending} pending table cells")
print(f"files {len(texts)}, labels {len(labels)}, citations {len(cites)} of {len(keys)} bib entries"
      + (f" (not cited: {', '.join(unused)})" if unused else ""))
print("\n".join(problems) if problems else "no problems found")
sys.exit(1 if problems else 0)
