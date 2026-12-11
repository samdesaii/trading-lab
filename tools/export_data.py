"""Turn db_list(as_file=true) outputs from the Claude dashboard into the site's data files.
Usage: python3 -I tools/export_data.py <name>=<db_list file> [...]   (run from the repo root)
Names: checks, news, trades, backtests, products, signals. A name given as <name>=- writes an empty list.
Each data/<name>.json is a JSON list of the documents' data with their id added."""
import json, sys, os, datetime
os.makedirs("data", exist_ok=True)
for arg in sys.argv[1:]:
    name, src = arg.split("=", 1)
    rows = []
    if src != "-":
        for line in open(src, encoding="utf-8"):
            i = line.find("{")
            if i < 0: continue
            try: o = json.loads(line[i:])
            except Exception: continue
            if isinstance(o, dict) and "id" in o and isinstance(o.get("data"), dict):
                d = dict(o["data"]); d["id"] = o["id"]; rows.append(d)
    rows.sort(key=lambda r: r["id"])
    with open(f"data/{name}.json", "w", encoding="utf-8") as f: json.dump(rows, f, ensure_ascii=False, indent=0)
    print(name, len(rows))
with open("data/meta.json", "w") as f:
    json.dump({"exported_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}, f)
