"""Slide parts shared by the starter and the library: cover, contents, dividers, infographics. All content is sample content."""
import math
from kitlib import *

def copy_fmt(k, s, src, name):
    """Copy a shape of the original studio format (logos, cover text) onto a slide."""
    el = copy.deepcopy(src._element); n = max(int(c.get("id")) for c in s._element.iter(P + "cNvPr")) + 1
    for i, c in enumerate(el.iter(P + "cNvPr")): c.set("id", str(n + i))
    for x in el.iter():
        for att in (RN + "embed", RN + "id"):
            v = x.get(att)
            if v: rel = src.part.rels[v]; x.set(att, s.part.relate_to(rel.target_part, rel.reltype))
    s.shapes._spTree.append(el); h = [q for q in s.shapes if q._element is el][0]; h.name = name; return h

def runs(h, *keep):
    """Set the words of a format text box run by run; None removes the run."""
    rs = [r for p in h.text_frame.paragraphs for r in p.runs]
    for r, t in zip(rs, keep):
        if t is None: r._r.getparent().remove(r._r)
        else: r.text = t

def tower(k, s, x, base, u=.55, uh=.23, gap=.045):
    """The building-block graphic used on the cover and closing slides."""
    for i, (n, c, top) in enumerate([(3, SAND, STRONG), (4, SOFT, STRONG), (6, MAIN, STRONG), (8, HI, HI), (7, SOFT, STRONG)]):
        for j in range(n): k.box(s, x + i * (u + gap), base - (j + 1) * (uh + gap), u, uh, top if j == n - 1 else c)

def cover(k, name, sub, names=("Student name",) * 5, group="Group 00", note="Class assignment"):
    f = list(k.fmt[0].shapes); s = k.slide(layout="Contents or divider")
    copy_fmt(k, s, f[0], "University logo"); s.shapes[-1]._element.find(".//" + P + "cNvPr").set("descr", "CEPT University logo")
    h = copy_fmt(k, s, f[1], "Project name"); h.top = E(2.75); rs = h.text_frame.paragraphs[0].runs; rs[0].text = name; [r._r.getparent().remove(r._r) for r in rs[1:]]
    k.text(s, 2.42, 3.25, 8.85, .35, sub, 14, False, GREY, C, name="Subtitle")
    b = copy_fmt(k, s, f[2], "Faculty and TA"); b.top = E(3.85)
    for p in b.text_frame.paragraphs:
        for r in p.runs:
            if r.text == "Name Name": r.text = "CA. Manan Doshi"
            elif "Name Name" in r.text: r.text = "Tarang M, Yaman M, Gautami S, Kanishka K."
    g = copy_fmt(k, s, f[3], "Group and names"); g.top = E(4.95); ps = g.text_frame.paragraphs
    ps[0].runs[0].text = group; [r._r.getparent().remove(r._r) for r in ps[0].runs[1:]]
    rest = [p for p in ps[1:] if p.runs]
    for p, t in zip(rest, names): p.runs[0].text = t; [r._r.getparent().remove(r._r) for r in p.runs[1:]]
    for p in rest[len(names):]: p._p.getparent().remove(p._p)
    gi = copy_fmt(k, s, f[4], "Studio name")
    for q in gi.shapes:
        if q.has_text_frame: rr = q.text_frame.paragraphs[0].runs; rr[0].text = "Finance and Accounting Studio"; [r._r.getparent().remove(r._r) for r in rr[1:]]
    if note: k.text(s, 2.42, 6.85, 7.4, .25, note, 10, False, GREY, C)
    tower(k, s, 10.1, 7.5); return s

def rows(k, s, items, active=None, targets=None, x=8.3, y0=.95, pitch=None):
    """The numbered list of the studio format: 01 | TITLE / one line."""
    n = len(items); pitch = pitch or min(.98, 5.95 / n); big = 48 if pitch > .85 else 40
    for i, (t, sub) in enumerate(items):
        y = y0 + i * pitch; c = NAVY if active in (None, i) else GREY
        k.text(s, x, y, .85, .7, f"{i + 1:02d}", big, False, c, anchor=MID).text_frame.word_wrap = False
        k.line(s, x + .95, y + .1, x + .95, y + .6, c, 1.5); k.text(s, x + 1.12, y, 3.55, .7, [[(t.upper(), True, 16)], [(sub, False, 12)]], 12, color=c, anchor=MID)
        if targets and active != i: ia.hot_area(s, x - .05, y - .02, 4.7, .74, targets[i], "Go to " + t.lower())

def divider(k, i, items, icon, msg, hi=False):
    s = k.slide(layout="Contents or divider"); k.dot(s, 2.15, 1.2, 3.5, HIP if hi else SOFT); k.icon(s, icon, 3.25, 1.85, 1.3)
    k.text(s, 2.4, 3.38, 3, .4, f"{i + 1} of {len(items)}", 18, True, align=C); k.text(s, 1.0, 5.05, 5.8, .9, msg, 16, True, NAVY, C)
    s._rows = (i, items); return s

