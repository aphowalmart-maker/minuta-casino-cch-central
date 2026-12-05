import json

with open(r"C:\Users\a0h0r4y\Documents\puppy_workspace\actionGroups_preview_06oct.json", encoding="utf-8") as f:
    data = json.load(f)

locales = {}
for d in data:
    mc = d["mercado_code"]
    locales.setdefault(mc, {})[d["local"]] = d["mercado_label"]

for mc in sorted(locales):
    print(f"\n=== {mc} ({len(locales[mc])} locales) ===")
    for local, label in sorted(locales[mc].items()):
        print(f"  {local} - {label}")
