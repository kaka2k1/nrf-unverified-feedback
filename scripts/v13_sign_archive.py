"""Record Stack-Cal contrasts from historical CI files in publication subtraction order."""
import csv
from pathlib import Path

ROOT = Path("results")
STACK = "vms_stack_cal"


def main():
    files = set(ROOT.glob("contrast_ci_*.csv")) | set(ROOT.glob("ctrl[23]_contrast*.csv"))
    files |= set(ROOT.glob("vms[45]_*/pooled.csv")) | set(ROOT.glob("abl_*/pooled.csv"))
    files |= {ROOT / f"ctrl4_{part}.csv" for part in ["primary", "secondary"]}
    rows = []
    for path in sorted(files):
        with path.open() as handle:
            for row in csv.DictReader(handle):
                a, b = row.get("a", row.get("rule")), row.get("b", row.get("ref"))
                if STACK not in (a, b):
                    continue
                delta, lo, hi = (float(row[key]) for key in ["delta", "lo", "hi"])
                if b == STACK:
                    a, b = b, a
                    delta, lo, hi = -delta, -hi, -lo
                assert lo <= hi
                rows.append(dict(source=str(path), testbed=row.get("testbed", row.get("K", "")),
                                 group=row.get("group", ""), by=row.get("by", ""), a=a, b=b,
                                 delta=delta, lo=lo, hi=hi))
    out = ROOT / "v13_contrasts"
    out.mkdir(exist_ok=True)
    with (out / "contrasts.csv").open("w") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