# ------------------------------------------------------------------ infographics. Each takes (kit, slide).
def number_cards(k, s, items=None, y=1.5, h=2.45):
    items = items or [("users", "1,200", "People served", "every month, after opening"), ("ruler", "850 sq m", "Built area", "on two floors"), ("indian-rupee", "Rs 4.2 Cr", "Total cost", "land not included"),
                      ("calendar", "14 months", "Time to build", "from the first day on site"), ("trees", "40%", "Open space", "kept for gardens and play"), ("triangle-alert", "Rs 60 lakh", "Money still needed", "before work can start")]
    w = (CW - .4) / 3; out = []
    for i, (ic, a, b, c) in enumerate(items):
        x = X0 + (i % 3) * (w + .2); yy = y + (i // 3) * (h + .2); last = i == len(items) - 1
        q = k.box(s, x, yy, w, h, HIP if last else SAND); o, p = k.badge(s, ic, x + .22, yy + .5, .8, HI if last else MAIN)
        k.text(s, x + 1.22, yy + .48, w - 1.35, .4, a, 20, True); k.text(s, x + 1.22, yy + .92, w - 1.35, .28, b, 14, True); k.text(s, x + 1.22, yy + 1.27, w - 1.35, .6, c, 12); out.append((q, o, p))
    return out

def big_number(k, s):
    k.dot(s, .9, 1.7, 4.5, SOFT); k.text(s, 1.1, 3.0, 4.1, 1.0, "72%", 66, True, align=C, anchor=MID); k.text(s, 1.4, 4.1, 3.5, .6, "of families walk to the library", 14, align=C)
    for i, (ic, a, b) in enumerate([("footprints", "Most walk 10 minutes or less", "so a small, close site works better than a big, far one"), ("bike", "One in five comes by cycle", "so we plan 60 cycle stands"), ("car", "Very few drive", "so we keep only 8 parking places")]):
        k.fact(s, ic, 6.4, 2.1 + i * 1.35, 6.2, a, b, HI if i == 0 else MAIN, .8)

def pillars(k, s, n=5, y=1.55, h=4.95):
    data = [("book-open", "Reading room", "120 seats, quiet, north light"), ("baby", "Children’s corner", "Low shelves and soft floor"), ("laptop", "Digital room", "20 computers, free to use"), ("users", "Community hall", "Meetings for 80 people"), ("coffee", "Café", "Pays for the upkeep")][:n]
    g = .18; w = (CW - (n - 1) * g) / n; out = []
    for i, (ic, a, b) in enumerate(data):
        x = X0 + i * (w + g); d = .98; k.box(s, x, y + d / 2, w, h - d / 2, SAND); k.dot(s, x + w / 2 - d / 2 - .07, y - .07, d + .14, WHITE)
        out.append(k.badge(s, ic, x + w / 2 - d / 2, y, d, HI if i == 3 else MAIN)); k.text(s, x + .1, y + 1.3, w - .2, .3, a, 16, True, align=C); k.text(s, x + .15, y + 1.75, w - .3, 1.2, b, 12, align=C)
        k.line(s, x + .4, y + 3.1, x + w - .4, y + 3.1, MAIN, 1.5); k.text(s, x + .1, y + 3.3, w - .2, .4, ["240 sq m", "90 sq m", "70 sq m", "160 sq m", "50 sq m"][i], 18, True, align=C); k.text(s, x + .1, y + 3.75, w - .2, .3, "floor area", 12, align=C)
    return out

def icon_list(k, s):
    d = [("map-pin", "Place", "Close to the school and the bus stop"), ("users", "People", "Children, students and older residents"), ("sun", "Light", "Reading rooms face north"), ("wind", "Air", "Cross ventilation in every room"), ("droplets", "Water", "Rainwater tank under the court"), ("accessibility", "Access", "Ramps and a lift to each floor"), ("shield-check", "Safety", "Two exits from each floor"), ("recycle", "Materials", "Local brick and reused timber")]
    for i, (ic, a, b) in enumerate(d): k.fact(s, ic, X0 + .2 + (i % 2) * 6.4, 1.7 + (i // 2) * 1.22, 5.8, a, b, HI if i == 5 else MAIN, .76)

def chevrons(k, s):
    d = [("Study", "Visit the site, talk to people"), ("Plan", "Draw options and compare costs"), ("Approve", "Get permissions and funds"), ("Build", "Work on site in three stages"), ("Open", "Hand over and start using it")]; w = 2.72
    for i, (a, b) in enumerate(d):
        x = X0 + i * 2.442; c = k.shape(s, S.PENTAGON if i == 0 else S.CHEVRON, x, 2.3, w, 1.15, HI if i == 2 else [SOFT, MAIN][i % 2]); c.adjustments[0] = .28; k.label(c, a, 16, inset=.3)
        k.text(s, x + .15, 3.75, 2.15, .7, b, 12, align=C); k.text(s, x + .15, 4.65, 2.15, .35, ["Month 1", "Months 2–3", "Months 4–6", "Months 7–19", "Month 20"][i], 14, True, NAVY, C)

def icon_process(k, s):
    d = [("search", "Find", "Look for sites within 10 minutes’ walk"), ("scale", "Compare", "Score each site on cost, access and light"), ("circle-check", "Choose", "Pick the site with the best total score"), ("handshake", "Agree", "Sign the lease with the owner")]
    k.line(s, 1.9, 3.0, 11.5, 3.0, MAIN, 3); out = []
    for i, (ic, a, b) in enumerate(d):
        x = X0 + i * 3.16 + .75; k.dot(s, x - .09, 2.2 - .09, 1.68, WHITE); o = k.badge(s, ic, x, 2.2, 1.5, HI if i == 2 else MAIN); n = k.dot(s, x + 1.1, 2.1, .46, WHITE, line=MAIN, lw=2); k.label(n, str(i + 1), 14, inset=0)
        a_ = k.text(s, x - .6, 4.0, 2.7, .3, a, 16, True, align=C); b_ = k.text(s, x - .5, 4.4, 2.5, .8, b, 12, align=C); out.append([o[0], o[1], n, a_, b_])
    return out

def stairs(k, s):
    d = [("Idea", "One page"), ("Sketch", "Three options"), ("Design", "One chosen plan"), ("Permit", "All approvals"), ("Build", "On time, on cost")]
    for i, (a, b) in enumerate(d):
        x = X0 + i * 2.5; h = 1.15 + i * .82; b_ = k.box(s, x, 6.55 - h, 2.42, h, [SAND, SOFT, SOFT, MAIN, HI][i]); k.text(s, x + .18, 6.55 - h + .16, 2.1, .3, a, 16, True); k.text(s, x + .18, 6.55 - h + .5, 2.1, .3, b, 12)
        k.icon(s, ["lightbulb", "pencil", "drafting-compass", "stamp" if False else "badge-check", "hammer"][i], x + .18, 6.55 - h - .62, .46)

def cycle(k, s):
    d = [("search", "Observe", "What do people need?"), ("pencil", "Design", "Draw a simple answer"), ("hammer", "Make", "Build a small test"), ("users", "Try", "Let people use it"), ("message-circle", "Listen", "Ask what worked"), ("refresh-cw", "Improve", "Change it and repeat")]
    cx, cy, r = 6.7, 4.05, 1.55; k.dot(s, cx - r, cy - r, 2 * r, None, line=MAIN, lw=4); k.text(s, cx - 1.1, cy - .35, 2.2, .7, ["Repeat until", "it works"], 16, True, align=C, anchor=MID)
    for i, (ic, a, b) in enumerate(d):
        t = math.radians(-90 + i * 60); x, y = cx + r * math.cos(t), cy + r * math.sin(t); k.dot(s, x - .5, y - .5, 1.0, WHITE); k.badge(s, ic, x - .42, y - .42, .84, HI if i == 0 else MAIN)
        al = C if i in (0, 3) else L if i in (1, 2) else R; lx = x - 1.45 if al == C else x + .62 if al == L else x - 3.52; ty = y - 1.02 if i == 0 else y + .5 if i == 3 else y - .28
        k.text(s, lx, ty, 2.9, .28, a, 16, True, align=al); k.text(s, lx, ty + .29, 2.9, .28, b, 12, align=al)

def curve_path(k, s):
    d = [("home" if False else "house", "Home"), ("footprints", "Street"), ("trees", "Garden"), ("door-open", "Entrance"), ("book-open", "Reading room"), ("coffee", "Café")]
    pts = [(X0 + .6 + t * 11.2, 4.0 + 1.25 * math.sin(t * math.pi * 2.5 + .3)) for t in [i / 80 for i in range(81)]]; k.curve(s, pts, MAIN, 4)
    for i, (ic, a) in enumerate(d):
        t = i / 5; x, y = X0 + .6 + t * 11.2, 4.0 + 1.25 * math.sin(t * math.pi * 2.5 + .3); up = y < 4.0; k.dot(s, x - .53, y - .53, 1.06, WHITE); k.badge(s, ic, x - .45, y - .45, .9, HI if i == 4 else MAIN)
        yy = y - 1.2 if up else y + .62; k.text(s, x - 1, yy, 2, .28, a, 16, True, align=C); k.text(s, x - 1, yy + .29, 2, .28, ["start", "5 minutes’ walk", "shade and seats", "wide and open", "quiet and bright", "meet and rest"][i], 12, align=C)

def timeline(k, s):
    d = [("Jan", "Site visit"), ("Mar", "First sketches"), ("May", "Public meeting"), ("Aug", "Final plan"), ("Oct", "Permission"), ("Dec", "Work starts")]; k.line(s, X0, 4.0, X1, 4.0, MAIN, 4)
    for i, (a, b) in enumerate(d):
        x = X0 + .95 + i * 2.12; up = i % 2 == 0; k.line(s, x, 4.0, x, 2.75 if up else 5.25, MAIN, 1.5); k.dot(s, x - .16, 3.84, .32, HI if i == 2 else STRONG, line=WHITE, lw=2)
        bx = k.box(s, x - .92, 1.75 if up else 5.25, 1.84, 1.0, HIP if i == 2 else SAND); k.label(bx, [[(a, True, 16)], [(b, False, 12)]])

def gantt(k, s):
    for m in range(12): k.text(s, 3.2 + m * .81, 1.5, .81, .28, f"M{m + 1}", 12, True, align=C)
    for m in range(13): k.line(s, 3.2 + m * .81, 1.85, 3.2 + m * .81, 6.0, SOFT, 1)
    d = [("search", "Study", 0, 2, MAIN), ("pencil-ruler", "Design", 1.5, 3, MAIN), ("stamp" if False else "badge-check", "Permission", 4, 2, SOFT), ("hammer", "Building work", 6, 5, STRONG), ("armchair", "Furniture", 10, 1.5, MAIN)]
    for i, (ic, a, st, ln, c) in enumerate(d):
        y = 2.0 + i * .8; k.badge(s, ic, X0, y, .5, MAIN); k.text(s, 1.12, y, 2.0, .5, a, 14, True, anchor=MID); k.box(s, 3.2 + st * .81, y + .09, ln * .81, .32, c)
    k.shape(s, S.DIAMOND, 3.2 + 11.5 * .81 + .05, 5.27, .3, .3, HI); k.text(s, X0, 6.2, 9, .28, "Teal diamond: opening day. M means month.", 12)

def now_next_later(k, s):
    for i, (a, b, items, c) in enumerate([("Now", "this month", ["Fix the roof leak", "Count visitors", "Ask for funds"], HI), ("Next", "in three months", ["Order furniture", "Train two helpers", "Plan the opening"], MAIN), ("Later", "next year", ["Add solar panels", "Open on Sundays", "Build the garden"], SOFT)]):
        x = X0 + i * 4.25; h = k.box(s, x, 1.55, 3.99, .85, c); k.label(h, [[(a, True, 18), ("  " + b, False, 12)]]); k.box(s, x, 2.4, 3.99, 4.1, SAND)
        for j, t in enumerate(items): q = k.box(s, x + .25, 2.7 + j * 1.2, 3.49, .95, WHITE); k.label(q, t, 14)

def pyramid(k, s):
    d = [("Dream", "A place people are proud of"), ("Comfort", "Light, air and shade"), ("Use", "Rooms that fit daily life"), ("Safety", "Strong, dry and easy to leave")]; cx = 3.9; H = 4.9
    for i, (a, b) in enumerate(d):
        y = 1.55 + i * H / 4; t, u = i / 4 * 3.1, (i + 1) / 4 * 3.1; pts = [(cx - t, y), (cx + t, y), (cx + u, y + H / 4 - .06), (cx - u, y + H / 4 - .06)]
        if i == 0: pts = pts[1:]
        k.curve(s, pts + [pts[0]], None, 0, True, [HI, SOFT, MAIN, STRONG][i]); k.text(s, cx - 1.2, y + (.5 if i == 0 else .4), 2.4, .4, a, 16, True, align=C, anchor=MID)
        k.line(s, cx + u - .2, y + .62, 7.6, y + .62, LINE, 1, True); k.text(s, 7.8, y + .42, 5.1, .4, b, 14, anchor=MID)

def funnel(k, s):
    d = [("40 sites", "seen on the map"), ("15 sites", "close to a bus stop"), ("5 sites", "big enough"), ("1 site", "chosen")]; cx = 4.3
    for i, (a, b) in enumerate(d):
        t, u = 3.6 - i * .78, 3.6 - (i + 1) * .78; y = 1.6 + i * 1.24; k.curve(s, [(cx - t, y), (cx + t, y), (cx + u, y + 1.16), (cx - u, y + 1.16), (cx - t, y)], None, 0, True, [SAND, SOFT, MAIN, HI][i])
        k.text(s, cx - 1.3, y + .33, 2.6, .5, a, 18, True, align=C, anchor=MID); k.fact(s, ["map", "bus", "ruler", "circle-check"][i], 8.7, y + .22, 4.2, b.capitalize(), ["Start wide", "People must reach it easily", "At least 800 sq m", "Best score on cost and access"][i], HI if i == 3 else MAIN)

def hub(k, s):
    cx, cy = 6.7, 4.05; d = [("school", "School"), ("bus", "Bus stop"), ("store", "Market"), ("trees", "Park"), ("hospital", "Clinic"), ("house", "Homes")]
    for i, (ic, a) in enumerate(d):
        t = math.radians(-90 + i * 60); x, y = cx + 3.6 * math.cos(t), cy + 1.95 * math.sin(t); k.line(s, cx, cy, x, y, MAIN, 2); k.dot(s, x - .52, y - .52, 1.04, WHITE); k.badge(s, ic, x - .45, y - .45, .9, MAIN)
        k.text(s, x + .62 if i in (0, 1, 2, 3) else x - 2.62, y - .28, 2, .56, [[(a, True, 16)], [(["2 min", "4 min", "6 min", "5 min", "9 min", "1 min"][i] + " away", False, 12)]], align=L if i in (0, 1, 2, 3) else R, anchor=MID)
    k.dot(s, cx - .95, cy - .95, 1.9, HI, line=WHITE, lw=4); k.icon(s, "library", cx - .35, cy - .6, .7); k.text(s, cx - .8, cy + .2, 1.6, .3, "Library", 16, True, align=C)

def venn(k, s):
    for i, (x, y, c, a) in enumerate([(2.2, 1.5, MAIN, "People want it"), (4.0, 1.5, HI, "We can pay for it"), (3.1, 3.0, SOFT, "We can build it")]):
        o = k.dot(s, x, y, 3.3, c); o._element.find(".//" + P + "spPr/" + A + "solidFill")[0].append(etree.fromstring(f'<a:alpha {NSD} val="65000"/>'))
    k.text(s, 2.4, 2.45, 1.5, .6, "People want it", 14, True, align=C); k.text(s, 5.6, 2.45, 1.5, .6, "We can pay for it", 14, True, align=C); k.text(s, 3.9, 5.2, 1.7, .6, "We can build it", 14, True, align=C); k.text(s, 4.15, 3.35, 1.2, .6, "Our project", 14, True, align=C)
    for i, (ic, a, b) in enumerate([("heart", "People want it", "8 of 10 families asked for it"), ("coins", "We can pay for it", "Rs 4.2 Cr, from three sources"), ("hammer", "We can build it", "Simple brick building, local teams")]): k.fact(s, ic, 8.4, 2.0 + i * 1.4, 4.5, a, b, [MAIN, HI, MAIN][i], .76)

def before_after(k, s):
    for i, (a, items, c, b) in enumerate([("Before", [("x", "No quiet place to read"), ("x", "Nearest library is 6 km away"), ("x", "Empty plot full of waste")], SAND, MAIN), ("After", [("check", "120 reading seats"), ("check", "10 minutes’ walk from most homes"), ("check", "A garden open to all")], HIP, HI)]):
        x = X0 + i * 6.62; k.box(s, x, 1.55, 5.87, 4.95, c); k.text(s, x + .35, 1.8, 5, .4, a, 20, True)
        for j, (ic, t) in enumerate(items): k.badge(s, ic, x + .35, 2.6 + j * 1.2, .7, b); k.text(s, x + 1.25, 2.6 + j * 1.2, 4.4, .7, t, 14, anchor=MID)
    k.dot(s, 6.3, 3.6, .84, STRONG, line=WHITE, lw=4); k.icon(s, "arrow-right", 6.51, 3.81, .42)

def bench(k, s):
    k.text(s, 3.6, 1.5, 3, .28, "Our number", 12, True); k.text(s, 6.45, 1.5, 3.0, .28, "Similar projects = 100%", 12, True, align=C)
    for i, (ic, a, v, t, u) in enumerate([("indian-rupee", "Cost per sq m", 92, "Rs 49,000 against Rs 53,000", "Two similar libraries"), ("ruler", "Area per person", 88, "0.7 sq m against 0.8", "State norm"), ("calendar", "Building time", 96, "14 months against 14.6", "Average of three projects"), ("zap", "Energy use", 108, "65 units against 60", "Efficient public building")]):
        y = 2.05 + i * 1.13; f = v <= 100; k.badge(s, ic, X0, y, .62, MAIN if f else HI); k.text(s, 1.3, y, 2.2, .62, a, 14, True, anchor=MID); k.box(s, 3.6, y + .08, 5.0, .46, SAND); b = k.box(s, 3.6, y + .08, 4.35 * v / 100, .46, MAIN if f else HI); k.label(b, f"{v}%", 14, align=L, inset=.12)
        k.text(s, 9.0, y - .02, 3.9, .3, t, 14, True); k.text(s, 9.0, y + .3, 3.9, .3, u, 12)
    k.line(s, 7.95, 1.85, 7.95, 6.4, INK, 1.5, True)

def matrix(k, s):
    cells = [("Do first", "High value, easy", HI), ("Plan well", "High value, hard", MAIN), ("Do if time allows", "Low value, easy", SOFT), ("Leave out", "Low value, hard", SAND)]
    for i, (a, b, c) in enumerate(cells): q = k.box(s, 2.0 + (i % 2) * 5.2, 1.55 + (i // 2) * 2.25, 5.05, 2.1, c); k.label(q, [[(a, True, 18)], [(b, False, 12)]])
    k.line(s, 1.75, 6.05, 1.75, 1.55, GREY, 2, arrow=True); k.line(s, 1.75, 6.05, 12.4, 6.05, GREY, 2, arrow=True)
    k.text(s, .47, 3.55, 1.15, .5, "Value to people", 12, True, align=R); k.text(s, 6, 6.18, 3, .28, "Effort needed", 12, True, align=C)

def swot(k, s):
    d = [("thumbs-up", "Strengths", ["Close to a school", "Land is already ours"], HIP, HI), ("triangle-alert", "Weaknesses", ["Small plot", "Noisy road on one side"], SAND, MAIN), ("sun", "Opportunities", ["New bus route next year", "City wants more libraries"], SAND, MAIN), ("cloud-rain", "Threats", ["Costs may rise", "Floods in heavy rain"], SAND, MAIN)]
    for i, (ic, a, it, c, b) in enumerate(d):
        x, y = X0 + (i % 2) * 6.345, 1.5 + (i // 2) * 2.55; k.box(s, x, y, 6.145, 2.35, c); k.badge(s, ic, x + .3, y + .3, .8, b); k.text(s, x + 1.35, y + .35, 4.5, .35, a, 16, True); k.text(s, x + 1.35, y + .85, 4.5, 1.2, it, 12, spacing=6)

def risks(k, s, n=4):
    d = [("cloud-rain", "Heavy rain stops work", "Build the roof before June"), ("trending-up", "Costs go up", "Keep 10% extra money aside"), ("users", "Few people come", "Plan events with the school"), ("clock", "Permission is late", "Apply three months early")]; out = []
    for i, (ic, a, b) in enumerate(d[:n]):
        w = (CW - .18 * (n - 1)) / n; x = X0 + i * (w + .18); bg = k.box(s, x, 2.05, w, 4.45, HIP if i == 0 else SAND); k.dot(s, x + w / 2 - .56, 1.43, 1.12, WHITE); o = k.badge(s, ic, x + w / 2 - .49, 1.5, .98, HI if i == 0 else MAIN)
        k.text(s, x + .15, 2.75, w - .3, .6, a, 16, True, align=C); k.shape(s, S.DOWN_ARROW, x + w / 2 - .17, 3.65, .34, .36, HI if i == 0 else MAIN); q = k.box(s, x + .15, 4.25, w - .3, 2.05, WHITE); k.label(q, [[("What we will do", True, 12)], [(b, False, 12)]]); out.append((bg, o))
    return out

def temple(k, s):
    k.curve(s, [(X0, 2.3), (6.715, 1.45), (X1, 2.3), (X0, 2.3)], None, 0, True, HIP); b = k.box(s, X0, 2.3, CW, .65, HI); k.label(b, "Decision: can we start building in March?", 16)
    for i, (ic, a, t) in enumerate([("badge-check", "Permission", "All papers signed"), ("coins", "Money", "Rs 4.2 Cr in the bank"), ("hard-hat", "Builder", "Contract agreed"), ("users", "People", "Neighbours support it"), ("map-pin", "Site", "Plot is clear")]):
        w = (CW - .72) / 5; x = X0 + i * (w + .18); k.box(s, x, 3.05, w, 3.0, SAND); k.badge(s, ic, x + w / 2 - .42, 3.25, .84); k.text(s, x + .1, 4.3, w - .2, .3, a, 16, True, align=C); k.text(s, x + .1, 4.7, w - .2, .8, t, 12, align=C)
    k.box(s, X0, 6.15, CW, .22, MAIN)

def flow(k, s):
    a = k.box(s, X0, 1.7, 2.7, 2.1, MAIN); k.label(a, [[("City", True, 16)], [("gives land and Rs 2 Cr", False, 12)]]); b = k.box(s, X0, 4.3, 2.7, 2.1, HI); k.label(b, [[("Donors", True, 16)], [("give Rs 1.5 Cr", False, 12)]])
    m = k.box(s, 5.3, 2.7, 2.9, 2.7, SOFT); k.label(m, [[("Library trust", True, 16)], [("holds the money and runs the building", False, 12)]])
    for y, t in ((2.75, "Rs 2 Cr"), (5.35, "Rs 1.5 Cr")): k.line(s, 3.25, y, 5.22, 3.4 if y < 4 else 4.7, STRONG, 2, arrow=True); k.text(s, 3.5, y - .5 if y < 4 else y + .12, 1.5, .28, t, 12, True, align=C)
    for i, (ic, t, v) in enumerate([("hammer", "Builder", "Rs 3 Cr"), ("armchair", "Furniture", "Rs 30 lakh"), ("book", "Books", "Rs 20 lakh")]):
        y = 1.7 + i * 1.65; k.box(s, 10.2, y, 2.76, 1.4, SAND); k.badge(s, ic, 10.4, y + .34, .7); k.text(s, 11.25, y + .36, 1.65, .3, t, 14, True); k.text(s, 11.25, y + .7, 1.6, .3, v, 12); k.line(s, 8.28, 4.05, 10.12, y + .7, STRONG, 2, arrow=True)

def org(k, s):
    k.line(s, 6.715, 2.5, 6.715, 3.05, LINE, 1.5); k.line(s, 2.35, 3.05, 11.08, 3.05, LINE, 1.5); t = k.box(s, 5.2, 1.55, 3.03, .95, HI); k.label(t, [[("Project lead", True, 16)], [("Name", False, 12)]])
    for i, (a, sub) in enumerate([("Design", ["Drawings", "Model"]), ("Money", ["Costs", "Funding"]), ("People", ["Survey", "Meetings"])]):
        x = .85 + i * 4.365; k.line(s, x + 1.5, 3.05, x + 1.5, 3.4, LINE, 1.5); b = k.box(s, x, 3.4, 3.0, .9, MAIN); k.label(b, [[(a, True, 16)], [("Name", False, 12)]])
        for j, u in enumerate(sub): k.line(s, x + .2, 4.3, x + .2, 5.05 + j * .9, LINE, 1.5); k.line(s, x + .2, 5.05 + j * .9, x + .5, 5.05 + j * .9, LINE, 1.5); q = k.box(s, x + .5, 4.7 + j * .9, 2.5, .7, SAND); k.label(q, u, 12, False)

def tree(k, s):
    a = k.box(s, X0, 3.5, 2.6, 1.1, MAIN); k.label(a, "Is the plot close to a bus stop?", 14)
    for i, (y, t, b) in enumerate([(2.2, "Yes", "Is it bigger than 800 sq m?"), (5.2, "No", "Leave it out")]):
        k.line(s, 3.07, 4.05, 4.72, y + .45, GREY, 1.5, arrow=True); k.text(s, 3.3, y + (.35 if i == 0 else -.1), .8, .28, t, 12, True); q = k.box(s, 4.8, y, 2.7, .95, [MAIN, SAND][i]); k.label(q, b, 14)
    for i, (y, t, b) in enumerate([(1.55, "Yes", "Visit the site"), (3.1, "No", "Keep as a second choice")]):
        k.line(s, 7.5, 2.68, 9.22, y + .47, GREY, 1.5, arrow=True); k.text(s, 7.8, y + (.35 if i == 0 else -.12), .8, .28, t, 12, True); q = k.box(s, 9.3, y, 3.2, .95, [HI, SOFT][i]); k.label(q, b, 14)

def progress(k, s):
    for i, (ic, a, v) in enumerate([("drafting-compass", "Drawings", 100), ("badge-check", "Permission", 75), ("coins", "Funds", 86), ("hammer", "Building work", 20), ("book", "Books", 5)]):
        y = 1.65 + i * 1.0; k.badge(s, ic, X0, y, .62, HI if v == 100 else MAIN); k.text(s, 1.35, y, 2.4, .62, a, 14, True, anchor=MID); k.box(s, 3.9, y + .16, 7.9, .3, SAND); k.box(s, 3.9, y + .16, 7.9 * v / 100, .3, HI if v == 100 else MAIN); k.text(s, 11.95, y, 1.0, .62, f"{v}%", 16, True, anchor=MID)

def ring(k, s, x, y, d, v, color=MAIN, name=None, size=28):
    """A progress ring. v from 1 to 99. Edit it in PowerPoint with the two yellow handles."""
    k.shape(s, S.DONUT, x, y, d, d, SAND).adjustments[0] = .13
    a = k.shape(s, S.BLOCK_ARC, x, y, d, d, color, name=name); end = -90 + 360 * v / 100
    g = a._element.find(".//" + A + "prstGeom"); av = g.find(A + "avLst")
    for e in list(av): av.remove(e)
    for n, val in (("adj1", 270 * 60000), ("adj2", int((end % 360) * 60000)), ("adj3", 13000)): q = etree.SubElement(av, A + "gd"); q.set("name", n); q.set("fmla", f"val {val}")
    t = k.text(s, x, y, d, d, f"{v}%", size, True, align=C, anchor=MID); return a, t

def rings(k, s):
    for i, (v, a, b) in enumerate([(80, "Families in favour", "of 400 asked"), (86, "Money collected", "of Rs 4.2 Cr"), (35, "Roof area", "covered with solar"), (20, "Work finished", "on site")]):
        x = X0 + i * 3.2; ring(k, s, x + .25, 1.8, 2.4, v, HI if i == 0 else MAIN); k.text(s, x, 4.5, 2.9, .3, a, 16, True, align=C); k.text(s, x, 4.87, 2.9, .3, b, 12, align=C)

def people(k, s):
    k.text(s, X0, 1.6, 12, .45, "7 of 10 people walk to the library", 20, True)
    for i in range(10): k.badge(s, "user", X0 + i * 1.255, 2.45, 1.12, HI if i < 7 else SAND)
    k.text(s, X0, 3.95, 12, .45, "3 of 10 come with a child", 20, True)
    for i in range(10): k.badge(s, "baby" if i < 3 else "user", X0 + i * 1.255, 4.8, 1.12, MAIN if i < 3 else SAND)

def ranking(k, s):
    for i, (a, b) in enumerate([("Quiet reading space", "asked for by 82% of people"), ("Good light", "asked for by 74%"), ("Children’s corner", "asked for by 61%"), ("Free internet", "asked for by 55%"), ("A place to eat", "asked for by 38%")]):
        y = 1.55 + i * 1.0; k.box(s, X0, y, CW, .85, HIP if i == 0 else SAND); o = k.dot(s, X0 + .2, y + .13, .58, HI if i == 0 else MAIN); k.label(o, str(i + 1), 18, inset=0); k.text(s, X0 + 1.05, y, 5.2, .85, a, 16, True, anchor=MID); k.text(s, 7.0, y, 5.7, .85, b, 12, anchor=MID)

def site_plan(k, s, x=X0, y=1.5, w=7.6, h=5.05, pins=True):
    """A simple drawn map. Replace it with your own plan or a screenshot of a map, then keep the pins."""
    f = lambda a, b, c, d, col: k.box(s, x + a * w, y + b * h, c * w, d * h, col)
    f(0, 0, 1, 1, SAND); f(0, .44, 1, .09, WHITE); f(.42, 0, .07, 1, WHITE)
    for a, b, c, d in ((.04, .07, .14, .14), (.22, .07, .15, .3), (.04, .26, .14, .12), (.04, .6, .33, .12), (.04, .78, .15, .15), (.23, .78, .14, .15), (.78, .6, .18, .33), (.54, .78, .18, .15)): f(a, b, c, d, SOFT)
    f(.54, .07, .42, .3, HIP); f(.54, .6, .18, .13, STRONG)
    if pins:
        for i, (a, b, c) in enumerate(((.63, .55, STRONG), (.75, .16, HI), (.29, .16, MAIN))): q = k.shape(s, S.TEAR, x + a * w - .22, y + b * h - .3, .44, .44, c, line=WHITE, lw=2); q.rotation = 135; k.text(s, x + a * w - .22, y + b * h - .3, .44, .44, str(i + 1), 12, True, align=C, anchor=MID)

def map_pins(k, s):
    site_plan(k, s)
    for i, (a, b, c) in enumerate([("Our site", "900 sq m, next to the main road", STRONG), ("Park", "Shade and open space, 2 minutes away", HI), ("School", "600 children, 4 minutes away", MAIN)]):
        y = 1.8 + i * 1.5; o = k.dot(s, 8.6, y, .62, c); k.label(o, str(i + 1), 16, inset=0); k.text(s, 9.4, y, 3.5, .3, a, 16, True); k.text(s, 9.4, y + .32, 3.5, .5, b, 12)

def quote(k, s):
    k.box(s, X0, 1.7, CW, 4.5, SOFT); k.text(s, 1.1, 1.75, 1.5, 1.4, "“", 96, True, NAVY); k.text(s, 2.3, 2.6, 9.4, 1.5, "I want a place where my children can read after school, close to home.", 28, True, anchor=MID); k.badge(s, "user", 2.3, 4.6, .8); k.text(s, 3.3, 4.6, 8, .8, [[("Parent, age 34", True, 14)], [("Interview on site (sample)", False, 12)]], anchor=MID)

def status(k, s):
    for i, (a, b, c, ic) in enumerate([("Site survey", "Finished on 4 March", HI, "check"), ("Public meeting", "Finished; 85 people came", HI, "check"), ("Permission", "Waiting for one signature", MAIN, "clock"), ("Builder’s contract", "Two prices received, one missing", MAIN, "clock"), ("Furniture", "Not started", SAND, "minus")]):
        y = 1.55 + i * 1.0; k.box(s, X0, y, CW, .85, SAND if c != SAND else WHITE, line=None if c != SAND else LINE); k.badge(s, ic, X0 + .18, y + .12, .6, c); k.text(s, X0 + 1.05, y, 4.5, .85, a, 16, True, anchor=MID); k.text(s, 6.1, y, 4.2, .85, b, 12, anchor=MID); q = k.box(s, 10.9, y + .22, 1.85, .42, c if c != SAND else SOFT); k.label(q, {"check": "Done", "clock": "In progress", "minus": "Not started"}[ic], 12)

def rings_map(k, s):
    cx, cy = 4.0, 4.05
    for d, c in ((5.0, SAND), (3.5, SOFT), (2.0, MAIN)): k.dot(s, cx - d / 2, cy - d / 2, d, c, line=WHITE, lw=2)
    k.text(s, cx - .9, cy - .3, 1.8, .6, "Users", 16, True, align=C, anchor=MID); k.text(s, cx - 1, cy - 1.52, 2, .3, "Neighbours", 14, True, align=C); k.text(s, cx - 1, cy - 2.28, 2, .3, "City", 14, True, align=C)
    for i, (ic, a, b) in enumerate([("users", "Users: work with them", "Children, students, older residents"), ("house", "Neighbours: keep them informed", "Families and shops on the street"), ("landmark", "City: ask them early", "Land, permission and money")]): k.fact(s, ic, 7.6, 1.9 + i * 1.5, 5.2, a, b, [MAIN, SOFT, SAND][i], .8)

def options(k, s):
    for i, (a, b, v, c) in enumerate([("Option A", "Repair the old hall", "yny", SAND), ("Option B", "Build on our own plot", "yyy", HIP), ("Option C", "Rent a shop", "nyn", SAND)]):
        x = X0 + i * 4.25; k.box(s, x, 1.55, 3.99, 4.95, c); k.text(s, x + .3, 1.75, 3.4, .35, a, 18, True); k.text(s, x + .3, 2.15, 3.4, .3, b, 12)
        for j, (t, z) in enumerate(zip(["Low cost", "Enough space", "Long-term use"], v)): k.badge(s, "check" if z == "y" else "x", x + .3, 2.8 + j * .85, .56, HI if z == "y" else SOFT); k.text(s, x + 1.05, 2.8 + j * .85, 2.7, .56, t, 14, anchor=MID)
        q = k.box(s, x + .3, 5.6, 3.39, .6, HI if i == 1 else WHITE); k.label(q, ["Second choice", "Our choice", "Not chosen"][i], 14)

def decision_bar(k, s):
    number_cards(k, s, [("users", "1,200", "People a month", "from the first year"), ("indian-rupee", "Rs 4.2 Cr", "Total cost", "Rs 60 lakh still needed"), ("calendar", "March", "Start date", "if we agree today")], 1.55, 2.5)
    b = k.box(s, X0, 4.4, CW, 1.1, MAIN); k.label(b, "We ask you to agree today: Rs 60 lakh, so that work can start in March", 20)
    k.text(s, X0, 5.75, CW, .3, "Say the ask in one line. Give the amount, the date and the reason.", 12, align=C)
