"""Compte, par fichier, les reformulations des constats clés du mémoire.

Usage (depuis la racine du dépôt) : python -I revision/scripts/count_claims.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "ARIEL_LOGMINER_MEMOIRE_FINAL"
FILES = {
    "résumés": "main.tex",
    "intro": "chapters/chapitre1_introduction.tex",
    "art": "chapters/chapitre2_etat_art.tex",
    "ch3-arch": "chapters/chapitre3_modele_propose.tex",
    "ch3-impl": "chapters/chapitre4_implementation.tex",
    "ch4-rés": "chapters/chapitre5_resultats.tex",
    "ch5-valid": "chapters/chapitre6_approfondissements_scientifiques.tex",
    "limites": "chapters/limites_consolidees.tex",
    "ch6-disc": "chapters/chapitre6_discussion.tex",
    "concl": "chapters/chapitre6_conclusion.tex",
    "annexes": "chapters/annexes.tex",
}
CLAIMS = {
    "idempotence → absence de doublon": r"magasin d'idempotence",
    "moindre chargé ≈ Contract Net": r"moindre charg",
    "mémoire / compteur simple": r"compteur (simple|de fiabilit|lissé)",
    "H4 réfutée (critère préenregistré)": r"crit[eè]re pr[ée]enregistr",
    "tout positif / systématiquement positive": r"(tout positif|syst[ée]matiquement positive)",
    "coût 2 % / 0,4 ms": r"(2~\\%|0\{,\}4~?ms|1\{,\}95)",
    "monolithe 55–72×": r"55 à 72",
    "deux VM / capacité 1,25": r"1\{?,\}?25",
    "flux 2–4 champs sur 7": r"deux à quatre",
    "corrélation synthétique / circuit fermé": r"(corpus synth[ée]tiques|circuit fermé)",
    "routage non tranché / sans routage": r"sans routage",
    "R1 rattachement partiel": r"rattachement",
    "HDFS bloc vs événement": r"niveau (du )?bloc",
    "BGL sévérité absente": r"s[ée]v[ée]rit[ée] absente",
    "port de destination CSE-CIC": r"port de destination",
}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    texts = {k: (BASE / v).read_text(encoding="utf-8") for k, v in FILES.items()}
    keys = list(FILES)
    print("constat".ljust(42) + "".join(k[:9].rjust(10) for k in keys) + "   total")
    for claim, pattern in CLAIMS.items():
        counts = [len(re.findall(pattern, texts[k], flags=re.I)) for k in keys]
        print(claim.ljust(42) + "".join(str(c).rjust(10) for c in counts) + f"{sum(counts):8d}")


if __name__ == "__main__":
    main()
