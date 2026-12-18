"""Build the full library deck. Run twice (make.sh does this) so the zoom pictures show the finished slides."""
import sys
from parts import *
from icon_sets import SETS
OUT, RENDER = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None); AS = os.path.join(HERE, "..", "assets")
k = Kit(); k.group = "Group 00"
ITEMS = [("Basics", "Page, fonts, colours and order"), ("Slide layouts", "Ready slides to fill in"), ("Infographics", "Pictures that explain ideas"), ("Charts and tables", "Numbers made easy to see"),
         ("Icons", "331 icons and how to use them"), ("Motion and links", "Morph, animation, zoom and links"), ("Do’s and don’ts", "Good and bad slides, side by side"), ("Final check", "Before you submit and present")]
ICONS = ["ruler", "layout-grid", "shapes", "chart-column", "sparkles", "move", "list-checks", "circle-check"]
MSG = ["Learn five things first: the page, the fonts, the colours, the spacing and the order of slides", "Pick a layout, then click and type. Everything is already in the right place", "Find the picture that fits your idea, copy the slide and change the words",
       "Choose the chart by the question you want to answer", "Use one icon for one idea, and keep the same icon in the whole deck", "Move something only when the movement explains something", "Look at each pair, then check your own slides", "Use these lists the night before you submit"]
reg, div, trans = {}, [], {}

def note(use, edit, do, dont): return f"USE IT WHEN: {use}\n\nHOW TO EDIT: {edit}\n\nDO: {do}\n\nDON’T: {dont}"
def lib(key, title, use, dont, edit="Copy the slide, then change the words, icons and numbers. Delete the kit note at the bottom.", do="Keep the sizes, colours and spacing as they are.", source="Sample content, not real data", layout="Title only", strip=True):
    s = k.slide(title, layout, source, notes=note(use, edit, do, dont))
    if strip:
        b = k.box(s, X0, 6.7, CW, .28, WHITE, line=LINE, lw=.75, name="KIT NOTE (delete me)"); k.label(b, [[("Use when: ", True, 10), (use + "   ", False, 10), ("Don’t: ", True, 10), (dont, False, 10)]], 10, align=L)
    reg[key] = s; return s
