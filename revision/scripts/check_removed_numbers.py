"""Liste les nombres présents dans la version de référence et absents de la version courante.

Compare l'ensemble des valeurs numériques (formes LaTeX normalisées) de tous les
.tex du mémoire entre un commit de référence et l'arbre courant. Un nombre qui
disparaît doit correspondre à une suppression voulue (résumés condensés, détails
de vérification retirés) ; tout autre cas est à examiner.

Usage (depuis la racine du dépôt) :
    python -I revision/scripts/check_removed_numbers.py 3948922
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "ARIEL_LOGMINER_MEMOIRE_FINAL"
NUM = re.compile(r"\d+(?:\{,\}\d+|,\d+|\.\d+)?(?:\\,\d{3})*")


def normalise(token: str) -> str:
    return token.replace("{,}", ",").replace("\\,", "").replace(".", ",")


def numbers(text: str) -> set[str]:
    text = re.sub(r"\\(ref|label|cite|includegraphics|path|texttt)\{[^}]*\}", " ", text)
    return {normalise(t) for t in NUM.findall(text)}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ref = sys.argv[1]
    files = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, BASE],
                           capture_output=True, text=True, cwd=ROOT).stdout.split()
    files = [f for f in files if f.endswith(".tex")]
    old, new = set(), set()
    for f in files:
        old |= numbers(subprocess.run(["git", "show", f"{ref}:{f}"], capture_output=True,
                                      text=True, encoding="utf-8", cwd=ROOT).stdout)
        path = ROOT / f
        if path.exists():
            new |= numbers(path.read_text(encoding="utf-8"))
    missing = sorted(old - new, key=lambda s: (len(s), s))
    print(f"Nombres de la référence absents de la version courante : {len(missing)}")
    print(", ".join(missing))


if __name__ == "__main__":
    main()
