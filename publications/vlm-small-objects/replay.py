"""Rescore Gemini 3.8 on LegendSpot and run the cost example. Python 3.10+, no network.
Pass a path to a trusted checkout of shijunzhe/vlm-small-objects at 342a187.
The program reads the saved answers. It never sends images to a model.
"""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean
import subprocess
import sys


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def map_points(rec):
    """Use the measured 0 to 1000 coordinate frame for both Gemini 3.8 conditions."""
    assert rec["status"] == "success"
    tile = "tile_size" in rec
    w, h = rec["tile_size" if tile else "sent_size"]
    for p in rec["shapes"]:
        x, y = float(p["cx"]) * w / 1000, float(p["cy"]) * h / 1000
        if not tile:
            yield x / rec["scale"], y / rec["scale"]
            continue
        left, top, right, bottom = rec["core_px"]
        if left <= x < right and top <= y < bottom:
            ox, oy = rec["origin_z0"]
            yield (ox + x / rec["up"]) / rec["z0"], (oy + y / rec["up"]) / rec["z0"]


def match(points, truth, radius):
    """Maximum cardinality matching. Reassign an earlier point when that frees a match."""
    edges = [[i for i, t in enumerate(truth) if math.dist(p, t) <= radius] for p in points]
    owner = {}

    def attach(k, visited):
        for i in edges[k]:
            if i in visited:
                continue
            visited.add(i)
            if i not in owner or attach(owner[i], visited):
                owner[i] = k
                return True
        return False

    for k in range(len(points)):
        attach(k, set())
    return owner


def rescore(repo):
    exp = repo / "experiments"
    whole = records(exp / "results_gen/A1_gem38_run0.jsonl")
    split = records(exp / "results_cs/redp/CS_gem38_run0.jsonl")
    assert len({row["did"] for row in whole}) == len(whole) == 34
    assert len({(r["did"], r["i"], r["j"]) for r in split}) == len(split) == 249
    assert {r["did"] for r in split} == {r["did"] for r in whole}
    released = json.loads((exp / "results_cs/cs_summary.json").read_text())["redp|gem38"]
    ref = {row["did"]: row for row in released["rows"]}
    rows = []
    for record in sorted(whole, key=lambda r: r["did"]):
        did = record["did"]
        ann = json.loads((repo / f"data/redp40/redp_x40/annotations/{did}.json").read_text())
        truth = ann["points"]
        radius = math.sqrt(math.prod(ann["template_size"])) / 2
        row = dict(drawing=did, targets=len(truth))
        tiles = [r for r in split if r["did"] == did]
        for key, name, calls in [("W", "whole", [record]), ("CS", "split", tiles)]:
            points = [p for call in calls for p in map_points(call)]
            matched = match(points, truth, radius)
            hits, n = len(matched), len(points)
            recall = hits / len(truth)
            f1 = 2 * hits / (n + len(truth))
            assert math.isclose(recall, ref[did][key][1]) and math.isclose(f1, ref[did][key][0])
            row.update({name + "_matched": hits, name + "_reported": n, name + "_unmatched": n - hits,
                        name + "_recall": recall, name + "_f1": f1,
                        name + "_count_error": abs(n - len(truth)),
                        name + "_input_tokens": sum(c["usage"]["input_tokens"] for c in calls)})
            if did == "d029":
                print(did, name, "points in source pixels", [(round(x, 3), round(y, 3)) for x, y in points])
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--csv", type=Path, help="Write a new file with per-drawing results.")
    args = parser.parse_args()
    rows = rescore(args.checkout)
    print("Gemini 3.8, 34 LegendSpot drawings, 34 whole images and 249 views")
    for condition in ("whole", "split"):
        for metric in ("recall", "f1", "count_error"):
            print(condition, "mean", metric, round(mean(r[condition+"_"+metric] for r in rows), 5))
    for metric in ("recall", "count_error"):
        delta = [r["split_"+metric] - r["whole_"+metric] for r in rows]
        print(metric, "higher, equal, lower:", sum(x > 0 for x in delta),
              sum(x == 0 for x in delta), sum(x < 0 for x in delta))
    higher = [r for r in rows if r["split_recall"] > r["whole_recall"]]
    print("Higher recall and larger absolute count error:",
          [r["drawing"] for r in higher if r["split_count_error"] > r["whole_count_error"]])
    print("Input token ratio:", round(sum(r["split_input_tokens"] for r in rows) /
                                      sum(r["whole_input_tokens"] for r in rows), 4))
    for scale in ("1.48", "1.49", "1.50"):
        cmd = [sys.executable, "-B", str(args.checkout / "tools/safe_tiles.py"), "plan",
               "--image-size", "9000", "6000", "--target", "30", "30",
               "--interface", "res", "--token", "32", "--budget", "8192", "--s-star", scale]
        plan = json.loads(subprocess.check_output(cmd))
        print(scale, "views", plan["n_views"], "image tokens", plan["tokens"])
    if args.csv:
        with args.csv.open("x", newline="", encoding="utf8") as out:
            writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
