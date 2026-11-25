"""Contrôle de T-12 : longueur des résumés et réserves obligatoires.

Usage (depuis la racine du dépôt) : python -I revision/scripts/check_abstracts.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / "ARIEL_LOGMINER_MEMOIRE_FINAL" / "main.tex"

RESERVES = {
    "Résumé": [
        "réfutée sous son critère préenregistré",
        "n'est que partiel",
        "Aucun avantage mesuré n'est donc propre à l'organisation en agents",
        "magasin d'idempotence",
        "prototype de laboratoire",
        "analysée séparément",
        "scénarios synthétiques",
    ],
    "Abstract": [
        "refuted under its preregistered criterion",
        "only partial",
        "No measured advantage is therefore specific to the agent organization",
        "idempotency store",
        "laboratory prototype",
        "analyzed separately",
        "synthetic scenarios",
    ],
}


def section(source: str, title: str) -> str:
    start = source.index("\\chapter*{" + title + "}")
    body = source[start:].split("\\bigskip", 1)[0]
    return body.split("\n", 2)[2]


def words(text: str) -> int:
    text = re.sub(r"\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(\{\})?", " ", text)
    text = re.sub(r"[{}$~\\]", " ", text)
    return len(text.split())


def main() -> None:
    source = MAIN.read_text(encoding="utf-8")
    for title in ("Résumé", "Abstract", "Bokuse"):
        body = section(source, title)
        print(f"{title}: {words(body)} mots")
        for reserve in RESERVES.get(title, []):
            print(("  OK      " if reserve in body else "  ABSENT  ") + reserve)


if __name__ == "__main__":
    main()
