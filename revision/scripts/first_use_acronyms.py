#!/usr/bin/env python3
"""Relève la première occurrence des acronymes par partie du mémoire."""

from __future__ import annotations

import argparse
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path


ROW_RE = re.compile(
    r"(?ms)^([A-Z][A-Za-z0-9-]*(?:--[A-Za-z0-9-]+)?)\s*&\s*(.*?)\s*\\\\$"
)
INCLUDE_RE = re.compile(r"\\include\{([^}]+)\}")
TEX_COMMAND_RE = re.compile(r"\\(?:textit|textbf|emph)\{([^{}]*)\}")

EXEMPTIONS = {
    "BGL": "nom propre de corpus",
    "CICIDS2017": "nom propre de jeu de données",
    "EF1--EF9": "identifiants internes",
    "HDFS": "nom propre de système et de corpus",
    "QR": "identifiant interne",
}

SUPPLEMENTAL_DEFINITIONS = {
    "CFP": ["Call for Proposals"],
    "FIPA": ["Foundation for Intelligent Physical Agents"],
}


@dataclass(frozen=True)
class SourcePart:
    label: str
    path: Path
    text: str
    start_line: int = 1


def flatten_tex(text: str) -> str:
    previous = None
    while previous != text:
        previous = text
        text = TEX_COMMAND_RE.sub(r"\1", text)
    text = re.sub(r"~|\\,|\\-", " ", text)
    text = re.sub(r"\\[A-Za-z@]+\*?(?:\[[^]]*\])?", " ", text)
    text = text.replace("{", " ").replace("}", " ")
    return re.sub(r"\s+", " ", text).strip()


def normalized(text: str) -> str:
    text = flatten_tex(text).casefold()
    text = "".join(
        char
        for char in unicodedata.normalize("NFKD", text)
        if not unicodedata.combining(char)
    )
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def definitions(acronyms_path: Path) -> dict[str, list[str]]:
    text = acronyms_path.read_text(encoding="utf-8")
    result: dict[str, list[str]] = {}
    for match in ROW_RE.finditer(text):
        key = match.group(1)
        if sum(character.isupper() for character in key) < 2 and not any(
            character.isdigit() for character in key
        ):
            continue
        raw = match.group(2)
        variants = [flatten_tex(part) for part in re.split(r"\s+--\s+|\.\s*$", raw)]
        comma_parts = [part for variant in list(variants) for part in variant.split(",", 1)]
        variants.extend(comma_parts)
        result[key] = [variant for variant in variants if normalized(variant)]
    result.update(SUPPLEMENTAL_DEFINITIONS)
    return result


def main_parts(main_path: Path) -> list[SourcePart]:
    text = main_path.read_text(encoding="utf-8")
    headings = list(
        re.finditer(r"\\chapter\*\{(Résumé|Abstract|Bokuse)\}", text)
    )
    parts: list[SourcePart] = []
    labels = {"Résumé": "Résumé FR", "Abstract": "Abstract EN", "Bokuse": "Bokuse"}
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else text.find("\\tableofcontents", heading.end())
        start_line = text.count("\n", 0, heading.start()) + 1
        parts.append(
            SourcePart(labels[heading.group(1)], main_path, text[heading.start():end], start_line)
        )
    return parts


def body_parts(main_path: Path, acronym_path: Path) -> list[SourcePart]:
    text = main_path.read_text(encoding="utf-8")
    result: list[SourcePart] = []
    for include in INCLUDE_RE.finditer(text):
        candidate = (main_path.parent / include.group(1)).with_suffix(".tex")
        if candidate.resolve() == acronym_path.resolve() or "frontmatter" in candidate.parts:
            continue
        if candidate.exists():
            result.append(SourcePart("Corps", candidate, candidate.read_text(encoding="utf-8")))
    return result


def acronym_pattern(acronym: str) -> re.Pattern[str]:
    literal = re.escape(acronym).replace(r"\-\-", r"(?:--|–)")
    return re.compile(rf"(?<![A-Za-z0-9]){literal}(?![A-Za-z0-9-])")


def is_developed(text: str, position: int, variants: list[str]) -> bool:
    def canonical(word: str) -> str:
        return word[:-1] if len(word) > 3 and word.endswith("s") else word

    window = {
        canonical(word)
        for word in normalized(text[max(0, position - 240): position + 320]).split()
    }
    for variant in variants:
        words = normalized(variant).split()
        significant = [canonical(word) for word in words if len(word) > 2]
        if significant and all(word in window for word in significant):
            return True
    return False


def first_in_scope(acronym: str, parts: list[SourcePart]) -> tuple[SourcePart, int, str] | None:
    pattern = acronym_pattern(acronym)
    for part in parts:
        match = pattern.search(part.text)
        if match:
            local_line = part.text.count("\n", 0, match.start()) + 1
            source_line = part.start_line + local_line - 1
            line = part.text.splitlines()[local_line - 1].strip()
            return part, source_line, line
    return None


def build_report(main_path: Path, acronym_path: Path) -> str:
    acronym_defs = definitions(acronym_path)
    summaries = main_parts(main_path)
    body = body_parts(main_path, acronym_path)
    scopes = [(part.label, [part]) for part in summaries] + [("Corps", body)]
    rows: list[str] = []
    missing = 0

    for scope_label, parts in scopes:
        for acronym, variants in acronym_defs.items():
            found = first_in_scope(acronym, parts)
            if not found:
                continue
            part, line_number, line = found
            if acronym in EXEMPTIONS:
                status = f"sans objet — {EXEMPTIONS[acronym]}"
            else:
                pattern = acronym_pattern(acronym)
                match = pattern.search(part.text)
                assert match is not None
                developed = is_developed(part.text, match.start(), variants)
                status = "oui" if developed else "NON"
                missing += int(not developed)
            shown_line = line.replace("|", r"\|").replace("`", "'")
            relative = part.path.as_posix()
            rows.append(
                f"| {scope_label} | {acronym} | `{relative}:{line_number}` | {status} | {shown_line} |"
            )

    header = [
        "# Premières occurrences des acronymes",
        "",
        "Ordre analysé : résumé français, abstract anglais, Bokuse, puis fichiers inclus dans `main.tex`. La colonne « Développement présent » est évaluée dans le voisinage immédiat de la première occurrence. Les noms propres de jeux de données et les identifiants internes explicitement exclus par T-02 sont signalés « sans objet ».",
        "",
        "| Partie | Sigle | Première occurrence | Développement présent | Ligne |",
        "|---|---|---|---|---|",
        *rows,
        "",
        f"**Premières occurrences non développées : {missing}.**",
        "",
    ]
    return "\n".join(header)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--main", type=Path, default=Path("ARIEL_LOGMINER_MEMOIRE_FINAL/main.tex")
    )
    parser.add_argument(
        "--acronyms",
        type=Path,
        default=Path("ARIEL_LOGMINER_MEMOIRE_FINAL/frontmatter/acronymes.tex"),
    )
    parser.add_argument(
        "--output", type=Path, default=Path("revision/acronyms_first_use.md")
    )
    args = parser.parse_args()
    report = build_report(args.main, args.acronyms)
    args.output.write_text(report, encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
