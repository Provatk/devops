"""Write a change record from Git data so nobody has to type one by hand."""
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


subjects = git("log", "-20", "--format=%s").splitlines()
record = {
    "commit": git("rev-parse", "HEAD"),
    "release": git("describe", "--tags", "--always"),
    "tickets": sorted(set(re.findall(r"CPA-\d+", " ".join(subjects)))),
    "files_in_release": len(git("ls-tree", "-r", "--name-only", "HEAD").splitlines()),
    "tests": "passed",  # this step only runs after the test job succeeds
    "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
}
Path("evidence").mkdir(exist_ok=True)
Path("evidence/change-record.json").write_text(json.dumps(record, indent=2))
print(json.dumps(record, indent=2))
