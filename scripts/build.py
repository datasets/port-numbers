"""Build the IANA Service Name and Transport Protocol Port Number Registry as CSV from IANA's export:
https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.csv
Keeps assigned service names; leaves out unassigned and reserved ranges, and the assignee and contact columns
(mostly people's names). Writes data/port-numbers.csv (entries with a port) and data/service-names.csv (service
names registered without a port). Standard library only.
Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.csv"


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8-sig")
    out, names, seen = [], [], set()
    for r in csv.DictReader(io.StringIO(text)):
        name = r["Service Name"].strip()
        if not name:
            continue  # reserved and unassigned rows have no service name
        port, proto = r["Port Number"].strip(), r["Transport Protocol"].strip()
        key = (name, port, proto, "" if port else " ".join(r["Description"].split()))  # two port-less "rdp" entries differ by description
        if key in seen:
            continue  # the registry repeats a few entries
        seen.add(key)
        m = re.fullmatch(r"(\d+)(?:-(\d+))?", port)
        assert m or port == "", port
        start, end = (m.group(1), m.group(2) or m.group(1)) if m else ("", "")
        clean = lambda s: " ".join(s.split())
        common = [clean(r["Description"]), r["Registration Date"].strip(), r["Modification Date"].strip(),
                  clean(r["Reference"]), clean(r["Unauthorized Use Reported"]), clean(r["Assignment Notes"])]
        if port:
            out.append([name, port, start, end, proto or "unspecified"] + common)
        else:
            names.append([name, proto or "unspecified"] + common)
    assert len(out) > 11000 and len(names) > 900, (len(out), len(names))
    assert len({(n[0], n[1], n[2]) for n in names}) == len(names)
    with open(ROOT / "data" / "service-names.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["service_name", "protocol", "description", "registration_date", "modification_date", "reference",
                    "unauthorized_use_reported", "notes"])
        w.writerows(names)
    with open(ROOT / "data" / "port-numbers.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["service_name", "port", "port_start", "port_end", "protocol", "description", "registration_date",
                    "modification_date", "reference", "unauthorized_use_reported", "notes"])
        w.writerows(out)
    print(f"{len(out)} port entries, {len(names)} service names without a port")


if __name__ == "__main__":
    main()
