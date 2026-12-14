"""Length-matched all-pass: the LAB all-pass rate when LAB checklists are cut to our checklist sizes (no model calls).

EVALUATION.md level 3 compares all-pass rates; Sirui She's decision on issue #77 (2026-12-13) is to read that bar on
this length-matched view, because a checklist a sixth as long is passed whole far more often at the same item rate.
It is the chance that a random subset of a graded LAB task's real verdicts, of one of our checklist sizes (all of
them if the task is shorter), passes whole, averaged over every LAB task and every one of our sizes. Computed exactly
(C(passed, k) / C(n, k)); the 38.9% in docs/research/lab_harness.md was a 20,000-draw estimate of the same number.

    .venv/bin/python scripts/length_matched_allpass.py [ours_v5]

Reads runs/lab_sample/summary.json and each LAB task's scores.json under runs/lab_root/results (tag s1).
"""

import argparse
import json
from math import comb
from pathlib import Path

MAIN = Path("/Users/shesirui/Projects/legal-task-generator")
ROOT, SUMMARY = MAIN / "runs/lab_root/results", MAIN / "runs/lab_sample/summary.json"


def length_matched(lab: list[list[bool]], sizes: list[int]) -> float:
    """Mean over LAB tasks and our sizes of P(a random k-subset of the task's verdicts all pass)."""
    def p(v: list[bool], k: int) -> float:
        k = min(k, len(v))
        return comb(sum(v), k) / comb(len(v), k)
    return sum(p(v, k) for v in lab for k in sizes) / (len(lab) * len(sizes))


assert length_matched([[True, True, False]], [1, 3]) == (2 / 3 + 0) / 2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ours", nargs="?", default="ours_v5")
    a = ap.parse_args()
    tasks = [t for t in json.loads(SUMMARY.read_text())["tasks"] if "n_criteria" in t]
    lab = [[c["verdict"] == "pass" for c in json.loads((ROOT / t["task"] / "qwen3-small-low/s1/scores.json").read_text())["criteria_results"]]
           for t in tasks if t["set"].startswith("lab")]
    ours = [t for t in tasks if t["set"] == a.ours]
    sizes = [t["n_criteria"] for t in ours]
    print(json.dumps({"lab_tasks": len(lab), "ours_tasks": len(ours), "ours_all_pass": sum(t["all_pass"] for t in ours) / len(ours),
                      "lab_all_pass_raw": sum(all(v) for v in lab) / len(lab),
                      "lab_all_pass_length_matched": length_matched(lab, sizes)}))


if __name__ == "__main__":
    main()
