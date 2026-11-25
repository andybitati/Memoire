"""Repère les phrases très proches répétées entre fichiers du mémoire.

Mesure : similarité de Jaccard sur les trigrammes de mots, après retrait des
commandes LaTeX. Sortie : paires au-dessus du seuil, triées par similarité,
et un total par couple de fichiers.

Usage (depuis la racine du dépôt) :
    python -I revision/scripts/find_repetitions.py [seuil] > revision/repetitions.txt
"""
import itertools
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "ARIEL_LOGMINER_MEMOIRE_FINAL"
FILES = ["main.tex"] + [f"chapters/{n}.tex" for n in (
    "chapitre1_introduction", "chapitre2_etat_art", "chapitre3_modele_propose",
    "chapitre4_implementation", "chapitre5_resultats",
    "chapitre6_approfondissements_scientifiques", "limites_consolidees",
    "chapitre6_discussion", "chapitre6_conclusion", "annexes")]


def clean(text: str) -> str:
    text = re.sub(r"(?m)%.*$", " ", text)
    text = re.sub(r"\\(ref|cite|label|includegraphics)\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    text = re.sub(r"[{}$~\\&]", " ", text)
    return re.sub(r"\s+", " ", text)


def sentences(path: Path):
    body = clean(path.read_text(encoding="utf-8"))
    for s in re.split(r"(?<=[.;:])\s+", body):
        words = re.findall(r"\w+", s.lower())
        if len(words) >= 12:
            yield s.strip(), set(zip(words, words[1:], words[2:]))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    threshold = float(sys.argv[1]) if len(sys.argv) > 1 else 0.35
    corpus = []
    for name in FILES:
        path = BASE / name
        if path.exists():
            corpus += [(name, s, g) for s, g in sentences(path)]
    pairs = []
    for (f1, s1, g1), (f2, s2, g2) in itertools.combinations(corpus, 2):
        if f1 == f2 or not g1 or not g2:
            continue
        sim = len(g1 & g2) / len(g1 | g2)
        if sim >= threshold:
            pairs.append((sim, f1, s1, f2, s2))
    pairs.sort(reverse=True)
    counts = Counter((p[1], p[3]) for p in pairs)
    print(f"Paires au-dessus de {threshold} : {len(pairs)}")
    for (a, b), n in counts.most_common():
        print(f"  {n:3d}  {a}  <->  {b}")
    for sim, f1, s1, f2, s2 in pairs:
        print(f"\n[{sim:.2f}] {f1}\n   {s1[:300]}\n   {f2}\n   {s2[:300]}")


if __name__ == "__main__":
    main()
