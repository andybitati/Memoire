"""Vérifie que chaque « Texte initial » de revision/style_review.md existe dans les sources.

Les citations contenant « ¶ » sont découpées en morceaux vérifiés séparément.
Usage (depuis la racine du dépôt) : python -I revision/scripts/check_style_quotes.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    review = (ROOT / "revision" / "style_review.md").read_text(encoding="utf-8")
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in
                       (ROOT / "ARIEL_LOGMINER_MEMOIRE_FINAL").rglob("*.tex"))
    corpus = re.sub(r"\s+", " ", corpus)
    entries = re.findall(r"### (S-\d+).*?\*\*Texte initial[^:]*:\*\* « (.*?) »\n", review, flags=re.S)
    bad = 0
    for ident, quote in entries:
        parts = [re.sub(r"\s+", " ", p).strip() for p in quote.split("¶")]
        missing = [p for p in parts if p and p not in corpus]
        bad += bool(missing)
        print(f"{ident}: {'OK' if not missing else 'INTROUVABLE : ' + missing[0][:80]}")
    print(f"{len(entries)} citations, {bad} introuvable(s)")


if __name__ == "__main__":
    main()
