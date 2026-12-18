"""Copy the chosen Lucide icons into icons/svg and icons/png (256 px, dark grey), and write icons/INDEX.md."""
import os, re, subprocess, sys
from icon_sets import SETS
src, out = sys.argv[1], sys.argv[2]
for d in ("svg", "png"): os.makedirs(f"{out}/{d}", exist_ok=True)
seen = {}; md = ["# Icon list", "", "All icons come from [Lucide](https://lucide.dev/icons) (ISC licence, see `LICENSE-lucide.txt`). Each one is in `svg/` and `png/` under the same name.", ""]
for topic, names in SETS.items():
    md += [f"## {topic}", "", "| | | | | |", "|---|---|---|---|---|"]; row = []
    for n in names.split():
        if n not in seen:
            t = re.sub(r"<!--.*?-->\s*", "", open(f"{src}/{n}.svg").read(), flags=re.S).replace("currentColor", "#262626")
            open(f"{out}/svg/{n}.svg", "w").write(t); seen[n] = 1
            subprocess.run(["rsvg-convert", "-w", "256", "-h", "256", "-o", f"{out}/png/{n}.png", f"{out}/svg/{n}.svg"], check=True)
        row.append(f'<img src="png/{n}.png" width="28"><br>`{n}`')
        if len(row) == 5: md.append("| " + " | ".join(row) + " |"); row = []
    if row: md.append("| " + " | ".join(row + [""] * (5 - len(row))) + " |")
    md.append("")
open(f"{out}/INDEX.md", "w").write("\n".join(md)); print(len(seen), "icons")
