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
    """Change one outcome at a time, with every other choice held fixed."""
    returns = {r["id"] for r in rows if r["task"] == "Return"}
    events = {r["id"] for r in rows if r["task"] == "Event"}
    verify("Partial revisit", [r["id"] for r in rows
           if r["task"] == "Return" and "partial revisit" in r["A5"].lower()], ["25"])
    verify("Selected event", sorted(events), ["43"])
    routes = returns - {"25"}
    verify("Return paths", sorted(routes), ["10", "13", "16", "18", "23", "28", "30", "31"])
    y = {r["id"] for r in rows if r["C"] == "Y"}
    n = {r["id"] for r in rows if r["C"] == "N"}
    for label, ret, evt, expected in [
        ("Selected", returns, events, (5, 4, 9, 1, 1)),
        ("Require a return path", routes, events, (4, 4, 8, 1, 1)),
        ("ID 43 first-return background PSNR", returns | {"43"}, events - {"43"},
         (6, 4, 10, 0, 0)),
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
        ("Without 26 and 27", [r for r in rows if r["id"] not in {"26", "27"}], (44, 11, 5, 1, 3)),
        ("Without 43", [r for r in rows if r["id"] != "43"], (45, 12, 5, 0, 3)),
        ("Original tiers 1 and 2", [r for r in rows if r["tier"] != "3"], (35, 6, 2, 1, 0)),
    ]:
        y = [r for r in selected if r["C"] == "Y"]
        verify(title + " (n, Y, Return in Y, Event in Y, Y in original Without)",
               (len(selected), len(y), sum(r["task"] == "Return" for r in y),
                sum(r["task"] == "Event" for r in y), sum(r["group"] == "Without" for r in y)), expected)


def design_counts(rows):
    """Keep all IDs and outcomes fixed. Vary only the two Y contributions."""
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
    print("Entries, designs counted in Y, View in Y, Return in Y, Event in Y")
    for withheld, expected in [
        ((), (46, 13, 3, 5, 1)), (("26",), (46, 12, 2, 5, 1)),
        (("27",), (46, 12, 2, 5, 1)), (("26", "27"), (46, 11, 1, 5, 1)),
    ]:
        tasks = Counter(t for i, t in selected.items() if i not in withheld)
        label = "Withhold Y at " + " and ".join(withheld) if withheld else "Table 6"
        verify(label, (len(rows), sum(tasks.values()), tasks["View"], tasks["Return"],
                       tasks["Event"]), expected)


def recoding_check(rows):
    """Recount the saved machine readings. This does not generate new ratings."""
    check_rows = read("recoding.csv")
    if [(a["id"], a["method"], a["matrix_C"]) for a in check_rows] != [
        (a["id"], a["method"], a["C"]) for a in rows
    ]:
        raise ValueError("Check the join to the frozen design matrix")
    print("Two same-model readings of the design sources, with outcomes held fixed")
    matrix_y = {r["id"] for r in rows if r["C"] == "Y"}
    tasks = {r["id"]: r["task"] for r in rows}
    for k, expected in [("A", (11, 8, 2, 25, 0)), ("B", (11, 7, 3, 25, 0))]:
        if sorted(int(r["position_" + k]) for r in check_rows) != list(range(1,47)):
            raise ValueError("Invalid presentation order in " + k)
        for r in check_rows:
            if r["alternative_" + k] not in ("-", "Y", "P", "V", "N", "U"):
                raise ValueError("Invalid alternative at " + r["id"])
            if not r["source_" + k].startswith("https://") or not r["reason_" + k]:
                raise ValueError("Missing evidence at " + r["id"])
        counts = Counter(r["code_" + k] for r in check_rows)
        verify(k + " (Y, P, V, N, U)", tuple(counts[v] for v in "YPVNU"), expected)
        y = {r["id"] for r in check_rows if r["code_" + k] == "Y"}
        verify(k + " IDs no longer Y", sorted(matrix_y - y), ["26", "27"])
        verify(k + " new Y IDs", sorted(y - matrix_y), [])
        verify(k + " (denominator, Y, Return in Y, Event in Y)",
               (len(rows), len(y), sum(tasks[i] == "Return" for i in y),
                sum(tasks[i] == "Event" for i in y)), (46, 11, 5, 1))
    verify("Different primary codes in A and B",
           [r["id"] for r in check_rows if r["code_A"] != r["code_B"]], ["21", "33"])
    verify("Different primary codes across matrix, A or B",
           [r["id"] for r in check_rows if len({r["code_A"], r["code_B"], r["matrix_C"]}) > 1],
           ["21", "26", "27", "33"])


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
    design_counts(rows)
    print("Exploratory AI outputs for column C only")
    recoding_check(rows)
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
    verify("Context studies", len(read("context.csv")), 7)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design-only", action="store_true",
                        help="Use only records.csv to reproduce the design count and two-case analysis.")
    if parser.parse_args().design_only:
        design_counts(read("records.csv"))
    else:
        check()
