"""Cold Brew Concentrate Formula — recipe line, gate 1..180.

Drafting: roaster judge scores ratio precision, repeatability,
flavor balance, clear steps. Lead with grams + ratio (1:10),
then grind, steep time/temp, double strain, dilution, shelf
life — every number a home brewer can repeat exactly.
Dropped: bean origin advice (no room), bloom step (cold brew
does not bloom), sweetness notes (subjective, wastes chars).
Revision: shelf life added last — repeatability includes
knowing when the concentrate stops being trustworthy.
"""
import hashlib, os, sys

LINE = ("80g coarse coffee + 800ml cold water (1:10), stir, steep "
        "12h at room temp, strain twice; dilute 1:1 with water "
        "or milk over ice. Keeps 7 days chilled.")
LIMIT = 180

def audit(line):
    return {
        "one_line": "\n" not in line.strip(),
        "within_limit": 1 <= len(line) <= LIMIT,
        "ratio_given": "1:10" in line and "80g" in line,
        "steps_clear": all(s in line for s in
                           ("steep 12h", "strain twice", "dilute 1:1")),
    }

def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        digest = hashlib.sha256(LINE.encode()).hexdigest()
        print(f"selftest ok chars={len(LINE)} sha256={digest}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
