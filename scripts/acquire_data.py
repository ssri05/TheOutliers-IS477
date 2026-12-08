"""Stage 1: acquisition and integrity check (SHA-256).

The three World Bank World Development Indicators (WDI) exports are committed
under data/ together with data/checksums.sha256. This script

  * recomputes the SHA-256 of every raw file and compares it with the recorded value,
  * writes results/provenance/acquisition_log.json (source, indicator, vintage, hash),
  * exits with an error if any file is missing or has been altered.

Optional flags
  --download         re-download each indicator from the World Bank API into
                     data/downloaded/ (never overwrites data/*.csv) and report whether
                     the live file still matches the committed hash. WDI is revised
                     periodically, so a mismatch means "the source was updated",
                     not "the committed copy is corrupt".
  --write-checksums  (re)generate data/checksums.sha256 from the files on disk.

Usage: python scripts/acquire_data.py [--download] [--write-checksums]
"""
import argparse
import hashlib
import io
import json
import sys
import zipfile

from common import DATA, DATASETS, PROVENANCE, ROOT, read_header, read_raw, rel

CHECKSUMS = DATA / "checksums.sha256"
API = "https://api.worldbank.org/v2/en/indicator/{code}?downloadformat=csv"


def sha256_bytes(blob: bytes) -> str:
    return hashlib.sha256(blob).hexdigest()


def sha256_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_checksums() -> dict:
    expected = {}
    for line in CHECKSUMS.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            digest, name = line.split(None, 1)
            expected[name.strip()] = digest
    return expected


def write_checksums() -> None:
    lines = ["# SHA-256 of the raw WDI exports committed in data/ (sha256sum format)"]
    for d in DATASETS.values():
        lines.append(f"{sha256_file(d['file'])}  {rel(d['file'])}")
    CHECKSUMS.write_text("\n".join(lines) + "\n")
    print(f"wrote {rel(CHECKSUMS)}")


def download_check(name: str, d: dict) -> dict:
    """Download the live WDI export and compare it with the committed hash."""
    import requests  # imported lazily: only needed for --download

    out_dir = DATA / "downloaded"
    out_dir.mkdir(exist_ok=True)
    resp = requests.get(API.format(code=d["code"]), timeout=60)
    resp.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        member = next(n for n in zf.namelist() if n.startswith("API_") and n.endswith(".csv"))
        blob = zf.read(member)
    target = out_dir / f"{name}.csv"
    target.write_bytes(blob)
    live = sha256_bytes(blob)
    committed = sha256_file(d["file"])
    return {"downloaded_file": rel(target), "live_sha256": live, "matches_committed": live == committed}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--download", action="store_true", help="compare against a fresh World Bank download")
    parser.add_argument("--write-checksums", action="store_true", help="regenerate data/checksums.sha256")
    args = parser.parse_args()

    if args.write_checksums:
        write_checksums()

    expected = read_checksums()
    log, failures = [], []
    for name, d in DATASETS.items():
        path = d["file"]
        entry = {"dataset": name, "file": rel(path), "indicator_code": d["code"], "indicator_name": d["name"]}
        if not path.exists():
            entry.update(status="MISSING")
            failures.append(f"{rel(path)} is missing")
        else:
            actual = sha256_file(path)
            want = expected.get(rel(path))
            header = read_header(path)
            raw = read_raw(name)
            entry.update(
                sha256=actual,
                expected_sha256=want,
                status="OK" if actual == want else "MISMATCH",
                bytes=path.stat().st_size,
                source=header.get("Data Source"),
                source_last_updated=header.get("Last Updated Date"),
                rows=len(raw),
                license="CC BY 4.0 (World Bank Open Data)",
            )
            if actual != want:
                failures.append(f"{rel(path)}: SHA-256 mismatch (got {actual}, expected {want})")
            if args.download:
                entry["live_check"] = download_check(name, d)
        log.append(entry)
        print(f"{entry['status']:9s} {rel(path)}  {entry.get('sha256', '')[:16]}")

    PROVENANCE.mkdir(parents=True, exist_ok=True)
    out = PROVENANCE / "acquisition_log.json"
    out.write_text(json.dumps(log, indent=2) + "\n")
    print(f"wrote {rel(out)}")
    if failures:
        print("INTEGRITY CHECK FAILED:\n  " + "\n  ".join(failures), file=sys.stderr)
        return 1
    print("integrity check passed: all raw files match data/checksums.sha256")
    return 0


if __name__ == "__main__":
    sys.exit(main())
