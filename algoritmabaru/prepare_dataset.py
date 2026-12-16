# Build algoritmabaru/dataset from the public repo of [8] (paper_skg v1.0).
# One CSV per session, cut to the rounds in revised/sessions.csv; zero (lost) packets are kept as-is.
# Usage: py -3.14 -I prepare_dataset.py "<paper_skg_v1.0 dir>" "<output dataset dir>"
import csv, hashlib, sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
(out / "ab").mkdir(parents=True, exist_ok=True)
(out / "eve").mkdir(parents=True, exist_ok=True)

def md5(p): return hashlib.md5(p.read_bytes()).hexdigest()

def cut(path, rounds):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if rounds:
        a, b = map(int, rounds.split("-")); rows = rows[a-1:b]
    return rows

def num(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0

def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["round"] + header); w.writerows(rows)

with open(src / "revised/sessions.csv", encoding="utf-8-sig") as f:
    sessions = list(csv.DictReader(f))

manifest = []
for s in sessions:
    sc = s["scenario"]
    ab_src = src / s["ab_file"]
    first = int(s["rounds"].split("-")[0]) if s["rounds"] else 1
    ab = cut(ab_src, s["rounds"])
    write(out / "ab" / f"{sc}.csv", ["rssi_alice", "rssi_bob"],
          [[first + i, r.get("rssi_alice", ""), r.get("rssi_bob", "")] for i, r in enumerate(ab)])
    valid = sum(1 for r in ab if num(r.get("rssi_alice")) != 0 and num(r.get("rssi_bob")) != 0)
    eve_out, eve_md5 = "", ""
    if s["eve_rows_match"] == "yes":
        eve_src = src / s["eve_file"]
        eve = cut(eve_src, s["rounds"])
        assert len(eve) == len(ab), f"{sc}: Eve rows {len(eve)} != AB rows {len(ab)}"
        write(out / "eve" / f"{sc}.csv", ["eve_rssi_of_alice", "eve_rssi_of_bob"],
              [[first + i, r.get("alice_rssi", ""), r.get("bob_rssi", "")] for i, r in enumerate(eve)])
        eve_out, eve_md5 = f"eve/{sc}.csv", md5(eve_src)
    manifest.append({
        "scenario": sc, "site": s["site"], "link": s["link"], "mobility": s["mobility"],
        "speed_kmh": s["speed_kmh"], "rounds": s["rounds"] or "all", "rows": len(ab), "valid_pairs": valid,
        "ab_csv": f"ab/{sc}.csv", "eve_csv": eve_out,
        "source_ab": s["ab_file"], "source_ab_md5": md5(ab_src),
        "source_eve": s["eve_file"] if eve_out else "", "source_eve_md5": eve_md5,
    })

with open(out / "manifest.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(manifest[0])); w.writeheader(); w.writerows(manifest)
print(f"{len(manifest)} sessions, {sum(1 for m in manifest if m['eve_csv'])} with aligned Eve")
