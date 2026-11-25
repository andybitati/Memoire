"""Contrôle de T-14 : longueur des réponses aux QR et réserves obligatoires.

Usage (depuis la racine du dépôt) : python -I revision/scripts/check_qr_answers.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEX = ROOT / "ARIEL_LOGMINER_MEMOIRE_FINAL" / "chapters" / "chapitre6_conclusion.tex"

RESERVES = [
    "sous la politique d'attribution d'origine",
    "la correction n'est pas confirmée selon la règle préenregistrée",
    "réfutée dans un seul processus",
    "sous un protocole conçu après lecture du premier",
    "non attribuable aux agents",
    "la comparaison avec la même chaîne sans routage n'a pas été exécutée",
    "réfutée sous son critère préenregistré",
    "non établie ailleurs",
    "il ne constitue pas une découverte",
]


def plain_words(text: str) -> int:
    text = re.sub(r"\\(ref|cite|label)\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    text = re.sub(r"[{}$~\\]", " ", text)
    return len(text.split())


def main() -> None:
    source = TEX.read_text(encoding="utf-8")
    block = source.split("\\begin{description}", 1)[1].split("\\end{description}", 1)[0]
    items = re.split(r"\\item\[\\textbf\{(QR\d)\.\}\]", block)[1:]
    for name, body in zip(items[0::2], items[1::2]):
        numbers = re.findall(r"\d+(?:\{,\}\d+)?", re.sub(r"\\(ref|cite)\{[^}]*\}|E-[A-Z0-9-]+|QR\d|H\d|R\d|CICIDS2017|CSE-CIC-IDS2018|F1", " ", body))
        print(f"{name}: {plain_words(body)} mots ; nombres : {numbers}")
    lowered = block.lower()
    for reserve in RESERVES:
        print(("OK      " if reserve.lower() in lowered else "ABSENT  ") + reserve)


if __name__ == "__main__":
    main()
