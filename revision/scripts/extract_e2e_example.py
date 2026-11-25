"""Extraction en lecture seule de l'exemple tracé de bout en bout (tâche T-10).

Aucune ré-exécution : le script lit les artefacts du run cité au § 4.10 du
mémoire et affiche, pour une unité, les deux conditions (H heuristique, M
modèle réel) et la séquence des messages Contract Net de chaque contrat.

Usage (depuis la racine du dépôt) :
    python -I revision/scripts/extract_e2e_example.py [source_id] [unit_index]
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = "multisource_cnp_model_inference_20260911T003432Z"
RAW = ROOT / "experiments" / "phase_final_scientific_consolidation" / "raw"
TRACE = RAW / f"{RUN}_unit_trace.csv"
MESSAGES = RAW / f"{RUN}_cnp_messages.jsonl"

FIELDS = (
    "condition", "task_id", "contract_id", "agent_id", "status", "parsed",
    "normalized", "routed", "route_family", "model_recommended", "model_loaded",
    "model_type", "inference_executed", "artifact_sha256", "prediction_type",
    "score", "is_anomaly", "fallback_used", "support_status", "heuristic_rule",
    "proposals", "refusals", "reassignments", "latency_sec", "error",
)


def main() -> None:
    source_id = sys.argv[1] if len(sys.argv) > 1 else "windows_event"
    unit_index = sys.argv[2] if len(sys.argv) > 2 else "151"
    with TRACE.open(encoding="utf-8-sig", newline="") as handle:
        rows = [r for r in csv.DictReader(handle)
                if r["source_id"] == source_id and r["unit_index"] == unit_index]
    print(f"run_id: {RUN}")
    print(f"trace: {TRACE.relative_to(ROOT)}")
    print(f"messages: {MESSAGES.relative_to(ROOT)}")
    print(f"unit: {source_id} #{unit_index} ; rows: {len(rows)}")
    contracts = {r["contract_id"]: r["condition"] for r in rows}
    for row in rows:
        print(f"\n=== condition {row['condition']}")
        for key in FIELDS:
            print(f"  {key}: {row.get(key, '')}")
        print("  normalized_fields_json:")
        for key, value in json.loads(row["normalized_fields_json"] or "{}").items():
            print(f"    {key}: {value!r}")

    sequences = {cid: [] for cid in contracts}
    raw_unit = {}
    with MESSAGES.open(encoding="utf-8") as handle:
        for line in handle:
            message = json.loads(line)
            payload = message.get("payload") or {}
            cid = payload.get("contract_id")
            if cid not in sequences:
                continue
            task = payload.get("task") or {}
            if task.get("payload", {}).get("raw_unit") is not None:
                raw_unit[cid] = task["payload"]["raw_unit"]
            entry = {"type": message.get("message_type"),
                     "from": message.get("source"), "to": message.get("target")}
            for key in ("utility", "components", "refusal_reason", "winner",
                        "outcome", "observed_utility", "idempotency_key"):
                if key in payload and payload[key] not in ("", {}, []):
                    entry[key] = payload[key]
            result = payload.get("result")
            if isinstance(result, dict):
                output = result.get("output") or {}
                entry["result"] = {k: output.get(k) for k in (
                    "route_family", "model", "is_anomaly", "anomaly_score",
                    "candidate_rule") if k in output}
            sequences[cid].append(entry)

    for cid, condition in contracts.items():
        print(f"\n=== messages, condition {condition}, contract {cid}: "
              f"{len(sequences[cid])}")
        for entry in sequences[cid]:
            print("  " + json.dumps(entry, ensure_ascii=False))
        if cid in raw_unit:
            print(f"  raw_unit (first 400 chars): {raw_unit[cid][:400]!r}")


if __name__ == "__main__":
    main()
