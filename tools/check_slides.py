"""Check a deck against the studio format.

    pip install python-pptx
    python check_slides.py MyDeck.pptx

FIX  = please change it before you submit.    LOOK = check it yourself; it may be fine.
"""
import re, sys
from collections import Counter
from pptx import Presentation
from pptx.util import Emu

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "p159": "http://schemas.microsoft.com/office/powerpoint/2015/09/main", "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006"}
FONTS = {"Product Sans", "Google Sans", "+mn-lt", "+mj-lt"}
SAMPLE = r"Group 00|Student name|Project name$|one short caption|^Label$|^Number$|Write the main message|Write your full answer|Write who, what and when|^Part \d$|^Need \d$|Sample content|Click the icon|^Question \d$|^Point \d:|^Name$"
WEAK = {"introduction", "analysis", "data", "findings", "conclusion", "results", "overview", "site analysis", "methodology", "background", "costs", "risks", "summary"}
HEAVY = ["going forward", "deep dive", "low-hanging fruit"] + "utilise utilize facilitate commence leverage synergy synergies stakeholder ecosystem robust holistic paradigm envisaged footfall capex opex bandwidth".split()
CALM = {"fade", "push", "morph", "wipe", "cut"}


def shapes(c):
    for h in c:
        if h.shape_type == 6: yield from shapes(h.shapes)
        else: yield h


def check(path):
    prs = Presentation(path); W, H = prs.slide_width, prs.slide_height; out = []; trans = Counter(); n_text = 0
    add = lambda n, level, msg: out.append((n, level, msg))
    if abs(W / H - 16 / 9) > .01: add(0, "FIX", "The slide size is not 16:9 (Design > Slide Size)")
    last = len(prs.slides)
    for n, s in enumerate(prs.slides, 1):
        hs = list(shapes(s.shapes)); words = 0; texts = []; header = s._element.get("showMasterSp") != "0" and s.slide_layout._element.get("showMasterSp") != "0"
        fonts = {l.get("typeface") for l in s._element.iterfind(".//a:rPr/a:latin", NS)} - FONTS
        if fonts: add(n, "FIX", f"Other font: {', '.join(sorted(fonts))}. Use Product Sans or Google Sans")
        for h in hs:
            if h.name.startswith("KIT NOTE"): add(n, "FIX", "Delete the kit note at the bottom"); continue
            if not h.name.startswith("Link: ") and None not in (h.left, h.top, h.width, h.height) and (h.left < -Emu(9144) or h.top < -Emu(9144) or h.left + h.width > W + 9144 or h.top + h.height > H + 91440):
                add(n, "LOOK", f"‘{h.name}’ goes outside the slide")
            if h.shape_type == 13 and h.width and h.height:
                try: iw, ih = h.image.size
                except Exception: iw = ih = 0
                if iw and ih:
                    r = (h.width / h.height) / ((iw * (1 - h.crop_left - h.crop_right)) / (ih * (1 - h.crop_top - h.crop_bottom)))
                    if abs(r - 1) > .03: add(n, "FIX", f"‘{h.name}’ is stretched. Picture Format > Reset Picture & Size, then crop")
                    if h.width > 914400 * 5 and iw < 1000: add(n, "LOOK", f"‘{h.name}’ may look blurred: it is only {iw} pixels wide")
            if not h.has_text_frame: continue
            t = h.text_frame.text.strip()
            if not t: continue
            foot = h.top is not None and h.top > H * .93 or h.is_placeholder and h.placeholder_format.idx in (11, 12)
            if not foot: words += len(t.split()); texts.append(t)
            for p in h.text_frame.paragraphs:
                if re.search(SAMPLE, p.text.strip()): add(n, "FIX", f"Sample text left: ‘{p.text.strip()[:50]}’"); break
            small = [r.font.size.pt for p in h.text_frame.paragraphs for r in p.runs if r.font.size and r.text.strip()]
            if small and min(small) < (9 if foot else 10): add(n, "FIX", f"Text is too small ({min(small):g}): ‘{t[:40]}’")
            elif small and min(small) < 12 and not foot and not t.lower().startswith(("note", "*")): add(n, "LOOK", f"Text under size 12 ({min(small):g}): ‘{t[:40]}’")
        title = s.shapes.title.text_frame.text.strip() if s.shapes.title is not None else next((h.text_frame.text.strip() for h in hs if h.name == "Title" and h.has_text_frame), "")
        if header and n > 1:
            if not title: add(n, "FIX", "The slide has no title")
            elif title.lower().rstrip(".:") in WEAK or len(title.split()) < 3: add(n, "LOOK", f"The title ‘{title}’ is a topic. Write the message as a sentence")
            elif len(title) > 110: add(n, "LOOK", "The title is long. Keep it on one line")
            src = [p for p in s.placeholders if p.placeholder_format.idx == 11] or [h for h in hs if h.name == "Source"]
            if n not in (1, last) and not (src and src[0].text_frame.text.strip()): add(n, "LOOK", "No source. Write where the facts or pictures come from")
        if words > 150: add(n, "LOOK", f"{words} words on the slide. Try to keep fewer than 100")
        low = " ".join(texts).lower(); bad = [w for w in HEAVY if re.search(rf"\b{w}\b", low)]
        if bad: add(n, "LOOK", f"Heavy words: {', '.join(bad)}. Use simpler words")
        names = Counter(h.name for h in s.shapes if h.name.startswith("!!"))
        for k, v in names.items():
            if v > 1: add(n, "FIX", f"The morph name {k} is used {v} times on this slide")
        tr = s._element.find("./mc:AlternateContent/mc:Choice/p:transition", NS)
        if tr is None: tr = s._element.find("p:transition", NS)
        if tr is not None and len(tr):
            kind = tr[0].tag.split("}")[1]; trans[kind] += 1
            if kind not in CALM: add(n, "FIX", f"Transition ‘{kind}’ is not calm. Use Fade, Push or Morph")
            if tr.find("{%s}sndAc" % NS["p"]) is not None: add(n, "FIX", "Remove the transition sound")
            if kind == "morph":
                prev = {h.name for h in prs.slides[n - 2].shapes} if n > 1 else set()
                if not any(h.name in prev for h in s.shapes if h.name.startswith("!!")): add(n, "LOOK", "Morph, but no object shares a !! name with the slide before")
        clicks = len(s._element.findall(".//p:cTn[@nodeType='clickEffect']", NS))
        if clicks > 6: add(n, "LOOK", f"{clicks} clicks of animation. Make two slides")
    if len([k for k in trans if k != "cut"]) > 4: add(0, "FIX", f"Too many kinds of transition: {', '.join(trans)}")
    seen, short = Counter(), []          # many small texts on one slide count as one line
    for n, l, m in out:
        k = (n, m.split(":")[0]) if m.startswith("Text ") else None
        if k: seen[k] += 1
        if not k or seen[k] == 1: short.append((n, l, m, k))
    return [(n, l, m + (f"  (+{seen[k] - 1} more)" if k and seen[k] > 1 else "")) for n, l, m, k in short], last


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    res, n = check(sys.argv[1]); fix = sum(l == "FIX" for _, l, _ in res)
    for k, l, m in sorted(res, key=lambda r: (r[0], r[1])): print(f"{'Whole deck' if k == 0 else f'Slide {k:>3}'}  {l:<4}  {m}")
    print(f"\n{n} slides checked: {fix} to fix, {len(res) - fix} to look at."); sys.exit(1 if fix else 0)
