import csv
import sys

in_csv = sys.argv[1] if len(sys.argv) > 1 else "sdk_symbols.csv"
out_txt = sys.argv[2] if len(sys.argv) > 2 else "sdk_clean.txt"

syms = set()
with open(in_csv, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ns = r.get("Namespace", "")
        name = r.get("Name", "")
        if "nn::" in ns or "nvn" in name.lower():
            prefix = f"{ns}::" if ns not in ("", "Global", "<EXTERNAL>") else ""
            syms.add(f"{prefix}{name}")

cleaned = sorted(syms)
with open(out_txt, "w", encoding="utf-8") as f:
    f.write("\n".join(cleaned))

print(f"Saved {len(cleaned)} clean symbols to {out_txt}")