def section(i): k.section = ITEMS[i][0]; s = divider(k, i, ITEMS, ICONS[i], MSG[i], i == 6); div.append(s); trans[s.slide_id] = "push"; return s
def steps(s, items, cols=3, y=1.55, h=2.4, hi=None):
    w = (CW - .2 * (cols - 1)) / cols
    for i, (a, b) in enumerate(items):
        x, yy = X0 + (i % cols) * (w + .2), y + (i // cols) * (h + .2); k.box(s, x, yy, w, h, HIP if i == hi else SAND); o = k.dot(s, x + .22, yy + .24, .56, HI if i == hi else MAIN); k.label(o, str(i + 1), 16, inset=0)
        k.text(s, x + .95, yy + .24, w - 1.1, .56, a, 16, True, anchor=MID); k.text(s, x + .95, yy + .9, w - 1.15, h - 1.0, b, 12, spacing=4)

# ================================================================== opening
cov = cover(k, "Studio Template Kit", "A shared library of slides, icons, charts and motion for the whole class", ("Copy what you need", "Change the words", "Keep the format"), "Made for everyone in the studio", "All text and numbers in this file are samples")
contents = k.slide(layout="Contents or divider")
k.section = "Start here"
s = lib("start", "Start here: six steps from this file to your own deck", "you open the kit for the first time", "work inside this library file. Work in the starter file", source="Studio Template Kit")
steps(s, [("Install the font", ["Product Sans. If you do not have it, use the Google Sans files: fonts folder and starter."]), ("Open the starter file", ["Open a Studio_Starter .potx file. It makes a new deck and keeps the template safe."]), ("Write your story first", ["Write only the slide titles.", "Read them in order. They should tell the full story."]),
          ("Copy from this library", ["Find a slide here and copy it.", "Paste with ‘Use Destination Theme’."]), ("Change words and numbers", ["Click and type. Right-click a chart > Edit Data.", "Group number: Ctrl + H, replace ‘Group 00’ on all slides."]), ("Run the final check", ["Use the last section of this file, and play the full show once."])], hi=5)
idx1 = lib("find", "Find the right slide: start from what you want to show", "you know your message but not the picture", "choose a picture first and then look for something to say", source="Studio Template Kit")
idx2 = lib("find2", "Find the right slide: numbers, motion and checks", "you need a chart, a morph or a checklist", "use a chart when one number is enough", source="Studio Template Kit")
s = lib("order", "A good deck answers the main question early, then proves it", "you plan the order of your slides", "keep the answer for the last slide", source="Studio Template Kit")
for i, (ic, a, b) in enumerate([("image", "Cover", "Project, group, names"), ("list", "Contents", "Four to six parts"), ("star", "Summary", "Your full answer on one slide"), ("folder-open", "Parts", "A divider, then proof slides"), ("shield-alert", "Risks", "What could go wrong"), ("goal", "Ask", "What you want people to agree to"), ("message-circle", "Questions", "Thank you and back-up slides")]):
    x = X0 + i * 1.8; k.badge(s, ic, x + .35, 2.1, 1.0, HI if i == 2 else MAIN); k.text(s, x, 3.3, 1.7, .3, a, 16, True, align=C); k.text(s, x, 3.65, 1.7, .9, b, 12, align=C)
    if i < 6: k.icon(s, "chevrons-right", x + 1.47, 2.45, .3)
b = k.box(s, X0, 5.0, CW, 1.3, SAND); k.label(b, [[("Test: ", True, 16), ("read only the titles, one after another. If they tell the story, the order is right.", False, 16)]], 16)

# ================================================================== 1 basics
section(0)
s = lib("anatomy", "Every content slide has the same seven parts", "you build or check any slide", "move these parts. They are in the same place on every slide", source="Studio format")
x, y, w, h = X0, 1.5, 8.9, 5.0; k.box(s, x, y, w, h, WHITE, line=LINE); q = w / 13.333
def mini(a, b_, c, d, col, **kw): return k.box(s, x + a * q, y + b_ * q, c * q, d * q, col, **kw)
mini(.25, .2, 4, .22, SOFT); k.line(s, x + .25 * q, y + .5 * q, x + 13.1 * q, y + .5 * q, LINE); mini(.47, .66, 1.6, .16, SAND); mini(.47, .9, 8.5, .26, MAIN); mini(.47, 1.5, 12.4, 5.1, HIP); k.line(s, x + .25 * q, y + 7.05 * q, x + 13.1 * q, y + 7.05 * q, LINE); mini(.35, 7.15, 5, .12, SAND); mini(.35, 7.32, 6, .12, SOFT); mini(9, 7.15, 4, .12, SAND)
for i, (a, b_) in enumerate([(4.6, .3), (2.5, .74), (9.4, 1.03), (6.7, 4.0), (5.7, 7.2), (6.8, 7.38), (8.6, 7.2)]): o = k.dot(s, x + a * q - .14, y + b_ * q - .14, .3, STRONG); k.label(o, str(i + 1), 12, inset=0)
for i, (a, b_) in enumerate([("Header", "Logo, studio name and term"), ("Section name", "Grey capitals, size 12"), ("Title", "Your message, size 16"), ("Content area", "Everything you add goes here"), ("Faculty and TA", "Already in the slide master"), ("Source", "Where each fact or picture is from"), ("Group and slide number", "The number changes by itself")]):
    yy = 1.5 + i * .72; o = k.dot(s, 9.65, yy, .42, STRONG); k.label(o, str(i + 1), 14, inset=0); k.text(s, 10.2, yy - .05, 2.8, .6, [[(a, True, 14)], [(b_, False, 12)]])
s = lib("grid", "Keep all content inside one area, with the same gaps", "you place anything on a slide", "let content touch the header line, the footer line or the edges", source="Studio format")
k.box(s, X0, 1.5, CW, 5.05, None, line=HI, lw=2)
for i in range(12): w = (CW - 11 * .2) / 12; k.box(s, X0 + i * (w + .2), 1.5, w, 5.05, SAND if i % 2 else SOFT)
for i, (a, b_) in enumerate([("Slide", "13.33 × 7.5 inches (16:9)"), ("Content area", "left 0.47, right 12.96, top 1.5, bottom 6.6 inches"), ("Gap between boxes", "0.2 inches, always the same"), ("Space inside boxes", "at least 0.2 inches"), ("Columns", "12 equal columns: use 6 + 6, 4 + 4 + 4 or 8 + 4")]):
    q = k.box(s, 2.6, 1.8 + i * .9, 8.2, .72, WHITE, line=LINE); k.label(q, [[(a + ":  ", True, 16), (b_, False, 14)]], 14)
s = lib("type", "One font, four main sizes: title 16, heading 16, text 12, source 9", "you type anything", "use a second font, or make text smaller to fit more words", source="Studio format")
k.table(s, X0, 1.55, [2.6, 1.1, 1.5, 3.2, 4.09], [["Text", "Size", "Style", "Colour", "Where"], ["Cover name", "24", "Bold", "Navy 163E64", "Project name on the cover"], ["Slide title", "16", "Bold", "Dark grey 262626", "One sentence at the top"], ["Heading", "16", "Bold", "Navy or dark grey", "Above a chart, list or column"], ["Content text", "12", "Regular", "Dark grey 262626", "Captions, lists, tables, chart labels"], ["Key number", "18 to 28", "Bold", "Dark grey 262626", "The one number people must remember"], ["Section name", "12", "Bold capitals", "Grey 7F7F7F", "Above the title"], ["Note under content", "10", "Regular", "Dark grey 262626", "Short notes only"], ["Source", "9", "Regular", "Grey 7F7F7F", "Footer, after ‘Source/Figure’"]], row_h=.42)
k.text(s, X0, 5.6, CW, .9, [[("Font: ", True, 14), ("Product Sans. If it is not on your computer, install Google Sans (free, fonts folder) and use the Google Sans starter.", False, 14)], [("Change the font in a finished deck: ", True, 12), ("Home > Replace > Replace Fonts. Then check every slide, because lines may break in a new place.", False, 12)]], spacing=6)
def swatches(s, pal, y, h, theme=False):
    for i, (n, hx, use) in enumerate(pal):
        w = (CW - .2 * (len(pal) - 1)) / len(pal); x = X0 + i * (w + .2); k.box(s, x, y, w, h, [MAIN, SOFT, STRONG, SAND, HI, HIP][i] if theme else RGBColor.from_string(hx)); k.text(s, x, y + h + .1, w, .28, n, 14, True); k.text(s, x, y + h + .38, w, .28, "#" + hx, 12); k.text(s, x, y + h + .68, w, .8, use, 12)
s = lib("colour", "Six soft colours, each with one job", "you colour a shape or chart", "add a new colour, or use teal for decoration", "Use the theme colours in the colour menu. Do not type colour codes, so that the palette can change later.", source="Kit palette: Orange (default)")
swatches(s, [("Main", "FFB586", "Most shapes, bars and icon circles"), ("Soft", "FFE2CF", "Quiet areas and second bars"), ("Strong", "FF8A52", "Totals, or one strong point"), ("Sand", "F4F0EB", "Cards and table rows"), ("Highlight", "5DB7B5", "The ONE thing to look at"), ("Pale highlight", "D6EDEC", "Background of the highlighted card")], 1.55, 1.6, True)
k.box(s, X0, 5.0, 1.0, .5, INK); k.text(s, 1.65, 5.0, 4.5, .5, [[("Text 262626. ", True), ("All text, on every colour", False)]], 12, anchor=MID); k.box(s, 6.8, 5.0, 1.0, .5, NAVY); k.text(s, 8.0, 5.0, 4.9, .5, [[("Navy 163E64. ", True), ("Header, numbers and headings", False)]], 12, anchor=MID)
k.box(s, X0, 5.75, 1.0, .5, WHITE, line=LINE); k.text(s, 1.65, 5.75, 4.5, .5, [[("White FFFFFF. ", True), ("Background of every slide", False)]], 12, anchor=MID); k.box(s, 6.8, 5.75, 1.0, .5, GREY); k.text(s, 8.0, 5.75, 4.9, .5, [[("Grey 656565. ", True), ("Footer and quiet text", False)]], 12, anchor=MID)
s = lib("share", "Keep colour quiet: mostly white, some soft colour, one highlight", "a slide looks too busy", "highlight more than one thing on a slide", source="Studio Template Kit")
for x, w, c, t in ((0, .6, WHITE, "60% white"), (.6, .3, SOFT, "30% soft and sand"), (.9, .08, MAIN, "8% main"), (.98, .02, HI, "")): b = k.box(s, X0 + x * CW, 1.6, w * CW, 1.5, c, line=LINE if c == WHITE else None); k.label(b, t, 14)
k.text(s, 10.9, 3.15, 2.06, .3, "2% highlight", 14, True, align=R)
for i, (ic, a, b_, c) in enumerate([("eye", "One highlight for each slide", "Teal shows where to look first. Two teal things means no one knows where to look.", HI), ("repeat", "Same colour, same meaning", "If teal means ‘our choice’ on slide 5, it means ‘our choice’ on slide 20.", MAIN), ("accessibility", "Do not use colour alone", "Add a label, icon or number too. Some people cannot see the difference between colours.", MAIN), ("printer", "Test it in grey", "Print one slide in black and white. You should still be able to read it.", MAIN)]): k.fact(s, ic, X0 + (i % 2) * 6.4, 3.8 + (i // 2) * 1.35, 5.9, a, b_, c, .8)
s = lib("palettes", "Four palettes: choose one for your group and stay with it", "your group wants its own colour", "mix two palettes in one deck", "Design tab > Variants > Colors > Customize, or use the files in the palettes folder.", source="Studio Template Kit, palettes folder")
for i, (n, p) in enumerate(PALETTES.items()):
    y = 1.55 + i * 1.27; k.text(s, X0, y, 2.2, 1.05, n, 16, True, anchor=MID)
    for j, hx in enumerate(p): b = k.box(s, 2.7 + j * 1.72, y, 1.6, 1.05, RGBColor.from_string(hx)); k.label(b, [[(["Main", "Soft", "Strong", "Sand", "Highlight", "Pale"][j], True, 12)], [("#" + hx, False, 12)]])
s = lib("shapes", "Use few shapes, and let each one mean one thing", "you draw anything", "add shadows, 3D, glow or thick outlines", source="Studio Template Kit")
for i, (kind, a, b_) in enumerate([(S.RECTANGLE, "Box", "holds content. No outline, no shadow"), (S.OVAL, "Circle", "holds an icon or a step number"), (S.CHEVRON, "Arrow block", "a step in a process"), (S.DIAMOND, "Diamond", "a key date on a timeline"), (S.DOWN_ARROW, "Small arrow", "problem leads to answer"), (S.DONUT, "Ring", "part of a whole, in %")]):
    x, y = X0 + (i % 3) * 4.25, 1.6 + (i // 3) * 1.75; h = k.shape(s, kind, x, y, 1.3, 1.1, HI if i == 3 else MAIN)
    if i == 5: h.adjustments[0] = .15
    k.text(s, x + 1.55, y, 2.5, 1.1, [[(a, True, 16)], [(b_, False, 12)]], anchor=MID)
for i, (a, kw) in enumerate([("Thin grey line: divides", dict(color=LINE, w=1)), ("Dashed line: a limit or target", dict(color=INK, w=1.5, dash=True)), ("Arrow: something moves", dict(color=STRONG, w=2, arrow=True))]): x = X0 + i * 4.25; k.line(s, x, 5.55, x + 3.6, 5.55, **kw); k.text(s, x, 5.75, 3.9, .3, a, 14)

# ================================================================== 2 layouts
section(1)
s = lib("summary", "Summary: your full answer in six numbers", "you want people to know the answer in one minute", "write long sentences in the cards", "Change the number, the label and the caption. Use the last card for the main problem or ask."); cards_sum = number_cards(k, s)
s = k.slide("Text and picture: explain one place or idea", "Text and picture", "Drawing: sample", notes=note("one picture needs a few words.", "Click the picture frame to add a picture. It is cut to fit, not stretched.", "Use a large, clear picture.", "Use a picture only to fill space.")); reg["textpic"] = s
tf = k.ph(s, 13).text_frame; tf.text = "The site is a corner plot of 900 sq m"
for t in ("Two streets meet here, so the entrance is easy to see", "The school is four minutes away on foot", "The park in the north keeps the air cool", "The plot belongs to the city, so we do not buy land"): p = tf.add_paragraph(); p.text = t
pp = k.ph(s, 14).insert_picture(os.path.join(AS, "sample_building.png")); pp._element.find(".//" + P + "cNvPr").set("descr", "Sample drawing of a small public building")
s = k.slide("Text only: short points with space around them", "Text", "Sample content", notes=note("there is no picture and few points.", "Type in the box. Press Tab for a second level.", "Use four to six points.", "Use this layout often. Try an infographic first.")); reg["text"] = s
tf = k.ph(s, 13).text_frame; tf.text = "We met 400 families in five weeks"
for t in ("Eight of ten families want a library", "Most people would walk there", "Parents ask for evening hours", "Older people ask for seats and shade"): p = tf.add_paragraph(); p.text = t
s = k.slide("Two columns: compare two things side by side", "Two columns", "Sample content", notes=note("you compare two options or show two sides.", "Keep the same number of points in both columns.", "Write the points in the same order.", "Put different kinds of things side by side.")); reg["two"] = s
for i, (a, pts) in enumerate([("Repair the old hall", ["Costs Rs 1.8 Cr", "Ready in six months", "Only 60 seats", "No garden"]), ("Build a new library", ["Costs Rs 4.2 Cr", "Ready in 14 months", "120 seats", "Garden for everyone"])]):
    k.ph(s, 13 + 2 * i).text_frame.text = a; tf = k.ph(s, 14 + 2 * i).text_frame; tf.text = pts[0]
    for t in pts[1:]: p = tf.add_paragraph(); p.text = t
s = k.slide("Three columns: three equal ideas", "Three columns", "Sample content", notes=note("you have exactly three equal ideas.", "Type in each column.", "Keep each column about the same length.", "Split one idea into three to fill the slide.")); reg["three"] = s
for i, (a, pts) in enumerate([("People", ["1,200 visitors a month", "Open to all ages"]), ("Place", ["900 sq m corner plot", "Close to school and bus"]), ("Money", ["Rs 4.2 Cr in total", "Three sources of funds"])]):
    k.ph(s, 13 + 2 * i).text_frame.text = a; tf = k.ph(s, 14 + 2 * i).text_frame; tf.text = pts[0]
    for t in pts[1:]: p = tf.add_paragraph(); p.text = t
CATS, VALS = ["Building", "Furniture", "Books", "Garden", "Fees"], (300, 30, 20, 25, 45)
s = lib("chartfacts", "Chart and facts: building work is most of the cost", "a chart needs two or three short facts beside it", "repeat the chart’s numbers in the facts", "Right-click the chart > Edit Data. Change the colour of one bar to show the main point.")
k.text(s, X0, 1.5, 8, .3, "Cost by part, Rs lakh", 16, True); k.chart(s, CT.COLUMN_CLUSTERED, X0, 1.9, 8.1, 4.6, CATS, {"Cost": VALS}, [MAIN], hi={0: HI}, unit="Rs lakh", vmax=350, label_pos=LP.OUTSIDE_END, alt="Column chart of cost by part: building 300, furniture 30, books 20, garden 25, fees 45 lakh rupees")
k.text(s, 9.1, 1.5, 3.8, .3, "What this tells us", 16, True)
for i, (ic, a, b_) in enumerate([("hammer", "Rs 3 Cr", "goes to building work"), ("receipt-indian-rupee", "Rs 45 lakh", "is for fees and permissions"), ("book", "Rs 20 lakh", "buys the first 8,000 books")]): k.fact(s, ic, 9.1, 2.25 + i * 1.4, 3.85, a, b_, HI if i == 0 else MAIN)
s = k.slide("Full picture: let one good picture speak", "Full picture", "Drawing: sample", notes=note("the picture is the message.", "Click the frame to add your picture.", "Use a picture at least 1,920 pixels wide.", "Write over a busy part of the picture.")); reg["fullpic"] = s
k.ph(s, 14).insert_picture(os.path.join(AS, "sample_plan.png"))._element.find(".//" + P + "cNvPr").set("descr", "Sample site plan")
s = k.slide("Picture row: three pictures with captions", "Picture row", "Drawings: sample", notes=note("you compare places, materials or steps.", "Click each frame to add a picture, then write the caption.", "Take the pictures from the same angle.", "Leave a picture without a caption.")); reg["picrow"] = s
for i, t in enumerate(["The street today: no shade", "The entrance: wide and open", "The garden: seats under trees"]): k.ph(s, 13 + 2 * i).insert_picture(os.path.join(AS, ["sample_building.png", "sample_plan.png"][i % 2])); k.ph(s, 14 + 2 * i).text_frame.text = t
s = lib("lastslide", "Last slide: thank people and repeat what you ask for", "you finish and take questions", "end with only the words ‘Thank you’")
k.text(s, X0, 1.9, 7.5, .6, "Thank you. Any questions?", 28, True, NAVY); k.text(s, X0, 2.7, 7.5, .4, "Our ask: agree to Rs 60 lakh today, so that work can start in March", 16, True); tower(k, s, 9.6, 6.5, .58, .42, .055)
k.text(s, X0, 3.6, 7, .3, "Back-up slides", 16, True)
for i, (ic, a) in enumerate([("calculator", "Costs"), ("ruler", "Areas"), ("calendar", "Time plan"), ("file-text", "Sources")]): k.badge(s, ic, X0 + i * 1.9, 4.2, 1.0); k.text(s, X0 + i * 1.9 - .4, 5.3, 1.8, .3, a, 14, True, align=C)

# ================================================================== 3 infographics
section(2)
IG = [("bignum", big_number, "Big number: make one fact easy to remember", "one number is the whole message", "use it more than twice in a deck"),
 ("pillars", pillars, "Icon cards: show three to five equal parts", "parts are equal and have no order", "use more than five cards"),
 ("iconlist", icon_list, "Icon list: turn a long list into quick facts", "you have six to eight short points", "write more than one line for each point"),
 ("chevrons", chevrons, "Arrow blocks: show the steps of a process", "steps happen one after another", "use for things with no order"),
 ("process", icon_process, "Icon steps: show a process with three or four steps", "each step needs an icon and a line of text", "let the line pass over the icons"),
 ("stairs", stairs, "Stairs: show progress from small to big", "each step builds on the one before", "use when steps are equal"),
 ("cycle", cycle, "Cycle: show something that repeats", "the last step leads back to the first", "use for a process that ends"),
 ("path", curve_path, "Curved path: walk people through a journey", "you show a user’s journey or a route", "use for exact dates. Use a timeline"),
 ("timeline", timeline, "Timeline: show key dates in order", "you have four to eight dates", "put two long texts next to each other"),
 ("gantt", gantt, "Work plan: show what happens when, and for how long", "tasks overlap in time", "show more than eight tasks"),
 ("nownext", now_next_later, "Now, next, later: show a simple plan", "exact dates are not known yet", "fill each column with ten tasks"),
 ("pyramid", pyramid, "Pyramid: show levels, with the base first", "the lower level must exist before the next one", "use for parts of a total. Use a chart"),
 ("funnel", funnel, "Funnel: show how many options became one", "you remove options step by step", "draw sizes that do not match the numbers"),
 ("hub", hub, "Hub: show what is connected to one thing", "many things link to one centre", "connect everything to everything"),
 ("venn", venn, "Overlap circles: show where ideas meet", "the answer is in the middle", "use more than three circles"),
 ("beforeafter", before_after, "Before and after: show the change", "you want people to feel the difference", "compare different things on each side"),
 ("bench", bench, "Compare with others: is our number normal?", "you have a similar project or a standard", "hide the one number that is worse"),
 ("matrix", matrix, "Four boxes: choose what to do first", "you compare on two questions", "leave out the names of the two axes"),
 ("swot", swot, "SWOT: strengths, weaknesses, opportunities, threats", "you study a site or an idea", "write more than three points in a box"),
 ("risks", risks, "Risk and answer: never show a problem alone", "you talk about risks", "list risks without saying what you will do"),
 ("temple", temple, "Pillars: show what must be ready before a decision", "one decision needs several things", "use for a simple list"),
 ("flow", flow, "Flow: show where money, water or people go", "something moves from one place to another", "cross the arrows"),
 ("org", org, "Team chart: show who does what", "you show a team or a structure", "use more than three levels"),
 ("tree", tree, "Decision tree: show how you chose", "yes or no questions lead to an answer", "use more than three questions"),
 ("progress", progress, "Progress bars: show how far each task is", "tasks are measured in %", "use different bar lengths for 100%"),
 ("rings", rings, "Progress rings: show three or four shares", "each number is a share of its own total", "add the rings together"),
 ("people", people, "People icons: make a share feel human", "you want to say ‘7 of 10 people’", "use for exact numbers such as 71.4%"),
 ("ranking", ranking, "Ranked list: show the order of importance", "the order matters", "rank things that are equal"),
 ("map", map_pins, "Map with pins: show where things are", "place matters", "use a map picture without its source"),
 ("stake", rings_map, "Circles of people: show who is closest to the project", "you list the people involved", "use for numbers"),
 ("status", status, "Status list: show what is done and what is not", "you report progress", "hide late tasks"),
 ("options", options, "Compare options: show the choice clearly", "you chose one of two to four options", "make your own choice look better than it is"),
 ("quote", quote, "Quote: let a real person speak", "one sentence says it best", "make up a quote. Say who said it and where"),
 ("ask", decision_bar, "The ask: say exactly what you want", "you need a decision", "end without an ask")]
for key, f, title, use, dont in IG: f(k, lib(key, title, use, dont))

# ================================================================== 4 charts
section(3)
s = lib("chooser", "Choose the chart by the question you want to answer", "you have numbers to show", "choose a chart because it looks nice", source="Studio Template Kit")
k.table(s, X0, 1.5, [3.9, 3.6, 4.99], [["Question", "Use", "Remember"], ["Which one is biggest?", "Columns or ranked bars", "Sort from big to small. Colour one bar"], ["How does it change over time?", "Line", "Time goes from left to right"], ["What is it made of?", "Stacked columns or ring", "Five parts at most"], ["How do shares differ?", "100% stacked columns", "Good for comparing, not for totals"], ["How do we get from A to B?", "Step chart (waterfall)", "Start, plus, minus, end"], ["Are two things linked?", "Scatter", "Each dot is one case"], ["Is it above a limit?", "Columns or line with a dashed line", "Write what the line means"], ["What are the exact numbers?", "Table", "Right-align the numbers"], ["Only one number?", "No chart. Use a big number", "A chart with one bar says nothing"]], row_h=.49)
def ch(key, title, use, dont, head, **kw): s = lib(key, title, use, dont, "Right-click the chart > Edit Data. Colours come from the theme.", **kw); k.text(s, X0, 1.5, 11, .3, head, 16, True); return s
Y6 = ["2021", "2022", "2023", "2024", "2025", "2026"]
s = ch("column", "Columns: the fourth ward has the most readers", "you compare up to eight things", "use a different colour for each column", "Library members by ward"); anim_chart = k.chart(s, CT.COLUMN_CLUSTERED, X0, 1.9, CW, 4.6, ["Ward 1", "Ward 2", "Ward 3", "Ward 4", "Ward 5", "Ward 6"], {"Members": (320, 410, 290, 640, 380, 350)}, [MAIN], hi={3: HI}, unit="Members", vmax=700, label_pos=LP.OUTSIDE_END, alt="Column chart of members by ward, ward 4 is highest at 640")
s = ch("bars", "Ranked bars: long names are easy to read here", "names are long, or order matters", "leave the bars unsorted", "What people asked for, % of families"); g = k.chart(s, CT.BAR_CLUSTERED, X0, 1.9, CW, 4.6, ["A place to eat", "Free internet", "Children’s corner", "Good natural light", "Quiet reading space"], {"Families": (38, 55, 61, 74, 82)}, [MAIN], hi={4: HI}, fmt='0"%"', hide_values=True, vmax=100, label_pos=LP.OUTSIDE_END, alt="Bar chart of what families asked for, quiet reading space first at 82%")
s = ch("line", "Line with a target: visits passed the target in 2025", "you show change over time", "use more than four lines", "Visits a month"); k.chart(s, CT.LINE, X0, 1.9, CW, 4.2, Y6, {"Visits": (420, 510, 640, 820, 1050, 1200), "Target": (1000,) * 6}, [HI, STRONG], labels=False, vmax=1400, vmin=0, unit="Visits a month", alt="Line chart of visits rising from 420 in 2021 to 1,200 in 2026, above the target of 1,000")
for i, (a, c) in enumerate([("Visits", HI), ("Target: 1,000", STRONG)]): k.line(s, 4.6 + i * 2.2, 6.35, 5.0 + i * 2.2, 6.35, c, 3); k.text(s, 5.1 + i * 2.2, 6.2, 1.8, .3, a, 12, True, anchor=MID)
s = ch("stacked", "Stacked columns: the total grows because adults join", "you show the total and its parts", "use more than four parts", "Members by age"); k.chart(s, CT.COLUMN_STACKED, X0, 1.9, CW, 4.6, Y6, {"Children": (120, 140, 150, 160, 170, 180), "Students": (100, 130, 170, 200, 230, 250), "Adults": (80, 110, 170, 260, 380, 500)}, [SOFT, MAIN, HI], legend=True, overlap=100, unit="Members", vmax=1000, alt="Stacked columns of members by age from 2021 to 2026")
s = ch("share100", "100% columns: compare shares, not totals", "you compare the mix in each group", "use it when totals matter", "Where the money comes from, % of each project"); k.chart(s, CT.COLUMN_STACKED_100, X0, 1.9, CW, 4.6, ["Library", "Clinic", "School", "Park"], {"City": (50, 70, 80, 60), "Donors": (35, 10, 15, 25), "People": (15, 20, 5, 15)}, [MAIN, SOFT, HI], legend=True, overlap=100, unit="% of money", fmt="0", alt="100% stacked columns of money sources for four projects").chart.value_axis.tick_labels.number_format = "0%"
s = ch("grouped", "Paired columns: plan against real result", "you compare two values for each thing", "use more than two values in a pair", "Cost, Rs lakh"); k.chart(s, CT.COLUMN_CLUSTERED, X0, 1.9, CW, 4.6, CATS, {"Plan": VALS, "Real": (315, 28, 20, 31, 45)}, [SOFT, HI], legend=True, overlap=-5, unit="Rs lakh", vmax=350, label_pos=LP.OUTSIDE_END, alt="Paired columns of planned and real cost for five parts")
s = ch("waterfall", "Step chart: see how income turns into what is left", "you go from a start to an end number", "hide a big minus", "One year of the library, Rs lakh"); k.waterfall(s, X0, 1.9, CW, 4.6, ["Income", "Salaries", "Books", "Power", "Repairs", "Left at the end"], [(48, "total"), (-22, "step"), (-8, "step"), (-5, "step"), (-4, "step"), (0, "end")], 50, "Rs lakh")
s = ch("ring", "Ring: show parts of one total", "you have two to four parts", "use a pie with many slices, or 3D", "When people visit, % of 1,200 visits"); k.chart(s, CT.DOUGHNUT, 1.0, 1.9, 5.2, 4.6, ["Afternoon", "Evening", "Morning", "Late evening"], {"Visits": (45, 20, 25, 10)}, [HI, MAIN, SOFT, SAND], fmt='0"%"', alt="Ring chart: afternoon 45%, evening 20%, morning 25%, late evening 10%")
k.text(s, 2.6, 3.95, 2.0, .6, ["1,200", "visits"], 16, True, align=C, anchor=MID)
for i, (ic, a, b_, c) in enumerate([("school", "Afternoon, 45%", "Children come after school", HI), ("sun", "Morning, 25%", "Older people read the news", SOFT), ("briefcase", "Evening, 20%", "People stop here after work", MAIN), ("moon", "Late evening, 10%", "Students study for exams", SAND)]): k.fact(s, ic, 7.4, 2.05 + i * 1.15, 5.4, a, b_, c, .76)
s = ch("scatter", "Scatter: bigger libraries get more visits", "you look for a link between two things", "say one thing causes the other. A link is not proof", "Each dot is one library"); cd = XyChartData(); se = cd.add_series("Libraries")
for a, b_ in ((200, 300), (350, 420), (400, 610), (520, 640), (600, 900), (710, 820), (850, 1200), (950, 1150), (1100, 1500)): se.add_data_point(a, b_)
gf = s.shapes.add_chart(CT.XY_SCATTER, E(X0), E(1.9), E(CW), E(4.6), cd); c_ = gf.chart; k.style_chart(c_); k.axes(c_, 1800, "Visits a month", vmin=0); c_.category_axis.has_title = True; c_.category_axis.axis_title.text_frame.text = "Floor area, sq m"; c_.category_axis.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12); c_.category_axis.axis_title.text_frame.paragraphs[0].runs[0].font.bold = False
from pptx.enum.chart import XL_MARKER_STYLE
q = c_.plots[0].series[0]; q.format.line.fill.background(); q.marker.style = XL_MARKER_STYLE.CIRCLE; q.marker.size = 12; k.color(q.marker.format.fill, MAIN); q.marker.format.line.fill.background(); k.color(q.points[6].marker.format.fill, HI); q.points[6].marker.style = XL_MARKER_STYLE.CIRCLE; q.points[6].marker.size = 16; gf._element.find(".//" + P + "cNvPr").set("descr", "Scatter chart: libraries with more floor area have more visits")
s = lib("table", "Table: exact numbers, easy to scan", "people need exact values", "draw lines around every cell", "Click in a cell and type. Use Table Layout to add rows.")
k.table(s, X0, 1.55, [4.49, 2.0, 2.0, 2.0, 2.0], [["Room", "Seats", "Area, sq m", "Cost, Rs lakh", "Ready in"], ["Reading room", "120", "240", "96", "March"], ["Children’s corner", "40", "90", "38", "March"], ["Digital room", "20", "70", "42", "April"], ["Community hall", "80", "160", "58", "May"], ["Café", "30", "50", "21", "May"], ["Store and stairs", "–", "240", "45", "March"], ["Total", "290", "850", "300", "May"]], row_h=.58, align=[L, R, R, R, R], hi_rows=(7,))
s = lib("heat", "Colour table: see high and low values at once", "you test many cases", "use red and green together", "Change the number, then the colour: pale for low, strong for high.")
k.text(s, 3.6, 1.5, 9.3, .3, "Change in building cost", 14, True, align=C)
for j, t in enumerate(["−10%", "−5%", "No change", "+5%", "+10%"]): k.text(s, 3.6 + j * 1.87, 1.9, 1.8, .3, t, 14, True, align=C)
for i, r_ in enumerate(["1,400 visits", "1,200 visits", "1,000 visits", "800 visits", "600 visits"]):
    y = 2.3 + i * .82; k.text(s, X0, y, 3.0, .75, r_, 14, True, anchor=MID)
    for j in range(5): v = 30 - i * 5 - j * 3; b = k.box(s, 3.6 + j * 1.87, y, 1.8, .75, HI if (i, j) == (1, 2) else STRONG if v > 24 else MAIN if v > 16 else SOFT if v > 8 else SAND); k.label(b, f"{v}", 14, (i, j) == (1, 2))
s = lib("ticks", "Tick table: compare options on the same points", "you compare options with yes or no", "leave out a point where your choice loses")
k.table(s, X0, 1.55, [4.39, 2.7, 2.7, 2.7], [["What we need", "Repair the hall", "Build new", "Rent a shop"]] + [[a, "", "", ""] for a in ["Costs less than Rs 5 Cr", "120 seats or more", "Garden", "Ready in one year", "Stays for 30 years"]], row_h=.8, align=[L, C, C, C], size=14)
for i, v in enumerate(["yyy", "nyn", "nyn", "yny", "yyn"]):
    for j, z in enumerate(v): k.badge(s, "check" if z == "y" else "x", X0 + 4.39 + j * 2.7 + 1.1, 2.5 + i * .8, .5, HI if z == "y" else SOFT)

# ================================================================== 5 icons
section(4)
s = lib("iconrules", "Icons: one idea, one icon, one style", "you add an icon", "use icons from different websites, or coloured clip art", source="Icons: Lucide (lucide.dev), ISC licence")
for i, (d_, fill, t) in enumerate([(.5, MAIN, "Small: 0.5 inch, in rows"), (.8, MAIN, "Normal: 0.6 to 0.8 inch, beside text"), (1.2, HI, "Large: 1 inch or more, on cards")]): k.badge(s, "house", X0 + .6 + i * 2.0 - d_ / 2 + .3, 2.5 - d_ / 2, d_, fill); k.text(s, X0 + i * 2.0, 3.3, 1.85, .6, t, 12, align=C)
for i, (ic, a, b_) in enumerate([("repeat", "Keep the same icon", "If a house means ‘homes’ on slide 4, use it for homes everywhere"), ("circle", "Always in a circle", "The icon is half the width of its circle") if False else ("circle-dot", "Always in a circle", "The icon is about half the width of its circle"), ("text" if False else "tag", "Always with a word", "Icons help people read. They do not replace words"), ("palette" if False else "pencil", "Change the colour", "Click the icon > Graphics Format > Graphics Outline")]): k.fact(s, ic, 7.1, 1.6 + i * 1.22, 5.8, a, b_, HI if i == 0 else MAIN, .76)
k.text(s, X0, 4.5, 6, 1.8, [[("How to add another icon", True, 16)], [("1. Copy one from the next slides, or drag an SVG from the icons folder.", False)], [("2. Need a new one? Download the SVG from lucide.dev.", False)], [("3. Put it in the middle of a circle: Shape Format > Align.", False)], [("4. Group the circle and the icon (Ctrl + G).", False)]], 12, spacing=4)
for n, (topic, names) in enumerate(SETS.items()):
    s = lib("icons" + str(n), f"Icons {n + 1} of {len(SETS)}: {topic[0].lower() + topic[1:]}", "you need a picture for a word", "stretch an icon or change its line width", "Click an icon, copy it, and paste it on your slide.", source="Icons: Lucide (lucide.dev), ISC licence"); ns = names.split()
    for i, nm in enumerate(ns): x, y = X0 + (i % 13) * .961, 1.5 + (i // 13) * 1.29; k.icon(s, nm, x + .26, y, .44); k.text(s, x - .02, y + .52, 1.0, .5, nm.replace("-", " "), 9, align=C)

# ================================================================== 6 motion
section(5)
s = lib("motion", "Ask first: what does this movement explain?", "you want to add any movement", "add movement because the slide looks empty", source="Studio Template Kit")
k.table(s, X0, 1.5, [4.3, 3.3, 4.89], [["People need to see…", "Use", "Example"], ["the same thing in a new place", "Morph", "Icons move from cards to a timeline"], ["where we are now", "Morph", "A marker moves along the project icons"], ["one thing become another", "Morph", "A risk card becomes its answer"], ["points one at a time", "Animation: Fade, on click", "A list, while you speak about each point"], ["a line or bar grow", "Animation: Wipe", "Arrows, timelines and bars"], ["the whole, then one part", "Zoom", "A contents slide with live pictures"], ["more detail, then back", "Link or zoom with return", "Back-up slides in question time"], ["a new part begins", "Transition: Push", "Divider slides only"], ["nothing special", "Transition: Fade", "All other slides"]], row_h=.49)
s = lib("morphhow", "How to make a morph in six steps", "the same thing appears on two slides in a row", "use Morph between slides that share nothing", source="Needs PowerPoint 365, 2019 or later; older versions show a fade")
steps(s, [("Make the first slide", ["Place your icon, box or picture."]), ("Duplicate it", ["Right-click the slide > Duplicate Slide.", "This keeps the same objects."]), ("Change the second slide", ["Move, resize or recolour the objects.", "Do not delete and draw them again."]), ("Add Morph", ["On the SECOND slide: Transitions > Morph."]), ("Set the time", ["Duration 1 to 2 seconds.", "Effect Options > Objects."]), ("Nothing moves? Name it", ["Home > Select > Selection Pane.", "Give both objects one name that starts with !! such as !!house"])], hi=5)
s = lib("morphname", "Names make a morph work: same name, starting with !!", "an object fades and does not move", "use the same !! name twice on one slide", source="Studio Template Kit")
for i, (t, pos) in enumerate([("Slide 1", (.9, .9)), ("Slide 2", (3.0, 2.0))]):
    x = X0 + i * 6.4; k.text(s, x, 1.5, 4, .3, t, 16, True); k.box(s, x, 1.9, 4.2, 3.2, WHITE, line=LINE); k.badge(s, "house", x + pos[0] - .5, 1.9 + pos[1] - .4, .9, HI); k.box(s, x + 4.2, 1.9, 1.7, 3.2, SAND); k.text(s, x + 4.3, 1.97, 1.5, .3, "Selection", 12, True)
    for j, (nm, c) in enumerate([("!!house", HIP), ("!!circle", HIP), ("Title 1", WHITE)]): q = k.box(s, x + 4.3, 2.35 + j * .45, 1.5, .38, c); k.label(q, nm, 12, align=L)
k.text(s, X0, 5.4, CW, 1.0, [[("Rules: ", True), ("the two slides are next to each other; both objects are the same kind (picture to picture, box to box); each name is used once on a slide. Name the circle and the icon separately, so that both move.", False)]], 14)

def pairup(a, b, pairs_):
    for nm, (p1, p2) in pairs_.items(): ia.pair(a, p1, b, p2, nm)
    trans[b.slide_id] = "morph"
M = dict(source="Sample content", use="you show a change between two slides", dont="change ten things at the same time", edit="Copy BOTH slides together. The names in the Selection Pane keep the morph working.")
# M1 cards -> timeline
s1 = lib("m1", "Morph 1, first slide: five parts as cards", **M); p1 = pillars(k, s1); s2 = lib("m1b", "Morph 1, second slide: the same icons move to a time plan", **M)
for m in range(6): k.text(s2, 3.6 + m * 1.55, 1.5, 1.55, .28, f"Month {m + 1}", 12, True, align=C)
d = {}
for i, (a, st, ln) in enumerate([("Reading room", 0, 3), ("Children’s corner", 1, 2), ("Digital room", 2, 2), ("Community hall", 2.5, 3), ("Café", 4, 2)]):
    y = 1.95 + i * .92; q = k.badge(s2, ["book-open", "baby", "laptop", "users", "coffee"][i], X0, y, .66, HI if i == 3 else MAIN); k.text(s2, 1.3, y, 2.2, .66, a, 14, True, anchor=MID); k.box(s2, 3.6 + st * 1.55, y + .15, ln * 1.55, .36, HI if i == 3 else MAIN); d[f"m1dot{i}"] = (p1[i][0], q[0]); d[f"m1icon{i}"] = (p1[i][1], q[1])
pairup(s1, s2, d)
# M2 marker
prev = None
for n in range(3):
    s = lib(f"m2{n}", f"Morph 2, slide {n + 1} of 3: a marker shows where we are", **M); cur = {}
    for i, (ic, a) in enumerate([("map-pin", "Site"), ("pencil-ruler", "Design"), ("hammer", "Build")]):
        x = 2.6 + i * 3.4
        if i == n: cur["m2mark"] = k.dot(s, x - .12, 1.53, 1.44, HIP)
        o, p = k.badge(s, ic, x, 1.65, 1.2, HI if i == n else SAND); cur[f"m2d{i}"] = o; cur[f"m2i{i}"] = p; k.text(s, x - .6, 3.05, 2.4, .3, a, 16, i == n, align=C)
    b = k.box(s, X0, 3.8, CW, 2.5, SAND); k.label(b, [[(["Site: 900 sq m on a corner", "Design: one long room with north light", "Build: brick walls, ready in 14 months"][n], True, 20)], [("Only the text and the marker change. The rest stays still, so people do not get lost.", False, 12)]]); cur["m2box"] = b
    s._element.find(P + "cSld"); 
    if prev: pairup(prev[0], s, {q: (prev[1][q], cur[q]) for q in cur})
    prev = (s, cur)
# M3 card opens
s1 = lib("m3", "Morph 3, first slide: three options", **M); s2 = lib("m3b", "Morph 3, second slide: one card opens to show detail", **M); A1, A2 = {}, {}
for i, (ic, a) in enumerate([("hammer", "Repair"), ("building-2", "Build new"), ("store", "Rent")]):
    x = X0 + i * 4.25; A1[f"m3c{i}"] = k.box(s1, x, 1.8, 3.99, 4.2, HIP if i == 1 else SAND); o, p = k.badge(s1, ic, x + 1.3, 2.5, 1.4, HI if i == 1 else MAIN); A1[f"m3o{i}"], A1[f"m3p{i}"] = o, p; A1[f"m3t{i}"] = k.text(s1, x + .2, 4.3, 3.6, .4, a, 20, True, align=C)
A2["m3c1"] = k.box(s2, X0, 1.55, 9.6, 4.95, HIP); A2["m3o1"], A2["m3p1"] = k.badge(s2, "building-2", .8, 1.9, 1.2, HI); A2["m3t1"] = k.text(s2, 2.3, 2.25, 3.6, .4, "Build new", 20, True)
for j, (ic, a, b_) in enumerate([("indian-rupee", "Rs 4.2 Cr", "total cost"), ("users", "120 seats", "twice the old hall"), ("calendar", "14 months", "from the first day")]): k.fact(s2, ic, 2.3, 3.2 + j * 1.05, 7, a, b_)
for n, i in enumerate((0, 2)): y = 1.55 + n * 2.575; A2[f"m3c{i}"] = k.box(s2, 10.27, y, 2.69, 2.375, SAND); A2[f"m3o{i}"], A2[f"m3p{i}"] = k.badge(s2, ["hammer", "", "store"][i], 11.2, y + .4, .84); A2[f"m3t{i}"] = k.text(s2, 10.4, y + 1.5, 2.43, .4, ["Repair", "", "Rent"][i], 14, True, align=C)
pairup(s1, s2, {q: (A1[q], A2[q]) for q in A2})
# M4 bars
s1 = lib("m4", "Morph 4, first slide: members in 2021", **M); s2 = lib("m4b", "Morph 4, second slide: the bars grow to 2026", **M); d = {}
for t, (s, vals) in enumerate(((s1, (12, 10, 8)), (s2, (18, 25, 50)))):
    k.line(s, 2.5, 6.1, 10.9, 6.1, LINE, 1.5); yr = k.text(s, X0, 1.6, 3, .9, ["2021", "2026"][t], 44, True, NAVY); d.setdefault("m4year", []).append(yr)
    for i, (a, v) in enumerate(zip(("Children", "Students", "Adults"), vals)):
        x = 3.2 + i * 2.6; h = v * .08; d.setdefault(f"m4bar{i}", []).append(k.box(s, x, 6.1 - h, 1.8, h, HI if i == 2 else MAIN)); d.setdefault(f"m4val{i}", []).append(k.text(s, x, 6.1 - h - .42, 1.8, .36, f"{v * 10}", 18, True, align=C)); k.text(s, x, 6.2, 1.8, .3, a, 14, align=C)
pairup(s1, s2, d)
# M5 risk -> answer
s1 = lib("m5", "Morph 5, first slide: the risks", **M); s2 = lib("m5b", "Morph 5, second slide: each risk becomes an answer", **M); d = {}
for i, (ic, a, b_, ans) in enumerate([("cloud-rain", "Heavy rain", "Work stops for weeks", "Roof first, before June"), ("trending-up", "Costs rise", "The money may finish", "Keep 10% extra aside"), ("users", "Few visitors", "The rooms stay empty", "Plan events with the school")]):
    x = X0 + i * 4.25; c = k.box(s1, x, 1.8, 3.99, 4.0, SAND); o, p = k.badge(s1, ic, x + 1.45, 2.2, 1.1, STRONG); t1 = k.text(s1, x + .2, 3.6, 3.6, .4, a, 18, True, align=C); k.text(s1, x + .2, 4.1, 3.6, .4, b_, 12, align=C)
    y = 1.6 + i * 1.65; c2 = k.box(s2, X0, y, CW, 1.45, HIP); o2, p2 = k.badge(s2, ic, X0 + .25, y + .2, 1.05, HI); t2 = k.text(s2, 2.1, y + .5, 3.6, .4, a, 18, True); k.icon(s2, "arrow-right", 5.9, y + .5, .45); k.text(s2, 6.9, y + .2, 5.8, 1.05, ans, 18, True, anchor=MID)
    d.update({f"m5c{i}": (c, c2), f"m5o{i}": (o, o2), f"m5p{i}": (p, p2), f"m5t{i}": (t1, t2)})
pairup(s1, s2, d)
# M6 plan zoom
s1 = lib("m6", "Morph 6, first slide: the whole area", **M); s2 = lib("m6b", "Morph 6, second slide: move closer to the site", **M)
def plan(s, l, t, r, b): q = s.shapes.add_picture(os.path.join(AS, "sample_plan.png"), E(X0), E(1.5), E(8.96), E(5.04)); q.crop_left, q.crop_top, q.crop_right, q.crop_bottom = l, t, r, b; q._element.find(".//" + P + "cNvPr").set("descr", "Sample site plan"); return q
a1, a2 = plan(s1, 0, 0, 0, 0), plan(s2, .38, .46, .24, .16)
k.fact(s1, "map", 9.7, 1.8, 3.2, "The area", "Homes in the west, park in the north"); k.fact(s1, "route", 9.7, 3.2, 3.2, "The roads", "Two main roads cross here"); k.fact(s2, "map-pin", 9.7, 1.8, 3.2, "Our site", "Corner plot, 900 sq m", HI); k.fact(s2, "door-open", 9.7, 3.2, 3.2, "Entrance", "From the quiet street")
k.text(s2, 9.7, 4.8, 3.2, 1.4, "How: use the same picture on both slides. On the second one, choose Picture Format > Crop, and make the picture bigger inside the frame.", 12); pairup(s1, s2, {"m6plan": (a1, a2)})
# M7 ring
s1 = lib("m7", "Morph 7, first slide: money collected in January", **M); s2 = lib("m7b", "Morph 7, second slide: the ring fills up by June", **M); d = {}
for s, v, t, c in ((s1, 31, "January", "Rs 1.3 Cr of Rs 4.2 Cr"), (s2, 86, "June", "Rs 3.6 Cr of Rs 4.2 Cr")): r_, tx = ring(k, s, 1.4, 1.75, 4.5, v, HI, size=54); d.setdefault("m7ring", []).append(r_); d.setdefault("m7num", []).append(tx); d.setdefault("m7month", []).append(k.text(s, 7.2, 2.9, 5, .8, t, 40, True, NAVY)); k.text(s, 7.2, 3.8, 5, .4, c, 18)
pairup(s1, s2, d)

s = lib("animrules", "Animations: use four, leave the rest", "points must appear one at a time", "use sounds, bounce, spin or fly-in", source="Studio Template Kit")
k.table(s, X0, 1.5, [2.2, 2.0, 1.8, 6.49], [["Animation", "Type", "Time", "Use it for"], ["Fade", "Entrance", "0.5 s", "Text, cards and pictures. This is the normal choice"], ["Wipe", "Entrance", "0.5 s", "Lines, arrows and bars. The direction follows the reading or the growth"], ["Appear", "Entrance", "0 s", "Answers to a question; quick changes"], ["Fade", "Exit", "0.5 s", "Something that is no longer needed"], ["Grow/Shrink", "Emphasis", "0.6 s", "One number, once, at 115%"], ["Lines", "Motion path", "1 s", "Something that really moves, such as a bus on a map"]], row_h=.46)
k.text(s, X0, 4.95, CW, 1.6, [[("Leave out: ", True, 14), ("Bounce, Boomerang, Spin, Swivel, Fly In, Random Bars, Typewriter, sound effects, and anything longer than 2 seconds.", False, 14)], [("Three start settings: ", True, 12), ("On Click (you decide), With Previous (together), After Previous (by itself, one after another).", False, 12)], [("Limit: ", True, 12), ("six clicks on one slide. If you need more, make two slides.", False, 12)]], spacing=8)
s = lib("animhow", "How to add an animation in six steps", "you add your first animation", "animate the title, header or footer", source="Studio Template Kit")
steps(s, [("Select the objects", ["Hold Shift to select things that should come together."]), ("Choose the effect", ["Animations > Fade or Wipe."]), ("Set the start", ["On Click for the first one.", "With Previous for the others."]), ("Check the order", ["Animations > Animation Pane.", "Drag to change the order."]), ("Copy it", ["Animation Painter copies an animation to another object."]), ("Play it", ["Shift + F5 starts the show from this slide."])], hi=5)
AN = dict(source="Sample content. Play this slide: Shift + F5", use="you present live", dont="use it in a deck that people only read", edit="Copy the slide. The animation stays. See Animations > Animation Pane.")
s = lib("a1", "Animation 1: points appear one by one (Fade, on click)", **AN); an = Anim(s)
for i, (ic, a, b_) in enumerate([("users", "Families want it", "8 of 10 families said yes"), ("map-pin", "The site is ready", "Corner plot, owned by the city"), ("coins", "Most money is here", "Rs 3.6 Cr of Rs 4.2 Cr"), ("calendar-check", "We can start in March", "The builder is waiting")]): an.click().fade(k.fact(s, ic, 1.2, 1.7 + i * 1.22, 10, a, b_, HI if i == 3 else MAIN, .84, 18))
an.apply()
s = lib("a2", "Animation 2: a process draws itself (Wipe, then Fade)", **AN); an = Anim(s); ds = [("search", "Find"), ("scale", "Compare"), ("circle-check", "Choose"), ("handshake", "Agree")]
for i, (ic, a) in enumerate(ds):
    x = 1.0 + i * 3.1; o, p = k.badge(s, ic, x, 2.7, 1.5, HI if i == 2 else MAIN); t = k.text(s, x - .4, 4.4, 2.3, .4, a, 18, True, align=C); an.click()
    if i: ln = k.line(s, x - 1.5, 3.45, x - .1, 3.45, STRONG, 3, arrow=True); an.wipe(ln).after()
    an.fade([o, p, t])
an.apply()
s = lib("a3", "Animation 3: a chart appears bar by bar (Wipe, by category)", "you explain each bar as it comes", "use it for more than six bars", "Click the chart > Animations > Wipe > Effect Options > By Category.", source="Sample content. Play this slide: Shift + F5"); g = k.chart(s, CT.COLUMN_CLUSTERED, X0, 1.6, CW, 4.9, CATS, {"Cost": VALS}, [MAIN], hi={0: HI}, unit="Rs lakh", vmax=350, label_pos=LP.OUTSIDE_END, alt="Column chart of cost by part"); Anim(s).chart(g, 5).apply()
s = lib("a4", "Animation 4: pull attention to one number (Grow)", **AN); q = number_cards(k, s); tx = [h for h in s.shapes if h.has_text_frame and h.text_frame.text == "Rs 60 lakh"][0]; Anim(s).click().grow([tx]).apply()
s = lib("a5", "Animation 5: ask first, then show the answer (Fade out, Fade in)", **AN); a_ = k.box(s, 2.2, 2.2, 8.93, 2.9, SOFT); k.label(a_, "How many families want a library?", 24); b_ = k.box(s, 2.2, 2.2, 8.93, 2.9, HI); k.label(b_, [[("8 of 10", True, 54)], [("families said yes", False, 16)]]); Anim(s).click().out(a_).after().fade(b_).apply()
k.text(s, X0, 5.6, CW, .6, "The question box and the answer box lie on top of each other. Move the top one to see both.", 12, align=C)
s = lib("a6", "Animation 6: something travels along a route (Motion path)", "something really moves from one place to another", "move text along a path", "Animations > Add Animation > More Motion Paths.", source="Sample content. Play this slide: Shift + F5"); k.line(s, 1.4, 4.0, 11.9, 4.0, SAND, 14)
for i, (ic, a) in enumerate([("house", "Homes"), ("school", "School"), ("library", "Library")]): x = 1.0 + i * 4.9; k.badge(s, ic, x, 4.6, 1.1, HI if i == 2 else MAIN); k.text(s, x - .6, 5.8, 2.3, .3, a, 16, True, align=C)
bus = k.badge(s, "bus", 1.05, 3.1, 1.0, STRONG); an = Anim(s); an.click().move(list(bus), 4.9, 0, 1500).click().move(list(bus), 4.9, 0, 1500); 
# the second leg starts where the first one ended
an.clicks[1][0][1] = [(x_.replace('path="M 0 0 L 0.36750 0.00000 "', 'path="M 0.36750 0 L 0.73500 0 "'), d_) for x_, d_ in an.clicks[1][0][1]]; an.apply()
s = lib("a7", "Animation 7: a short story plays by itself (After Previous)", "you need one smooth build after one click", "make it longer than five seconds", "Set the first to On Click and all others to After Previous.", source="Sample content. Play this slide: Shift + F5"); an = Anim(s); an.click()
k.line(s, X0, 4.0, X1, 4.0, SAND, 4); ln = k.line(s, X0, 4.0, X1, 4.0, MAIN, 4); an.wipe(ln, dur=1000)
for i, (m, a) in enumerate([("Jan", "Site visit"), ("Mar", "Sketches"), ("May", "Meeting"), ("Aug", "Final plan"), ("Dec", "Start")]): x = 1.6 + i * 2.5; o = k.dot(s, x - .18, 3.82, .36, HI if i == 4 else STRONG); b_ = k.box(s, x - 1.05, 2.4, 2.1, 1.1, HIP if i == 4 else SAND); k.label(b_, [[(m, True, 16)], [(a, False, 12)]]); an.after().fade([o, b_], 350)
an.apply()

s = lib("transrules", "Transitions: three are enough for a whole deck", "you move from one slide to the next", "use a different transition on each slide", source="Studio Template Kit")
k.table(s, X0, 1.5, [2.0, 1.8, 4.3, 4.39], [["Transition", "Time", "Use it for", "Where to find it"], ["Fade", "0.6 s", "All normal slides", "Transitions > Fade > Smoothly"], ["Push", "0.8 s", "Divider slides: a new part begins", "Transitions > Push > From Bottom"], ["Morph", "1 to 2 s", "Slides that share the same objects", "Transitions > Morph"], ["None", "0 s", "Decks that are only read or printed", "Transitions > None"]], row_h=.52)
k.text(s, X0, 4.4, CW, 2.0, [[("Leave out: ", True, 14), ("Curtains, Origami, Vortex, Honeycomb, Airplane, Cube, Checkerboard, Random, and all sounds.", False, 14)], [("Same for all: ", True, 12), ("set Fade on one slide, click Apply To All, then change only the dividers and morphs.", False, 12)], [("Keep control: ", True, 12), ("Advance Slide ‘On Mouse Click’ on; ‘After’ off. Or the slides will run without you.", False, 12)]], spacing=8)
for i, (kind, nm, t) in enumerate([("fade", "Fade", "Calm. People do not notice it. Use it for all normal slides."), ("push", "Push", "Feels like turning a page. Use it only when a new part begins."), ("wipe", "Wipe", "Optional: use it for before and after pictures of the same size.")]):
    s = lib("t" + kind, f"Transition example: {nm}", "you want to see the effect. Play from the slide before", "mix all of them in one deck", source="Play this slide: Shift + F5 on the slide before"); b = k.box(s, X0, 1.7, CW, 4.6, [SOFT, MAIN, HIP][i]); k.label(b, [[(nm, True, 54)], [(t, False, 16)]]); trans[s.slide_id] = kind
zoom_s = lib("zoom", "Zoom: show the whole, go into a part, and come back", "you want to choose the order while you present", "use Zoom in a deck that will become a PDF", "Insert > Zoom > Slide Zoom. Then Zoom tab > Return to Zoom.", source="Needs PowerPoint 365, 2019 or later")
s = lib("links", "Links: jump to a back-up slide and return", "people may ask for details", "link to a website you have not opened and checked", "Select the shape > Insert > Link > Place in This Document.", source="Studio Template Kit")
steps(s, [("Link a button to a slide", ["Select it > Insert > Link > Place in This Document > choose the slide."]), ("Add a Back button", ["Insert > Action > Hyperlink to: Last Slide Viewed."]), ("Put it in one place", ["Top right, above the line, on every slide."])], y=1.55, h=1.95)
k.text(s, X0, 3.85, 6, .3, "Buttons to copy", 16, True); demo = []
for i, (a, ic, w, t) in enumerate([("Contents", "list", 1.2, contents), ("Details", "file-text", 1.06, reg["table"]), ("Back", "undo-2", .92, None), ("Next part", "arrow-right", 1.25, None), ("Source", "external-link", 1.05, None)]): k.button(s, X0 + i * 1.55, 4.35, w, a, ic, t, "Go back" if t is None else "")
k.text(s, X0, 5.0, CW, 1.4, [[("A link on a card: ", True), ("put one transparent box over the whole card and link the box. Set the fill to 100% transparent, not ‘No fill’. With no fill, only the edge works.", False)], [("Websites: ", True), ("link the exact page, not the home page. Test it on the computer you will use.", False)], [("Screen tip: ", True), ("in the Link window, click ScreenTip and write where the link goes.", False)]], 12, spacing=6)
s = lib("keys", "Keys that help you while you present", "you practise your talk", "look for slides in front of the audience", source="Keys for PowerPoint on Windows")
for i, (a, b_) in enumerate([("F5", "Start from the first slide"), ("Shift + F5", "Start from this slide"), ("Number + Enter", "Go to that slide"), ("B", "Black screen; press again to return"), ("W", "White screen; press again to return"), ("Ctrl + P", "Pen: draw on the slide"), ("Ctrl + L", "Laser pointer"), ("Alt + F5", "Start in Presenter View, with notes"), ("G", "See all slides and choose one"), ("Esc", "End the show")]):
    x, y = X0 + (i % 2) * 6.4, 1.6 + (i // 2) * 1.0; q = k.shape(s, S.ROUNDED_RECTANGLE, x, y, 2.1, .74, HI if i == 2 else SOFT); k.label(q, a, 16); k.text(s, x + 2.35, y, 3.7, .74, b_, 14, anchor=MID)

# ================================================================== 7 do and don't
section(6)
PW, PH, PY = 6.1, 3.43, 1.98; Q = PW / 13.333
def pair_slide(key, title, bad, good, why_bad, why_good):
    s = lib(key, title, "you check this point on your own slides", why_bad[0].lower() + why_bad[1:], "Look at both sides. Then check your own deck.", strip=False, source="Studio Template Kit")
    for i, (f, t, c, ic, why) in enumerate(((bad, "Don’t", STRONG, "x", why_bad), (good, "Do", HI, "check", why_good))):
        x = X0 + i * 6.39; k.badge(s, ic, x, 1.45, .42, c); k.text(s, x + .55, 1.45, 4, .42, t, 16, True, anchor=MID); k.box(s, x, PY, PW, PH, WHITE, line=c, lw=2); f(s, Mini(s, x)); b = k.box(s, x, 5.6, PW, .85, HIP if i else SOFT); k.label(b, why, 14, False)
    return s
class Mini:
    """Draw inside a small slide, using full-slide positions."""
    def __init__(m, s, x): m.s, m.x = s, x
    def p(m, a, b, c, d): return m.x + a * Q, PY + b * Q, c * Q, d * Q
    def box(m, a, b, c, d, col, **kw): return k.box(m.s, *m.p(a, b, c, d), col, **kw)
    def dot(m, a, b, d, col): x, y, w, _ = m.p(a, b, d, d); return k.dot(m.s, x, y, w, col)
    def text(m, a, b, c, d, t, size=12, bold=False, **kw): return k.text(m.s, *m.p(a, b, c, d), t, size, bold, **kw)
    def icon(m, n, a, b, d, col=MAIN): x, y, w, _ = m.p(a, b, d, d); return k.badge(m.s, n, x, y, w, col)
    def title(m, t, size=11): m.text(.7, .6, 12, .8, t, size, True)
LOREM = "The site is located in a part of the city that has many houses and some shops and it was observed by the team during several visits that people of different ages use the street at different times of the day for many different purposes. "
def b1(s, m): m.title("Costs"); [m.box(1 + i * 2.2, 6.6 - h, 1.6, h, MAIN) for i, h in enumerate((4.5, 1, .8, .9, 1.4))]
def g1(s, m): m.title("Building work is 71% of the cost"); [m.box(1 + i * 2.2, 6.6 - h, 1.6, h, HI if i == 0 else SOFT) for i, h in enumerate((4.5, 1, .8, .9, 1.4))]; m.text(1, 1.5, 1.6, .6, "71%", 11, True, align=C)
pair_slide("d1", "Write the message in the title, not the topic", b1, g1, "The title is only a topic. People must find the message themselves", "The title says the message. The chart proves it")
def b2(s, m): m.title("Site study"); m.text(.7, 1.6, 12, 5.5, (LOREM * 4)[:820], 8)
def g2(s, m): m.title("The street is busy from morning to night"); [(m.icon(ic, .9, 1.8 + i * 1.75, 1.35, HI if i == 0 else MAIN), m.text(2.7, 1.8 + i * 1.75, 9, 1.35, [[(a, True, 12)], [(b, False, 9)]], anchor=MID)) for i, (ic, a, b) in enumerate([("sun", "Morning", "Children walk to school"), ("store", "Afternoon", "People shop"), ("moon", "Evening", "Families sit outside")])]
pair_slide("d2", "Show three points, not one long paragraph", b2, g2, "People read the slide and stop listening to you", "Few words on the slide. You say the rest")
def b3(s, m): m.title("Areas", 8); [m.text(.7, 1.5 + i * .42, 12, .4, t, 5) for i, t in enumerate(["Reading room 240 sq m with 120 seats and shelves for 8,000 books and two desks for helpers", "Children’s corner 90 sq m with low shelves, soft floor and a door to the garden", "Digital room 70 sq m with 20 computers and one printer", "Community hall 160 sq m, can open on its own in the evening", "Café 50 sq m, rented to a local family", "Store 60 sq m, stairs 80 sq m, toilets 50 sq m, walls 50 sq m"] * 2)]
def g3(s, m): m.title("The reading room is the largest space", 12); [m.text(.7 + i * 4.1, 2.2, 3.9, 2.6, [[(a, True, 22)], [(b, False, 12)]]) for i, (a, b) in enumerate([("240", "sq m reading"), ("160", "sq m hall"), ("90", "sq m children")])]
pair_slide("d3", "Keep text at size 12 or more", b3, g3, "Size 8 text cannot be read from the back of the room", "Less text, bigger size. Put details in the back-up slides")
RB = [RGBColor.from_string(x) for x in ("E53935", "43A047", "1E88E5", "FDD835", "8E24AA")]
def b4(s, m): m.title("Members by ward"); [m.box(1 + i * 2.3, 6.6 - h, 1.8, h, RB[i]) for i, h in enumerate((2.5, 3.2, 2.2, 4.6, 2.9))]
def g4(s, m): m.title("Ward 4 has the most members"); [m.box(1 + i * 2.3, 6.6 - h, 1.8, h, HI if i == 3 else SOFT) for i, h in enumerate((2.5, 3.2, 2.2, 4.6, 2.9))]; m.text(7.9, 1.4, 1.8, .6, "640", 12, True, align=C)
pair_slide("d4", "Use one highlight colour, not a rainbow", b4, g4, "Five strong colours fight. Nothing is important", "One colour shows where to look")
def b5(s, m): m.box(.7, 1.7, 11.9, 4.9, SOFT); m.text(1.2, 2.2, 11, 1.6, "Pale text on a pale colour", 20, True, color=WHITE); m.text(1.2, 4.2, 11, 1, "This is hard to read on a projector", 12, color=MAIN)
def g5(s, m): m.box(.7, 1.7, 11.9, 4.9, SOFT); m.text(1.2, 2.2, 11, 1.6, "Dark text on a pale colour", 20, True); m.text(1.2, 4.2, 11, 1, "This is easy to read in any room", 12)
pair_slide("d5", "Use dark text on every colour", b5, g5, "White or coloured text disappears on soft colours", "Text 262626 works on all six kit colours")
def b6(s, m): m.title("Rooms"); [m.box(a, b, c, d, SAND) for a, b, c, d in ((.9, 1.6, 3.4, 2.3), (4.9, 2.1, 3.9, 2.0), (9.4, 1.4, 2.9, 2.8), (1.4, 4.4, 3.0, 2.2), (5.1, 4.8, 3.2, 1.7), (9.0, 4.5, 3.8, 2.3))]
def g6(s, m): m.title("Rooms"); [m.box(.7 + (i % 3) * 4.05, 1.7 + (i // 3) * 2.55, 3.85, 2.35, HIP if i == 0 else SAND) for i in range(6)]
pair_slide("d6", "Line things up and keep equal gaps", b6, g6, "Different sizes and gaps look careless", "Select all > Align > Distribute. Same size, same gap")
def b7(s, m): m.title("Services"); m.icon("house", 1.2, 2.5, 2.4, RB[2]); k.shape(s, S.HEART, *m.p(5.0, 2.4, 2.4, 2.4), RB[0], line=INK, lw=3); k.shape(s, S.SUN, *m.p(8.9, 2.2, 3.0, 3.0), RB[3], line=RB[0], lw=2)
def g7(s, m): m.title("Services"); [(m.icon(ic, 1.2 + i * 4, 2.2, 2.5, HI if i == 0 else MAIN), m.text(.5 + i * 4, 5.0, 3.9, .8, t, 12, True, align=C)) for i, (ic, t) in enumerate((("house", "Homes"), ("heart", "Health"), ("sun", "Energy")))]
pair_slide("d7", "Use one family of icons, with words", b7, g7, "Mixed styles and no words: people must guess", "Same line style, same circle, and a word under each")
def b8(s, m):
    m.title("Space use 3D")
    g = k.chart(s, CT.PIE, *m.p(.8, 1.2, 7.4, 5.9), ["Reading", "Children", "Hall", "Digital", "Café", "Store", "Stairs", "Walls"], {"A": (28, 11, 19, 8, 6, 7, 9, 12)}, RB + [RGBColor.from_string(x) for x in ("FB8C00", "00ACC1", "6D4C41")], labels=False, alt="Bad example: pie with eight slices")
    [(m.box(8.8, 1.6 + i * .62, .35, .35, c), m.text(9.4, 1.5 + i * .62, 3.5, .5, t, 8)) for i, (c, t) in enumerate(zip(RB + [RGBColor.from_string(x) for x in ("FB8C00", "00ACC1", "6D4C41")], ["Reading", "Children", "Hall", "Digital", "Café", "Store", "Stairs", "Walls"]))]
def g8(s, m):
    m.title("Reading is the largest use of space"); [(m.text(.7, 1.7 + i * 1.0, 2.9, .7, t, 11, anchor=MID), m.box(3.8, 1.7 + i * 1.0, v * .27, .7, HI if i == 0 else SOFT), m.text(3.95 + v * .27, 1.7 + i * 1.0, 1.6, .7, f"{v}%", 11, True, anchor=MID)) for i, (t, v) in enumerate((("Reading", 28), ("Hall", 19), ("Walls", 12), ("Children", 11), ("Stairs", 9)))]
pair_slide("d8", "Use sorted bars, not a pie with many slices", b8, g8, "Eight slices and a legend: hard to compare", "Sorted bars with labels: clear in two seconds")
def b9(s, m):
    m.title("Visits"); [k.line(s, *(lambda q: (q[0], q[1], q[0] + q[2], q[1]))(m.p(1.6, 1.6 + i * .55, 11, 0)), LINE, .75) for i in range(10)]; [m.text(.5, 1.4 + i * .55, 1, .4, f"{1800 - i * 200}", 6, align=R) for i in range(10)]
    [(m.box(2 + i * 1.8, 6.55 - h, .6, h, MAIN, line=INK), m.box(2.65 + i * 1.8, 6.55 - h * .8, .6, h * .8, SOFT, line=INK)) for i, h in enumerate((2, 2.4, 3, 3.6, 4.3, 4.8))]; m.text(4, 6.75, 6, .5, "■ Series 1   ■ Series 2", 7, align=C)
def g9(s, m): m.title("Visits more than doubled in five years"); [(m.box(1.2 + i * 1.95, 6.0 - h, 1.4, h, HI if i == 5 else SOFT), m.text(1.0 + i * 1.95, 6.05, 1.8, .6, str(2021 + i), 9, align=C)) for i, h in enumerate((1.6, 1.9, 2.4, 3.1, 3.7, 4.2))]; m.text(1.0, 3.75, 1.8, .6, "420", 11, True, align=C); m.text(10.75, 1.15, 1.8, .6, "1,200", 11, True, align=C)
pair_slide("d9", "Remove everything the chart does not need", b9, g9, "Grid lines, outlines and ‘Series 1’ hide the message", "Label the bars that matter. Remove the rest")
def b10(s, m):
    m.title("Cost table"); r_ = [["Part", "Rs lakh", "%"], ["Building", "300.00", "71.43"], ["Furniture", "30.00", "7.14"], ["Books", "20.00", "4.76"], ["Garden", "25.00", "5.95"], ["Fees", "45.00", "10.71"]]
    [[k.label(m.box(.9 + j * 3.9, 1.6 + i * .85, 3.9, .85, WHITE, line=INK, lw=1.5), v, 10, False) for j, v in enumerate(q)] for i, q in enumerate(r_)]
def g10(s, m):
    m.title("Building work is the largest cost"); r_ = [["Part", "Rs lakh", "%"], ["Building", "300", "71"], ["Fees", "45", "11"], ["Furniture", "30", "7"], ["Garden", "25", "6"], ["Books", "20", "5"]]
    [[k.label(m.box(.9 + j * 3.9, 1.6 + i * .85, 3.9, .83, MAIN if i == 0 else HIP if i == 1 else SAND if i % 2 == 0 else WHITE), v, 10, i < 2 or j == 0, align=L if j == 0 else R) for j, v in enumerate(q)] for i, q in enumerate(r_)]
pair_slide("d10", "Make tables light, sorted and rounded", b10, g10, "Heavy lines, no order, and numbers like 71.43", "Light rows, biggest first, numbers on the right")
def b11(s, m): m.title("The building"); s.shapes.add_picture(os.path.join(AS, "sample_building.png"), *[E(v) for v in m.p(.9, 1.7, 11.5, 2.6)]).name = "Bad example: stretched picture"; m.text(.9, 4.6, 11, .6, "IMG_2034.jpg", 9)
def g11(s, m): m.title("The entrance faces the quiet street"); q = s.shapes.add_picture(os.path.join(AS, "sample_building.png"), *[E(v) for v in m.p(.9, 1.6, 8.1, 5.0)]); q.crop_top = .04; q.crop_bottom = .034; q.name = "Good example"; m.text(9.4, 1.6, 3.5, 2.5, "Photo: own, 4 March", 10)
pair_slide("d11", "Cut pictures to fit; never stretch them", b11, g11, "The picture is pulled wide, with no caption or source", "Right shape, large, with a caption and source")
def b12(s, m): m.title("OUR PROJECT!!!"); [(m.dot(a, b, d, c)) for a, b, d, c in ((1, 2, 1.6, RB[0]), (4, 4, 2.2, RB[2]), (8, 2, 2, RB[3]), (10.5, 4.6, 1.5, RB[4]))]; [k.icon(s, ic, *m.p(a, b, 1.6, 1.6)[:3]) for ic, a, b in (("rotate-ccw", 3, 2), ("move", 6.6, 3.2), ("refresh-cw", 9.5, 5), ("shuffle", 1.8, 5))]; m.text(5.2, 6.2, 5, .8, "swoosh + applause", 10, True)
def g12(s, m): m.title("First we find the site"); m.icon("map-pin", 1.2, 2.6, 2.4, HI); k.line(s, *(lambda q: (q[0], q[1], q[0] + q[2], q[1]))(m.p(3.9, 3.8, 3.6, 0)), STRONG, 3, arrow=True); m.icon("pencil-ruler", 7.9, 2.6, 2.4, SOFT); m.text(.9, 5.4, 11.5, .9, "One movement, one second, one reason", 12, True, align=C)
pair_slide("d12", "Move one thing for one reason", b12, g12, "Bounce, spin and sound: people remember the effects, not you", "One calm movement that explains the next step")
def b13(s, m): m.title("Findings"); m.text(.8, 1.8, 11.8, 4.8, ["The intervention leverages synergies across stakeholder ecosystems.", "Capex is front-loaded, with a 15% hurdle.", "Robust footfall is envisaged going forward."], 13, spacing=10)
def g13(s, m): m.title("What we found"); m.text(.8, 1.8, 11.8, 4.8, ["The city, school and shops can work together.", "We pay most of the money in the first year.", "We expect 1,200 visitors a month."], 13, spacing=10)
pair_slide("d13", "Use words you would say to a friend", b13, g13, "Big words sound clever but hide the meaning", "Short words, real numbers, clear people")
def b14(s, m): m.title("80% of people want this project"); m.text(1, 2.6, 11, 2, "80%", 48, True, align=C); m.text(.7, 6.4, 12, .6, "Source: internet", 8)
def g14(s, m): m.title("8 of 10 families want the library"); m.text(1, 2.6, 11, 2, "80%", 48, True, align=C); m.text(.7, 6.0, 12, 1.1, "Source: our survey of 400 families, Ward 4, 2–20 February 2026 (sample)", 8)
pair_slide("d14", "Say exactly where each number comes from", b14, g14, "‘Internet’ or ‘Google’ is not a source", "Who counted, how many, where and when")
s = lib("listcontent", "Do’s and don’ts: content and words", "you write or check text", "copy text from a report", source="Studio Template Kit", strip=False); DD = [["Do", "Don’t"]]
def ddtable(s, rows_): k.table(s, X0, 1.5, [CW / 2, CW / 2], [["Do", "Don’t"]] + rows_, row_h=min(.5, 5.1 / (len(rows_) + 1)), first_bold=False)
ddtable(s, [["Write one message for each slide", "Put two or three messages on one slide"], ["Write the title as a full sentence", "Write a title such as ‘Analysis’ or ‘Data’"], ["Use short sentences and common words", "Use words you cannot explain"], ["Explain a short form the first time: GST (goods and services tax)", "Use short forms that only your group knows"], ["Use the same word for the same thing", "Say ‘users’, ‘visitors’ and ‘public’ for the same people"], ["Give the unit: Rs, sq m, %, people a month", "Show a number with no unit"], ["Round numbers: Rs 4.2 Cr", "Write Rs 4,19,87,654 on a slide"], ["Say what you do not know yet", "Hide a gap or guess a number"], ["Write sources with name and date", "Write ‘Source: Google’"]])
s = lib("listdesign", "Do’s and don’ts: design", "you finish the look of your slides", "change the header, footer or logo", source="Studio Template Kit", strip=False)
ddtable(s, [["Use the layouts in the starter file", "Draw titles and footers by hand"], ["Use only Product Sans or Google Sans", "Mix three fonts"], ["Use theme colours from the colour menu", "Use the eyedropper for new colours"], ["Highlight one thing in teal", "Make everything bold, big or bright"], ["Leave empty space around content", "Fill every corner"], ["Use Align and Distribute", "Place things by eye"], ["Keep icons in one style", "Mix clip art, emoji and 3D icons"], ["Crop pictures to fit", "Stretch or blur pictures"], ["Use flat shapes", "Use shadows, glow, bevel or 3D"]])
s = lib("listmotion", "Do’s and don’ts: motion, files and teamwork", "you add motion or work together", "let five people edit five copies", source="Studio Template Kit", strip=False)
ddtable(s, [["Use Fade for most slides and Push for dividers", "Use a new transition on each slide"], ["Use Morph when the same object is on both slides", "Use Morph between slides with nothing in common"], ["Keep each movement under two seconds", "Make people wait for an effect"], ["Test on the computer and projector you will use", "Open the file there for the first time"], ["Keep one master file, with one person in charge", "Send ‘final_final_2.pptx’ to the group chat"], ["Name files: Group06_Topic_v03.pptx", "Use names like ‘ppt new’"], ["Save a PDF copy and a copy with fonts embedded", "Bring only one copy on one pen drive"], ["Ask before you use a person’s photo", "Show faces or phone numbers without permission"]])
s = lib("listtalk", "Do’s and don’ts: presenting", "you practise your talk", "read the slide aloud", source="Studio Template Kit", strip=False)
ddtable(s, [["Say the message first, then explain the picture", "Start with ‘In this slide you can see…’"], ["Look at people", "Look at the screen behind you"], ["Plan about one minute for a normal slide", "Show 40 slides in ten minutes"], ["Say who speaks next, and why", "Stop and ask ‘Who is next?’"], ["Answer the question, then go to a back-up slide", "Talk for three minutes to avoid a question"], ["Say ‘We do not know yet. We will check.’", "Make up an answer"], ["Practise together at least twice with a clock", "Meet for the first time on stage"], ["Finish with your ask", "Finish with ‘That’s all’"]])
s = lib("words", "Say this, not that", "a sentence sounds heavy", "change legal or official names, such as RERA, SEBI or FSI", source="Studio Template Kit", strip=False)
w1 = [("Use", "utilise"), ("Help", "facilitate"), ("Start", "commence"), ("About", "approximately"), ("Because", "due to the fact that"), ("Money we put in", "capital deployed"), ("Profit we must reach", "hurdle rate"), ("Empty", "vacant / unutilised"), ("People who live nearby", "local stakeholders"), ("Cheap to run", "low opex")]
w2 = [("Plan", "strategic framework"), ("Test", "sensitivity analysis"), ("Most we can lose", "downside exposure"), ("Spare money", "contingency buffer"), ("Visitors", "footfall"), ("Walk", "pedestrian movement"), ("Change", "intervention"), ("Enough space", "adequate spatial provision"), ("Goes up", "witnesses an upward trend"), ("We think", "it is envisaged that")]
for x, d in ((X0, w1), (6.815, w2)): k.table(s, x, 1.5, [2.9, 3.245], [["Say", "Not"]] + [list(q) for q in d], row_h=.455)

# ================================================================== 8 final
section(7)
def checklist(s, groups):
    w = (CW - .4) / 3
    for i, (a, its) in enumerate(groups):
        x = X0 + i * (w + .2); k.box(s, x, 1.5, w, 5.05, SAND); k.text(s, x + .25, 1.7, w - .5, .3, a, 16, True)
        for j, t in enumerate(its): y = 2.25 + j * .6; k.box(s, x + .25, y + .04, .24, .24, WHITE, line=STRONG, lw=1.5); k.text(s, x + .65, y, w - .85, .5, t, 12)
s = lib("check1", "Check before you submit: tick every box", "you think the deck is finished", "check alone. Ask someone from another group", source="Studio Template Kit")
checklist(s, [("Story", ["The titles alone tell the story", "Each slide has one message", "The summary gives the full answer", "The last slide says what we ask for", "Numbers match on all slides", "Each fact and picture has a source", "Spelling is checked (F7)"]), ("Look", ["Only layouts from the starter file", "One font; no text under size 12 in content", "One highlight on each slide", "Everything lines up", "No kit notes or sample text left", "Group name is on every slide", "Cover names are correct"]), ("File", ["Played once from start to end", "Morphs and links work", "Pictures are sharp", "File is under 50 MB", "PDF copy is saved", "Name: GroupXX_Topic_vXX", "Checked with tools/check_slides.py"])])
s = lib("check2", "Check on the day: before, during and after", "you pack your bag", "depend on the internet in the room", source="Studio Template Kit")
checklist(s, [("One hour before", ["File is on the room’s computer", "Copy on a pen drive and in email", "Fonts look right", "First and last slides fit the screen", "Clicker and sound work", "Links open", "Phone is silent"]), ("While you present", ["Start with the answer", "Speak to the back row", "Point to the highlight", "Keep time: one person watches", "Use B for a black screen", "Use back-up slides for questions", "Thank the jury"]), ("After", ["Write down each question", "Fix what was not clear", "Save the final version", "Save a PDF for your portfolio", "Share good slides with the class", "Thank your team"])])
s = lib("fix", "Quick fixes for common problems", "something looks wrong", "draw the slide again from zero", source="Studio Template Kit", strip=False)
k.table(s, X0, 1.5, [3.9, 8.59], [["Problem", "What to do"], ["The font looks different", "Install the font and restart PowerPoint. To share: File > Options > Save > Embed fonts"], ["Pasted slide changed colour", "Paste again and choose ‘Use Destination Theme’"], ["Morph only fades", "Same name with !! on both slides? Same kind of object? Slides next to each other?"], ["Morph is not in the menu", "You need PowerPoint 365, 2019 or later. Older versions show a fade"], ["A link does nothing", "A text box may lie on top. Put a transparent box over everything and link that"], ["Logo or footer is missing", "Home > Layout > choose a kit layout. Do not use a blank layout"], ["Change the studio or faculty name", "View > Slide Master > change it once, on each layout that shows it"], ["File is too big", "Picture Format > Compress Pictures > 150 ppi"], ["Chart shows old numbers", "Right-click > Edit Data, then change the title too"], ["Google Slides or Keynote", "Text and shapes work. Morph, zoom and some animations are lost"]], row_h=.46)
s = lib("team", "Share the work: five roles for a group", "you start a group deck", "let one person make all the slides", source="Studio Template Kit")
for i, (ic, a, b_) in enumerate([("book-open", "Story", ["Writes the titles", "Keeps the order"]), ("calculator", "Numbers", ["Checks each number", "Keeps the Excel file"]), ("pen-tool", "Design", ["Uses this kit", "Checks spacing and colour"]), ("search-check", "Sources", ["Collects sources", "Asks for picture rights"]), ("mic", "Delivery", ["Plans who speaks", "Runs the practice"])]):
    w = (CW - .72) / 5; x = X0 + i * (w + .18); k.box(s, x, 2.0, w, 4.4, SAND); k.dot(s, x + w / 2 - .57, 1.45, 1.14, WHITE); k.badge(s, ic, x + w / 2 - .5, 1.52, 1.0, HI if i == 0 else MAIN); k.text(s, x + .1, 2.85, w - .2, .3, a, 18, True, align=C); k.text(s, x + .15, 3.4, w - .3, 1.2, b_, 12, align=C, spacing=6)
    q = k.box(s, x + .2, 5.4, w - .4, .6, WHITE, line=LINE); k.label(q, "Name", 12, False)
end = lib("end", "Make it yours, and share what you improve", "you add something new to the kit", "change the base format without asking the class", source="Studio Template Kit", strip=False)
for i, (ic, a, b_) in enumerate([("git-branch", "Found a mistake?", "Open an issue on GitHub, or tell the kit team"), ("plus", "Made a good slide?", "Remove your project’s data, then send it to the library"), ("heart-handshake" if False else "heart", "Thank you", "To everyone who uses, fixes and shares this kit")]): k.fact(end, ic, X0 + .3, 2.0 + i * 1.4, 7.5, a, b_, HI if i == 2 else MAIN, .9, 18)
tower(k, end, 9.6, 6.5, .58, .42, .055)

# ================================================================== contents, index, buttons, zooms, transitions, sections
k.drop_format_slides(); allS = list(k.prs.slides)
def keyof(s): return next(t for t in allS if t._element is s._element)
DIVS = [keyof(d) for d in div]; num = {s.slide_id: i for i, s in enumerate(allS, 1)}
def shot(s): return f"{RENDER}/slide-{num[s.slide_id]:03d}.png" if RENDER else os.path.join(AS, "sample_building.png")
for i, d in enumerate(DIVS): w = 3.5; x, y = X0 + (i % 2) * 3.62, .78 + (i // 2) * 1.53; k.box(contents, x, y, 3.5, 1.42, HIP if i == 6 else SAND); k.badge(contents, ICONS[i], x + .1, y + .1, .46, HI if i == 6 else MAIN); k.text(contents, x + .1, y + .64, .46, .3, f"{i + 1:02d}", 14, True, NAVY, C); ia.slide_zoom(k.prs, contents, d, shot(d), x + .72, y + .08, 2.24, ITEMS[i][0], returns=False, line="FFB586")
rows(k, contents, ITEMS, None, DIVS)
contents.notes_slide.notes_text_frame.text = "Press Next to go through the kit in order, or click a name or picture to go to that part. The Contents button at the top right of each slide brings you back here."
for i, d in enumerate(DIVS): rows(k, d, ITEMS, i, DIVS); k.button(d, 11.9, .09, 1.2, "Contents", "list", contents)
for s in allS:
    if s.slide_id in [x.slide_id for x in (allS[0], contents)] + [d.slide_id for d in DIVS]: continue
    k.button(s, 11.9, .09, 1.2, "Contents", "list", contents); k.button(s, 10.5, .09, 1.28, "Find a slide", "search", reg["find"])
for i, key in enumerate(("summary", "gantt", "check1")):
    x = X0 + i * 4.25; ia.slide_zoom(k.prs, zoom_s, reg[key], shot(reg[key]), x, 1.6, 3.99, ["Summary", "Work plan", "Final check"][i], returns=True, line="FFB586"); k.text(zoom_s, x, 3.95, 3.99, .3, ["Summary", "Work plan", "Final check"][i], 16, True, align=C)
k.text(zoom_s, X0, 4.55, CW, 2.0, [[("Try it: ", True), ("start the show, click a picture, then press Next. You come back here.", False)], [("Make one: ", True), ("Insert > Zoom > Slide Zoom > choose the slides. Then, on the Zoom tab, tick ‘Return to Zoom’ if you want to come back.", False)], [("Return on: ", True), ("question time and back-up slides.   ", False), ("Return off: ", True), ("a contents slide, when the talk goes on from there.", False)], [("Summary Zoom ", True), ("makes a contents slide with pictures from the slides you choose. ", False), ("Section Zoom ", True), ("opens a whole section.", False)]], 12, spacing=6)
def index(s, rows_):
    for c_, part in enumerate((rows_[:10], rows_[10:])):
        x = X0 + c_ * 6.345; k.table(s, x, 1.5, [3.2, 2.2, .745], [["I want to show…", "Use", "Slide"]] + [[a, b, str(num[reg[key].slide_id])] for a, b, key in part], row_h=.46, align=[L, L, R], first_bold=False)
        for i, (a, b, key) in enumerate(part): ia.hot_area(s, x, 1.5 + (i + 1) * .46, 6.145, .46, reg[key], "Go to " + b.lower())
index(idx1, [("my full answer", "Summary cards", "summary"), ("one very important number", "Big number", "bignum"), ("equal parts of a project", "Icon cards", "pillars"), ("a list of points", "Icon list", "iconlist"), ("steps, one after another", "Arrow blocks", "chevrons"), ("something that repeats", "Cycle", "cycle"), ("a journey or route", "Curved path", "path"), ("dates", "Timeline", "timeline"), ("tasks and how long they take", "Work plan", "gantt"), ("the change we make", "Before and after", "beforeafter"),
 ("how we chose", "Funnel or tree", "funnel"), ("options side by side", "Compare options", "options"), ("what to do first", "Four boxes", "matrix"), ("good and bad sides", "SWOT", "swot"), ("risks", "Risk and answer", "risks"), ("where money goes", "Flow", "flow"), ("who does what", "Team chart", "org"), ("places", "Map with pins", "map"), ("what someone said", "Quote", "quote"), ("what we ask for", "The ask", "ask")])
index(idx2, [("which is biggest", "Columns", "column"), ("a ranked list of numbers", "Ranked bars", "bars"), ("change over time", "Line with a target", "line"), ("a total and its parts", "Stacked columns", "stacked"), ("shares of a whole", "Ring", "ring"), ("from a start to an end number", "Step chart", "waterfall"), ("a link between two things", "Scatter", "scatter"), ("exact numbers", "Table", "table"), ("many cases at once", "Colour table", "heat"), ("is our number normal?", "Compare with others", "bench"),
 ("an icon", "Icon pages", "icons0"), ("the same thing moving", "Morph steps", "morphhow"), ("points one by one", "Fade on click", "a1"), ("a chart bar by bar", "Chart animation", "a3"), ("a part, then back", "Zoom", "zoom"), ("a back-up slide", "Links", "links"), ("good and bad slides", "Do’s and don’ts", "d1"), ("simpler words", "Say this, not that", "words"), ("is my deck ready?", "Final check", "check1"), ("how to fix a problem", "Quick fixes", "fix")])
tr = trans
for s in allS: ia.transition(s, tr.get(s.slide_id, "fade"))
ia.sections(k.prs, [("Start here", 0)] + [(ITEMS[i][0], num[d.slide_id] - 1) for i, d in enumerate(DIVS)])
k.save(OUT, "Studio Template Kit: full library"); print(len(allS), "slides"); import json; json.dump({q: num[s.slide_id] for q, s in reg.items()}, open(OUT + ".json", "w"))
