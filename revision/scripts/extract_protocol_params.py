"""Extraction en lecture seule des paramètres de protocole (tâche T-11a).

Affiche, pour chaque artefact de détection cité dans le mémoire, les clés de
premier niveau et les valeurs qui décrivent le protocole (effectifs, partitions,
seuils, graines, hyperparamètres). Aucune valeur n'est calculée ni modifiée.

Usage (depuis la racine du dépôt) :
    python -I revision/scripts/extract_protocol_params.py > revision/protocol_params_raw.txt
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JSON_FILES = [
    "experiments/phase_revision_20261105/E-CICIDS-HOLDOUT-FIX/run_metadata.json",
    "experiments/phase_revision_20261105/E-CICIDS-HOLDOUT-FIX/decision.json",
    "experiments/phase_revision_20261112/E-CICIDS-WTMC2021-HOLDOUT/run_metadata.json",
    "experiments/phase_revision_20261112/E-CICIDS-WTMC2021-HOLDOUT/decision.json",
    "experiments/phase_revision_20261104/agent_2_hdfs/agent2_hdfs_full_20261104T131314Z__result.json",
    "experiments/phase_dataset_strengthening/raw/ds_bgl_known_unknown_20260910T082706Z__bgl_known_unknown_result.json",
    "experiments/phase_revision_20261104/agent_4_csecic/agent4_csecic_shortcut_20261104T144738Z__result.json",
]
CSV_FILES = [
    "experiments/phase_dataset_strengthening/aggregated/cicids_protocol_comparison.csv",
    "experiments/phase_revision_20261105/E-CICIDS-HOLDOUT-FIX/sample_composition.csv",
    "experiments/phase_revision_20261112/E-CICIDS-WTMC2021-HOLDOUT/sample_composition.csv",
]
KEYWORDS = ("count", "size", "rows", "n_", "train", "valid", "test", "split",
            "partition", "seed", "threshold", "seuil", "param", "model",
            "prevalence", "positive", "label", "window", "drain", "fit",
            "select", "sample", "cap", "dataset", "unit", "protocol")


def walk(node, prefix="", depth=0):
    if depth > 4:
        return
    if isinstance(node, dict):
        for key, value in node.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if isinstance(value, (dict, list)):
                if any(k in str(key).lower() for k in KEYWORDS) or depth < 1:
                    text = json.dumps(value, ensure_ascii=False)
                    print(f"  {path} = {text[:400]}")
                walk(value, path, depth + 1)
            elif any(k in str(key).lower() for k in KEYWORDS):
                print(f"  {path} = {value!r}")
    elif isinstance(node, list) and node and isinstance(node[0], dict):
        walk(node[0], prefix + "[0]", depth + 1)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for rel in JSON_FILES:
        path = ROOT / rel
        print(f"\n### {rel}")
        if not path.exists():
            print("  source non retrouvée")
            continue
        walk(json.loads(path.read_text(encoding="utf-8-sig")))
    for rel in CSV_FILES:
        path = ROOT / rel
        print(f"\n### {rel}")
        if not path.exists():
            print("  source non retrouvée")
            continue
        with path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        print(f"  colonnes : {list(rows[0]) if rows else []} ; lignes : {len(rows)}")
        for row in rows[:12]:
            print("  " + json.dumps(row, ensure_ascii=False)[:300])


if __name__ == "__main__":
    main()
