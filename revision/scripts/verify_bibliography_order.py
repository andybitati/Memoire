#!/usr/bin/env python3
"""Vérifie l'ordre bibliographique, quel que soit le répertoire courant."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


CITATION_RE = re.compile(r"\\citation\{([^}]*)\}")
INPUT_RE = re.compile(r"\\@input\{([^}]*)\}")
BIBITEM_RE = re.compile(r"\\bibitem(?:\[[^]]*\])?\{([^}]*)\}")
PROJECT_DIR = Path(__file__).resolve().parents[2] / "ARIEL_LOGMINER_MEMOIRE_FINAL"


def citation_order(aux_path: Path) -> list[str]:
    order: list[str] = []
    seen_keys: set[str] = set()
    seen_files: set[Path] = set()

    def visit(path: Path) -> None:
        resolved = path.resolve()
        if resolved in seen_files:
            return
        seen_files.add(resolved)
        text = path.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            citation = CITATION_RE.search(line)
            if citation:
                for key in citation.group(1).split(","):
                    key = key.strip()
                    if key and key != "*" and key not in seen_keys:
                        seen_keys.add(key)
                        order.append(key)
            included = INPUT_RE.search(line)
            if included:
                child = path.parent / included.group(1)
                if not child.exists():
                    raise FileNotFoundError(f"fichier auxiliaire inclus introuvable : {child}")
                visit(child)

    visit(aux_path)
    return order


def bibliography_order(bbl_path: Path) -> list[str]:
    text = bbl_path.read_text(encoding="utf-8", errors="replace")
    return BIBITEM_RE.findall(text)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--aux", type=Path, default=PROJECT_DIR / "build/main.aux")
    parser.add_argument("--bbl", type=Path, default=PROJECT_DIR / "build/main.bbl")
    args = parser.parse_args()

    citations = citation_order(args.aux)
    bibliography = bibliography_order(args.bbl)
    print(f"Premières citations : {len(citations)}")
    print(f"Entrées bibliographiques : {len(bibliography)}")
    print("Trois premières entrées : " + ", ".join(bibliography[:3]))

    if citations != bibliography:
        limit = max(len(citations), len(bibliography))
        for index in range(limit):
            cited = citations[index] if index < len(citations) else "<absent>"
            item = bibliography[index] if index < len(bibliography) else "<absent>"
            if cited != item:
                print(
                    f"Écart à la position {index + 1} : citation={cited}, bibitem={item}",
                    file=sys.stderr,
                )
                break
        return 1

    print("OK : l'ordre des bibitem est identique à l'ordre de première citation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
