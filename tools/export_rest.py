"""Palettes, previews, gallery and the slide numbers inside the guides. Called by make.sh."""
import glob, json, os, re, sys
from PIL import Image
from kitlib import PALETTES, colour_scheme
repo, renders, numbers = sys.argv[1:4]
num = json.load(open(numbers))
for n, p in PALETTES.items():
    s = n.split(" ")[0]; x = colour_scheme("Studio " + s, p).replace("<a:clrScheme ", '<a:clrScheme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" ')
    open(f"{repo}/palettes/Studio {s}.xml", "w").write('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + x)
json.dump({n.split(" ")[0]: dict(zip(("main", "soft", "strong", "sand", "highlight", "pale_highlight"), ("#" + v for v in p))) | {"text": "#262626", "navy": "#163E64", "grey": "#656565", "line": "#BFBFBF"} for n, p in PALETTES.items()}, open(f"{repo}/palettes/palettes.json", "w"), indent=2)
os.makedirs(f"{repo}/previews/library", exist_ok=True)
fs = sorted(glob.glob(renders + "/slide-*.png"), key=lambda f: int(re.search(r"(\d+)\.png", f)[1]))
ims = {i: f for i, f in enumerate(fs, 1)}
for i, f in ims.items(): Image.open(f).convert("RGB").resize((960, 540), Image.LANCZOS).save(f"{repo}/previews/library/slide-{i:03d}.jpg", quality=82)
pick = [num[k] for k in ("summary", "pillars", "process", "cycle", "gantt", "map", "chartfacts", "waterfall", "ring", "risks", "d4", "icons0")]
m = Image.new("RGB", (4 * 400 + 5 * 12, 3 * 225 + 4 * 12), "#E8E8E8")
for j, i in enumerate(pick): m.paste(Image.open(ims[i]).convert("RGB").resize((400, 225), Image.LANCZOS), (12 + j % 4 * 412, 12 + j // 4 * 237))
m.save(f"{repo}/previews/overview.jpg", quality=88)
from pptx import Presentation
prs = Presentation(sys.argv[4]); secs = []
for s in prs.part._element.iter("{http://schemas.microsoft.com/office/powerpoint/2010/main}section"): secs.append((s.get("name"), len(list(s.iter("{http://schemas.microsoft.com/office/powerpoint/2010/main}sldId")))))
titles = [s.shapes.title.text_frame.text if s.shapes.title is not None else "" for s in prs.slides]
g = ["# Gallery", "", "Every slide in `templates/Studio_Library.pptx`. The number is the slide number in the file. Moving slides show their last state here.", ""]; i = 1
g += ["**Go to:** " + " · ".join(f"[{n}](#{re.sub(r'[^a-z0-9 -]', '', n.lower()).replace(' ', '-')})" for n, _ in secs), ""]
for n, c in secs:
    g += [f"## {n}", "", "| | | |", "|---|---|---|"]; row = []
    for j in range(i, i + c): row.append(f'<img src="../previews/library/slide-{j:03d}.jpg" width="280"><br>**{j}** {titles[j - 1]}'.strip())
    for k in range(0, len(row), 3): g.append("| " + " | ".join(row[k:k + 3] + [""] * (3 - len(row[k:k + 3]))) + " |")
    g.append(""); i += c
open(f"{repo}/docs/gallery.md", "w").write("\n".join(g))
pairs = "\n\n".join(f"**{titles[num[f'd{q}'] - 1]}**\n\n![{titles[num[f'd{q}'] - 1]}](../previews/library/slide-{num[f'd{q}']:03d}.jpg)" for q in range(1, 15))
from build_index import IG
ig = ["# 6. Infographics", "", "An infographic turns words into a picture. **Find your idea first, then the picture.** Every one is made of normal shapes, so you can change all of it.", "", "| Slide | Picture | Use it when | Don’t |", "|---|---|---|---|"]
for key, t, use, dont in IG: a, b = t.split(":", 1) if ":" in t else (t, ""); ig.append(f"| [{num[key]}](../previews/library/slide-{num[key]:03d}.jpg) | **{a}**:{b} | {use[0].upper() + use[1:]} | {dont[0].upper() + dont[1:]} |")
ig += ["", "## Change one", "", "1. Copy the slide and paste it with **Use Destination Theme**.", "2. Change the words and numbers.", "3. Change an icon: copy another one from the icon slides, put it in the same place, and delete the old one.", "4. Need one card less? Delete it, select the others, then **Align > Distribute Horizontally**.", "5. Delete the “Use when” note at the bottom.", "",
 "**Progress ring:** click the coloured ring. Drag the yellow handles to change how much is filled, then change the number.", "", "**Bars made of shapes** (progress bars, compare with others): the length is not linked to a number. At 100% the progress bar is 7.9 inches wide, so 60% is 4.74 inches.", "", "## Do not", "", "- Put two infographics on one slide.", "- Use a cycle for something that ends, or steps for things with no order.", "- Fill the cards with sentences. Use a short heading and one line.", "- Change sizes so that they no longer match the numbers.", "- Copy paid templates from the internet into this kit."]
open(f"{repo}/docs/06-infographics.md", "w").write("\n".join(ig) + "\n")
for f in glob.glob(f"{repo}/docs/*.md"):
    t = open(f).read(); t = t.replace("@PAIRS@", pairs); t = re.sub(r"@(\w+)@", lambda q: str(num[q[1]]), t); open(f, "w").write(t)
