"""Check changes against the GBIF inputs preserved with the published study."""
from pathlib import Path
from datetime import date
from uuid import UUID
import csv
import hashlib
import re

def check(root):
    root = Path(root)
    baseline = {}
    for line in (root / "GBIF-SNAPSHOT.sha256").read_text().splitlines():
        sha, name = line.split(None, 1)
        baseline[name] = sha
    if not baseline:
        raise ValueError("Missing original file inventory")
    paths = set(baseline)
    for folder in ("data/gbif", "data/raw"):
        for f in (root / folder).rglob("*"):
            if f.is_file() and (folder == "data/gbif" or "gbif" in f.name.lower()):
                paths.add(f.relative_to(root).as_posix())
    changed = set()
    for name in sorted(paths):
        raw = (root / name).read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        if baseline.get(name) not in (sha, hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()):
            changed.add((name, sha))
    if not changed:
        print("Original GBIF inputs. Historical publisher coverage remains incomplete.")
        return []
    manifest = "GBIF-PUBLISHERS.csv"
    if not (root / manifest).exists():
        raise ValueError("Updated GBIF data need GBIF-PUBLISHERS.csv. See GBIF-SOURCES.md.")
    seen, covered = set(), set()
    with (root / manifest).open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            src = row["study_file"], row["sha256"]
            if src not in changed:
                raise ValueError("Stale or unexpected file in the citation table")
            doi = row["doi"].strip().lower()
            if not re.fullmatch(r"10\.15468/(?:dl\.|dd\.)?[a-z0-9]+", doi):
                raise ValueError("Check the GBIF download or derived dataset DOI")
            date.fromisoformat(row["access_date"])
            key = src, doi, UUID(row["dataset_key"])
            if key in seen or int(row["records"]) < 1:
                raise ValueError("Duplicate dataset or invalid count")
            if not all(row[x].strip() for x in ("publisher", "citation", "licence", "query")):
                raise ValueError("Missing publisher details")
            seen.add(key)
            covered.add(src)
    if covered != changed:
        raise ValueError("Missing credits for one or more revised GBIF files")
    print("Manually match each contributor, count, licence and DOI to the GBIF download before release.")
    return [manifest]

if __name__ == "__main__":
    check(Path(__file__).resolve().parents[1])
