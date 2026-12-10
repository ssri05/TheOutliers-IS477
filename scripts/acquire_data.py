"""Check the raw World Bank files against data/checksums.sha256.

python scripts/acquire_data.py             check the files in data/
python scripts/acquire_data.py --download  also download fresh copies to data/downloaded/
"""
import hashlib
import io
import json
import sys
import zipfile

from common import DATA, DATASETS, RESULTS, last_updated

URL = "https://api.worldbank.org/v2/en/indicator/{}?downloadformat=csv"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def download(name, code):
    import requests
    r = requests.get(URL.format(code), timeout=60)
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    member = [n for n in z.namelist() if n.startswith("API_")][0]
    out = DATA / "downloaded" / f"{name}.csv"
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(z.read(member))
    return out


expected = dict(reversed(line.split()) for line in (DATA / "checksums.sha256").read_text().splitlines())

log, ok = [], True
for name, (code, _) in DATASETS.items():
    path = f"data/{name}.csv"
    digest = sha256((DATA / f"{name}.csv").read_bytes())
    entry = {"file": path, "indicator": code, "last_updated": last_updated(name),
             "sha256": digest, "matches_checksum": digest == expected[path]}
    if "--download" in sys.argv:
        new = download(name, code)
        # a fresh download can differ because the World Bank revises its data
        entry["download_matches"] = sha256(new.read_bytes()) == expected[path]
    ok = ok and entry["matches_checksum"]
    log.append(entry)
    print(path, "OK" if entry["matches_checksum"] else "MISMATCH")

(RESULTS / "provenance").mkdir(parents=True, exist_ok=True)
(RESULTS / "provenance" / "acquisition_log.json").write_text(json.dumps(log, indent=2) + "\n")

if not ok:
    sys.exit("checksum mismatch: the raw files are not the ones this project used")
