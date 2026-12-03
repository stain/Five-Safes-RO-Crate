"""Score the agent's screening decisions against the SYNERGY reference labels.

Usage: python benchmark_eval_runner.py gold_standard_queries.jsonl predictions/

predictions/<query_id>.csv has the columns openalex_id, score (higher = more likely to be included)
and decision (include or exclude), as written by the agent.
"""
import csv
import io
import json
import sys
import urllib.request


def load_labels(url):
    with urllib.request.urlopen(url) as response:
        rows = csv.DictReader(io.StringIO(response.read().decode()))
        return {row["openalex_id"]: row["label_included"] == "1" for row in rows}


def score(labels, predictions):
    included = {k for k, v in labels.items() if v}
    chosen = {p["openalex_id"] for p in predictions if p["decision"] == "include"}
    recall = len(included & chosen) / len(included)
    precision = len(included & chosen) / len(chosen) if chosen else 0.0
    ranked = sorted(predictions, key=lambda p: float(p["score"]), reverse=True)
    found, needed = 0, 0.95 * len(included)
    for read, p in enumerate(ranked, start=1):
        found += p["openalex_id"] in included
        if found >= needed:
            break
    wss_at_95 = (len(labels) - read) / len(labels) - 0.05
    return {"recall": recall, "precision": precision, "wss_at_95": wss_at_95}


def main(queries_file, predictions_dir):
    results = []
    with open(queries_file) as f:
        for line in f:
            query = json.loads(line)
            with open(f"{predictions_dir}/{query['query_id']}.csv") as p:
                predictions = list(csv.DictReader(p))
            results.append({"query_id": query["query_id"], **score(load_labels(query["labels"]), predictions)})
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main(*sys.argv[1:3])
