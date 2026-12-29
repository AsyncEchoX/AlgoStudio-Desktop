"""Select isolated Windows checks for owner pushes. No build or release privileges."""
import json
import os
from pathlib import Path
import re


DELTA = ("exercises", "python-lab", "java", "cpp", "python", "native")
DESKTOP = ("extra", "teaching", "rank", "upgrade", "installer", "samples-java", "samples-cpp", "samples-python",
           "switches", "system-switches", "controls", "system-controls", "live", "study", "listings", "viewport")


def plan(subject, limit):
    """Only fixed names and validated decimal intervals can enter the workflow matrix."""
    ranges = re.findall(r"\[audit:([1-9][0-9]{0,3})-([1-9][0-9]{0,3})\]", subject)
    if subject.count("[audit:") != len(ranges) or len(ranges) > 1:
        raise ValueError("Use one [audit:first-last] interval")
    handoff = "[handoff]" in subject
    if handoff and ranges:
        raise ValueError("Choose the original handoff or an incremental audit")
    interval = ""
    if ranges:
        first, last = map(int, ranges[0])
        if not 1 <= first <= last <= limit:
            raise ValueError(f"Expected ascending ranks in 1-{limit}")
        interval = f"{first}-{last}"
    modes = list(DELTA) if handoff or ranges else []
    if "[lab-all]" in subject:
        # A different process runtime invalidates the previous laboratory baseline.
        # Include every lesson exactly once, also the non-ranked lessons.
        if "python-lab" in modes:
            modes.remove("python-lab")
        modes.extend(f"lab-{k}" for k in range(1, 7))
    if "[prior-gaps]" in subject:
        modes.append("prior-gaps")
    if "[recheck-gaps]" in subject:
        if limit < 780:
            raise ValueError("Earlier Windows replays require ranks 1-780")
        modes.extend(("recheck-java", "recheck-cpp", "recheck-python"))
    if "[desktop]" in subject:
        modes.extend(DESKTOP)
    elif handoff:
        modes.extend(("extra", "rank", "upgrade"))
    if "[installer]" in subject and "installer" not in modes:
        modes.append("installer")
    if "[play-all]" in subject:
        if limit < 8:
            raise ValueError("Eight replay groups need at least eight ranks")
        # Use the global lesson slots for layout and theme, even at group boundaries.
        modes.extend(f"play-{lang}-{k}" for lang in ("java", "cpp", "python") for k in range(1, 9))
        if "extra" not in modes:
            modes.append("extra")
    if not modes:
        raise ValueError("No audit requested")
    return modes, interval


if __name__ == "__main__":
    receipt = Path(__file__).with_name("installer") / "catalog.properties"
    counts = dict(row.split("=", 1) for row in receipt.read_text("ascii").splitlines())
    modes, interval = plan(os.environ["REQUEST"].splitlines()[0], int(counts["ranks"]))
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        print("modes=" + json.dumps(modes), file=output)
        print("interval=" + interval, file=output)
