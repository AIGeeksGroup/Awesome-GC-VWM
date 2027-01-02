"""Recount retained records and check the sensitivity analyses. Python 3.8+."""
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path


def read(filename):
    with Path(__file__).with_name(filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify(label, value, expected):
    if value != expected:
        raise ValueError(f"{label}: got {value}, expected {expected}")
    print(f"{label}: {value}")


def breakdown(records, reference):
    for key, target in reference.items():
        verify(key, dict(Counter(row[key] for row in records)), target)
    codes = Counter(row["diagnostic"] for row in records)
    families = {k.split("-")[0] if k.startswith("Train-") else k for k in codes}
    return (len(records), len(codes), len(families), sum(n == 1 for n in codes.values()))


def test_choices(rows):
    """Vary one endpoint or its source, keeping the 46 designs fixed."""
    returns = {r["id"] for r in rows if r["task"] == "Return"}
    events = {r["id"] for r in rows if r["task"] == "Event"}
    verify("Partial revisit", [r["id"] for r in rows
           if r["task"] == "Return" and "partial revisit" in r["A5"].lower()], ["25"])
    verify("Selected event", sorted(events), ["43"])
    routes = returns - {"25"}
    verify("Return paths", sorted(routes), ["10", "13", "16", "18", "23", "28", "30", "31"])
    y = {r["id"] for r in rows if r["C"] == "Y"}
    n = {r["id"] for r in rows if r["C"] == "N"}
    spatia = next(r for r in rows if r["id"] == "31")
    verify("Spatia primary result", (spatia["metric"], spatia["task"], spatia["value"]),
           ("LPIPS-C", "Return", "0.259"))
    # Table 11, LiveWorld's Spatia implementation, second same-pose return.
    # https://arxiv.org/html/2603.07145v2#S4.T1 reports VQA-Acc of 14.655%.
    # Only the task assignment changes. Both event results then share a source.
    for label, ret, evt, expected in [
        ("Selected", returns, events, (5, 4, 9, 1, 1)),
        ("Require a return path", routes, events, (4, 4, 8, 1, 1)),
        ("ID 43 first-return background PSNR", returns | {"43"}, events - {"43"},
         (6, 4, 10, 0, 0)),
        ("ID 31 external event result", returns - {"31"}, events | {"31"},
         (4, 4, 8, 2, 2)),
    ]:
        verify(label + " (Return in Y, N, all and Event in Y, all)",
               (len(ret & y), len(ret & n), len(ret), len(evt & y), len(evt)), expected)

    historical = {r["id"] for r in rows if r["group"] == "With"}
    broad = {r["id"] for r in rows if r["C"] in {"Y", "P", "V"}}
    verify("WVD and NeoVerse selected uses",
           [(r["id"], r["C"]) for r in rows if r["id"] in {"33", "40"}],
           [("33", "V"), ("40", "P")])
    for label, group, expected in [
        ("Retained reads", y, (13, 10, 3, 11, 5)),
        ("Count progressive uses of IDs 33 and 40", y | {"33", "40"}, (15, 12, 3, 9, 5)),
        ("Count all proxies and the optional read", broad, (21, 15, 6, 6, 5)),
    ]:
        verify(label + " (total, shared, added, removed, selected returns)",
               (len(group), len(group & historical), len(group - historical),
                len(historical - group), len(group & returns)), expected)
    verify("Added in broad group", sorted(broad - historical), ["08", "09", "11", "12", "18", "25"])
    verify("Removed in broad group", sorted(historical - broad), ["29", "32", "34", "35", "38", "42"])


def check_versions(rows):
    """Check the transcribed name crosswalk without downloading either list."""
    web = [r for r in rows if r["web_row"]]
    verify("Citation keys", len({r["citation_key"] for r in rows if r["citation_key"]}), 46)
    verify("Archived row numbers complete", sorted(r["web_row"] for r in web) ==
           [f"{i:02d}" for i in range(1, 45)], True)
    verify("Survey table only", [r["id"] for r in rows if not r["web_row"]], ["20", "21"])
    verify("Web and survey groups differ", [(r["id"], r["web_row"], r["web_group"], r["group"])
           for r in web if r["web_group"] != r["group"]],
           [("18", "42", "With", "Without"), ("22", "38", "With", "Without"),
            ("24", "39", "With", "Without")])
    aliases = {"Geo. Forcing": "Geometry Forcing", "Mem. Forcing": "Memory Forcing",
               "Context as Mem.": "Context as Memory"}

    def key(name):
        return "".join(c for c in aliases.get(name, name).lower() if c.isalnum())

    for r in rows:
        if not r["original_venue"] or (r["web_row"] and
                (key(r["method"]) != key(r["web_name"]) or r["web_group"] not in {"With", "Without"})):
            raise ValueError("Check archived metadata for " + r["id"])
        if not r["web_row"] and (r["web_group"] or r["web_name"]):
            raise ValueError("Unexpected archived fields for " + r["id"])
    all_codes = {r["diagnostic"] for r in rows}
    for label, chosen, expected in [
        ("Shared names", web, ["Train-Rew"]),
        ("Omit three hybrids", [r for r in rows if r["id"] not in {"18", "21", "46"}],
         ["Hyb. Patch", "Train-Rew"]),
    ]:
        verify(label + " (lost primary rows)", sorted(all_codes - {r["diagnostic"] for r in chosen}),
               expected)


def check_sources(rows):
    for row in rows:
        version = row["version"].replace("/abs/", "/html/")
        for key in ("design_source", "test_source"):
            link, _, anchor = row[key].partition("#")
            if link != version or not anchor:
                raise ValueError(f"Check {key} for {row['id']}")
        if not row["rationale"] or not row["protocol"] or not row["metric"]:
            raise ValueError(f"Incomplete evidence for {row['id']}")
        float(row["value"])
    print("Design and outcome links refer to the same version for all 46 records.")
    for title, selected, expected in [
        ("Full set", rows, (46, 13, 5, 1, 3)),
        ("Shared 44 names", [r for r in rows if r["web_row"]], (44, 13, 5, 1, 3)),
        ("Without 18, 21 and 46", [r for r in rows if r["id"] not in {"18", "21", "46"}],
         (43, 11, 4, 1, 2)),
        ("Original tier 1", [r for r in rows if r["tier"] == "1"], (27, 4, 2, 0, 0)),
        ("Original tier 2", [r for r in rows if r["tier"] == "2"], (8, 2, 0, 1, 0)),
        ("Original tier 3", [r for r in rows if r["tier"] == "3"], (11, 7, 3, 0, 3)),
        ("Original tiers 1 and 2", [r for r in rows if r["tier"] != "3"], (35, 6, 2, 1, 0)),
    ]:
        y = [r for r in selected if r["C"] == "Y"]
        verify(title + " (n, Y, Return in Y, Event in Y, Y in original Without)",
               (len(selected), len(y), sum(r["task"] == "Return" for r in y),
                sum(r["task"] == "Event" for r in y), sum(r["group"] == "Without" for r in y)), expected)


def design_counts(rows):
    """Count the selected outcomes of all Y designs by historical tier."""
    if [r["id"] for r in rows] != [f"{i:02d}" for i in range(1, 47)]:
        raise ValueError("Expected the 46 ordered inventory IDs")
    selected = {r["id"]: r["task"] for r in rows if r["C"] == "Y"}
    verify("Designs in Y", sorted(selected), [
        "11", "18", "25", "26", "27", "28", "30", "31", "37", "43", "44", "45", "46"])
    verify("View IDs", sorted(i for i, task in selected.items() if task == "View"),
           ["26", "27", "45"])
    verify("Return IDs", sorted(i for i, task in selected.items() if task == "Return"),
           ["18", "25", "28", "30", "31"])
    verify("Event IDs", sorted(i for i, task in selected.items() if task == "Event"), ["43"])
    fields = ("Return", "View", "Memory", "Quality", "Event")
    print("ReadCounts: entries, Y, " + ", ".join(fields))
    for label, tiers, expected in [
        ("All tiers", "123", (46, 13, 5, 3, 2, 2, 1)),
        ("Tier 1", "1", (27, 4, 2, 2, 0, 0, 0)),
        ("Tier 2", "2", (8, 2, 0, 0, 0, 1, 1)),
        ("Tier 3", "3", (11, 7, 3, 1, 2, 1, 0)),
        ("Tiers 1 and 2", "12", (35, 6, 2, 2, 0, 1, 1)),
    ]:
        subset = [r for r in rows if r["tier"] in set(tiers)]
        tasks = Counter(r["task"] for r in subset if r["C"] == "Y")
        verify(label, (len(subset), sum(tasks.values()), *(tasks[k] for k in fields)), expected)


def liveworld_contrast(rows):
    """Duan et al., arXiv:2603.07145v2, Table 3, same pose, second return."""
    record = next(r for r in rows if r["id"] == "43")
    verify("LiveWorld outcome", (record["metric"], record["protocol"]),
           ("VQA-Acc", "LiveBench, same pose R2"))
    # Table 3 rows w/o Event Evo. and Full. Table 1 repeats the Full row
    # for these two measurements. Exclude the conflicting PSNR cell.
    vqa_off, vqa_full = Decimal("13.985"), Decimal("54.620")
    lpips_off, lpips_full = Decimal("0.315"), Decimal("0.330")
    verify("Full model, event accuracy (%)", Decimal(record["value"]), vqa_full)
    verify("Event accuracy, full minus off (percentage points)",
           vqa_full - vqa_off, Decimal("40.635"))
    verify("Background LPIPS, full minus off (lower is better)",
           lpips_full - lpips_off, Decimal("0.015"))


def penalty_sensitivity():
    """ViCoDR, arXiv 2511.18991v2, Table 4 and Appendix B.3, DL3DV."""
    # Equal sequence weights. The underlying reconstructions stay fixed.
    p0 = Decimal("4.3")
    delta = Decimal("2.023") - Decimal("2.119")
    failure_delta = (1 - Decimal("0.691")) - (1 - Decimal("0.634"))
    verify("Rotation difference at p = 4.3", delta, Decimal("-0.096"))
    verify("Rotation difference at p = 2", delta + failure_delta * (2 - p0), Decimal("0.0351"))
    verify("Approximate break-even penalty", round(p0 - delta / failure_delta, 2), Decimal("2.62"))
    # Table A6 keeps only clips reconstructed by all compared methods.
    verify("Difference on common successes", Decimal("0.773") - Decimal("0.725"), Decimal("0.048"))


def derive_read(carrier, reach, mode):
    """Map the recorded mechanism to C without using C, a score or a model vote."""
    spatial = {"points", "depth", "index", "voxels", "Gaussians"}
    if carrier not in spatial | {"tokens", "RGB", "camera", "reference"}:
        raise ValueError("Unknown carrier " + carrier)
    if reach not in {"training", "output", "query", "clip", "later"}:
        raise ValueError("Unknown reach " + reach)
    if mode not in {"named", "optional"}:
        raise ValueError("Unknown mode " + mode)
    if mode == "optional" and (reach != "later" or carrier not in spatial):
        raise ValueError("Optional here means an extension with a later spatial read")
    if carrier in spatial:
        if reach == "later":
            return "V" if mode == "optional" else "Y"
        if reach == "clip":
            return "P"
    return "N"


def check_decisions(rows):
    """Check the retrospective application of the rule, conditional on its inputs."""
    traces = read("decisions.csv")
    expected_ids = [f"{i:02d}" for i in range(1, 47)]
    if [r["id"] for r in traces] != expected_ids or [r["id"] for r in rows] != expected_ids:
        raise ValueError("Expected IDs 01 through 46 in both files")
    codes = []
    for d, r in zip(traces, rows):
        i = d["id"]
        if d["method"] != r["method"] or d["source"] != r["design_source"]:
            raise ValueError(f"Method or design link mismatch for ID {i}")
        if any(not d[k].strip() for k in ("procedure", "retained", "read")):
            raise ValueError(f"Missing decision evidence for ID {i}")
        code = derive_read(d["carrier"], d["reach"], d["mode"])
        if code != d["rule"] or code != r["C"]:
            raise ValueError(f"Rule yields {code} for ID {i}, check both recorded labels")
        codes.append(code)
    verify("IDs with alternative readings in the two exploratory passes",
           [d["id"] for d in traces if d["alternative"]], ["21", "26", "27", "33"])
    verify("Codes derived from recorded inputs", dict(Counter(codes)),
           {"Y": 13, "N": 25, "P": 7, "V": 1})


def check_switches(rows):
    """Toggle each entry's membership once. Keep the selected tests fixed."""
    def count(group):
        return (len(group), sum(r['task'] == 'Return' for r in group),
                sum(r['task'] == 'Event' for r in group))
    groups = [count([x for x in rows if (x["C"] == "Y") != (x["id"] == r["id"])])
              for r in rows]
    verify("One switch per method", len(groups), 46)
    verify("Ranges after one switch (size, return, event)",
           [(min(x), max(x)) for x in zip(*groups)], [(12, 14), (4, 6), (0, 1)])
    verify("Cases where Y has more return than event tests",
           sum(ret > evt for _, ret, evt in groups), 46)
    verify("Selected event outcomes across all entries", count(rows)[2], 1)


def check_prefixes(rows):
    """A descriptive calculation on the six rows of LIVE, Table 1, RealEstate10K."""
    data = read("prefixes.csv")
    order = ["CameraCtrl", "DFoT", "GF", "NFD-TF", "NFD-DF", "LIVE"]
    verify("All reported rows, in source order", [r["method"] for r in data], order)
    verify("Inventory IDs", [r["inventory_id"] for r in data], ["04", "", "10", "", "", "19"])
    verify("Same source table", {r["source"] for r in data},
           {"https://arxiv.org/html/2602.03747v1#S4.T1"})
    lengths = (64, 128, 200)
    scores = [tuple(Decimal(r["lpips" + str(h)]) for h in lengths) for r in data]
    verify("LIVE value at 200 frames", scores[-1][-1], Decimal(rows[18]["value"]))
    cutoffs = sorted({x for row in scores for x in row})
    verify("Distinct observed LPIPS cutoffs", len(cutoffs), 18)
    def last(seq, cut):
        result = None
        for length, x in zip(lengths, seq):
            if x > cut:
                break
            result = length
        return result
    sweep = {c: [last(row, c) for row in scores] for c in cutoffs}
    first = max(row[0] for row in scores)
    verify("Tightest ceiling reached by all at 64", first, Decimal("0.3829"))
    verify("Last passing prefixes there", sweep[first], [64, 64, 64, 64, 64, 128])
    verify("Last passing prefixes at 0.4190", sweep[Decimal("0.4190")],
           [64, 64, 128, 64, 128, 200])
    for index, interval in [(1, ("0.3298", "0.3922")), (2, ("0.4163", "0.4956"))]:
        boundaries = [max(row[:index+1]) for row in scores]
        verify(f"Only LIVE through {lengths[index]} frames [lower, upper)",
               (boundaries[-1], min(boundaries[:-1])), tuple(map(Decimal, interval)))
    print("LPIPS ceiling and longest passing prefix by method (frames, '-' below 64)")
    for c, values in sweep.items():
        print(c, *(value if value is not None else "-" for value in values))


def check_dates(rows):
    from datetime import date
    cutoff = date(2026, 4, 30)
    for r in rows:
        first, used = (date.fromisoformat(r[k]) for k in ("v1_date", "version_date"))
        if not (first <= cutoff and first <= used <= date(2026, 12, 31)):
            raise ValueError("Check the version dates for " + r["id"])
    verify("Unique retained keys", len({r["citation_key"] for r in rows}), 46)
    verify("Unique arXiv IDs", len({r["version"].split("/")[-1].split("v")[0] for r in rows}), 46)
    later = [r["id"] for r in rows if date.fromisoformat(r["version_date"]) > cutoff]
    verify("Version used dates after April", later, ["09", "10", "15", "18", "20", "21", "23", "44"])
    early = [r for r in rows if r["id"] not in later]
    y = [r for r in early if r["C"] == "Y"]
    verify("Through April by version used (entries, Y, return in Y, event in Y)",
           (len(early), len(y), sum(r["task"] == "Return" for r in y),
            sum(r["task"] == "Event" for r in y)), (38, 11, 4, 1))


def check():
    rows = read("records.csv")
    if [r["id"] for r in rows] != [f"{i:02d}" for i in range(1, 47)]:
        raise ValueError("Expected IDs 01 through 46 in order")
    if any(not r["A" + str(i)] for r in rows for i in range(1, 6)):
        raise ValueError("Missing design or evidence field")
    keep = [r for r in rows if r["tier"] in {"1", "2"}]
    print("All records")
    summary = breakdown(rows, {
        "group": {"Without": 25, "With": 21},
        "tier": {"1": 27, "2": 8, "3": 11},
        "C": {"Y": 13, "N": 25, "P": 7, "V": 1},
        "task": {"Pose": 11, "View": 7, "Return": 9, "Memory": 4,
                 "Quality": 9, "Geometry": 4, "Motion": 1, "Event": 1}})
    label = "Records, diagnostic rows, families, singletons"
    verify(label, summary, (46, 15, 12, 4))
    verify("Group among Y", dict(Counter(r["group"] for r in rows if r["C"] == "Y")),
           {"With": 10, "Without": 3})
    print("Original tiers 1 and 2")
    summary = breakdown(keep, {
        "group": {"Without": 18, "With": 17},
        "C": {"Y": 6, "N": 21, "P": 7, "V": 1}})
    verify(label, summary, (35, 12, 10, 3))
    for data, expected in [(rows, (5, 4)), (keep, (2, 2))]:
        returns = Counter(r["C"] for r in data if r["task"] == "Return")
        verify(f"Return fidelity tests among {len(data)} records", dict(returns),
               dict(zip(("Y", "N"), expected)))
        verify("Hidden event with a spatial read",
               sum(r["task"] == "Event" and r["C"] == "Y" for r in data), 1)
    print("Sensitivity to the chosen outcome and definition of a read")
    test_choices(rows)
    check_versions(rows)
    check_sources(rows)
    check_decisions(rows)
    check_dates(rows)
    check_switches(rows)
    check_prefixes(rows)
    design_counts(rows)
    liveworld_contrast(rows)
    print("Sensitivity to the price of failed pose recovery")
    penalty_sensitivity()
    print("Systems evidence")
    systems = read("systems.csv")
    verify("Aligned method IDs", [(r["id"], r["method"]) for r in systems] ==
           [(r["id"], r["method"]) for r in rows], True)
    verify("Timed operations", sum(r["time"] != "NR" for r in systems), 34)
    verify("ID 08 external KITTI inference", systems[7]["time"], "9.8 s, KITTI (ext.)")
    verify("ID 13 context length in the speed test", systems[12]["operation"], "20 context frames")
    verify("Memory", dict(Counter(r["memory_class"] for r in systems)),
           {"Use or peak": 15, "Capacity": 2, "NR": 29})
    verify("Training or fitting information",
           sum(r["training"] not in ("", "NR", "N/A") for r in systems), 46)
    verify("Outputs or settings", dict(Counter(r["span"] if r["span"] in ("NR", "N/A")
                                 else "reported" for r in systems)),
           {"reported": 45, "N/A": 1})
    verify("Additional external measurements",
           [r["id"] for r in read("external_costs.csv")], ["07", "08", "15", "28", "31", "36", "43"])
    # Di et al., arXiv:2612.45392v1, p. 22, Appendix E.1.
    camera = read("external_costs.csv")[-1]
    verify("Camera-only check for LiveWorld", camera["id"] == "43"
           and f"{160 - 35}/160" in camera["other_settings"], True)
    verify("Context studies", len(read("context.csv")), 7)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design-only", action="store_true",
                        help="Use only records.csv to reproduce the design counts by task and original tier.")
    if parser.parse_args().design_only:
        design_counts(read("records.csv"))
    else:
        check()
