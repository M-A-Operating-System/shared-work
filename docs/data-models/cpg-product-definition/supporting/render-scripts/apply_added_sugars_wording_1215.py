"""Added sugars, the term the field uses (15 December 2026): JSON first.

The legal term is "added sugars". The document check treats "added" as change vocabulary, so the package now
declares the terms of art the field itself uses (scope.terms_of_art, each with its reason) and the check exempts them.

Usage: python3 apply_added_sugars_wording_1215.py <package-dir>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PKG: Path = Path(sys.argv[1])
FILES: tuple[str, ...] = ("attributes", "data-requirements", "lookups", "requirements", "scope", "sources", "state", "subjects")

# (old, new, minimum number of matches across all files)
PAIRS: tuple[tuple[str, str, int], ...] = (
    ("no sugars put in, without sugars put in or with no sugar put in", "no added sugars, without added sugars or no sugar added", 1),
    ("no sugars put in", "no added sugars", 5),
    ("contain sugars put in", "contain added sugars", 2),
    ("contains sugars put in", "contains added sugars", 1),
    ("with sugars put in", "with added sugars", 1),
    ("such as sugars put in", "such as added sugars", 3),
    ("The others are sugars put in,", "The others are added sugars,", 1),
    ("Sugars put in work the same way", "Added sugars work the same way", 1),
    ("total sugars and the sugars put in during making", "total sugars and added sugars", 2),
    ("the sugars a food declares as put in are those put in during processing", "the added sugars a food declares are the sugars put in during processing", 1),
    ("is not counted as sugars put in", "is not counted as added sugars", 1),
    ("count as put in, for a given finished product", "count as added sugars, for a given finished product", 1),
    ("how much of the sugars were put in", "how much of the sugars are added sugars", 1),
    ("How much of this product's sugars were put in?", "How much of this product's sugars are added sugars?", 2),
    ('"term": "Sugars put in"', '"term": "Added sugars"', 1),
    ('"name": "Sugars put in"', '"name": "Added sugars"', 1),
    ("Sugars put in is held as a value", "Added sugars are held as a value", 1),
    ("The amount of sugars put in is a nutrition value", "The amount of added sugars is a nutrition value", 1),
)

counts: dict[str, int] = {}
texts: dict[str, str] = {f: (PKG / f"{f}.json").read_text() for f in FILES}
for old, new, minimum in PAIRS:
    n = sum(t.count(old) for t in texts.values())
    assert n >= minimum, f"expected at least {minimum} of {old!r}, found {n}"
    counts[old] = n
    texts = {f: t.replace(old, new) for f, t in texts.items()}
lk = texts["lookups"]
lk, n_name = re.subn(r"Sugars put in \((EU|GB|US)\)", r"Added sugars (\1)", lk)
lk, n_code = re.subn(r"\b(EU|GB|US)-SUGARSPUTIN\b", r"\1-ADDEDSUGARS", lk)
assert n_name == 3 and n_code == 3, (n_name, n_code)
texts["lookups"] = lk

scope = json.loads(texts["scope"])
scope["terms_of_art"] = [
    {"term": "added sugars", "reason": "The legal term for sugars put into a food during making, used on the United States nutrition label and in the claim no added sugars."},
    {"term": "no sugar added", "reason": "One of the claim wordings the United States allows for a food with no added sugars."},
    {"term": "certification", "reason": "Product certification, and the marks and documents that show it, is subject matter of this design, not a statement about its own approval."},
]
texts["scope"] = json.dumps(scope, indent=2, ensure_ascii=False) + "\n"
for f, t in texts.items():
    json.loads(t)
    (PKG / f"{f}.json").write_text(t)
left = [f for f, t in texts.items() if re.search(r"[Ss]ugars? put in\b", t)]
print("applied: added sugars; phrases left that describe it:", left)
