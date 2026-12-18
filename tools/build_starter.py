"""Build the starter deck (one per palette) and its .potx template."""
import sys
from parts import *
out, pal = sys.argv[1], sys.argv[2]
k = Kit(palette=pal); k.group = "Group 00"
ITEMS = [("Place", "What we found on the site"), ("People", "What people need"), ("Idea", "What we propose"), ("Money", "What it costs and who pays"), ("Risks", "What could go wrong"), ("Decision", "What we ask for")]
IC = ["map-pin", "users", "lightbulb", "coins", "shield-alert", "goal"]; AS = os.path.join(HERE, "..", "assets")
def new(title, layout="Title only", src="Write who, what and when", n=""): s = k.slide(title, layout, src); s.notes_slide.notes_text_frame.text = n; return s
cov = cover(k, "Project name", "One line that says what the project does, for whom and where")
cov.notes_slide.notes_text_frame.text = "Change the project name, the one-line description, the group number and the student names. Do not move the logos."
con = k.slide(layout="Contents or divider"); con.notes_slide.notes_text_frame.text = "Change the six names to your own parts. Use four to six parts. Change the same names on every divider slide."
k.section = "Summary"; s1 = new("Write your full answer here in one sentence", n="SAY: the answer first. Then explain each card in one sentence.\n\nChange the icon, the number, the label and the caption. Use the last card for the main problem or ask."); number_cards(k, s1, [(i, "Number", "Label", "one short caption") for i in ("users", "ruler", "indian-rupee", "calendar", "trees", "triangle-alert")])
div = []
def part(i, msg): k.section = ITEMS[i][0]; s = divider(k, i, ITEMS, IC[i], msg); s.notes_slide.notes_text_frame.text = "Say in one sentence what this part will show."; div.append(s)
part(0, "Write the main message of this part here")
def fill(s, idx, lines):
    f = k.ph(s, idx).text_frame; f.text = lines[0]
    for q in lines[1:]: f.add_paragraph().text = q
s = new("Say the most important thing about the place", "Text and picture", n="Click the picture frame to add a photo, map or drawing. Keep four to six short points.")
fill(s, 13, ["Point 1: the fact that matters most", "Point 2: what it means for people", "Point 3: what it means for the project", "Point 4: what we still need to check"])
s = new("Say what is near the site, and why it matters"); map_pins(k, s); s.notes_slide.notes_text_frame.text = "Replace the drawn map with your own map. Keep the numbered pins."
part(1, "Write the main message of this part here")
s = new("Say what most people want"); k.text(s, X0, 1.5, 8, .3, "What the chart shows, with the unit", 16, True); k.chart(s, CT.BAR_CLUSTERED, X0, 1.9, 8.1, 4.6, ["Need 5", "Need 4", "Need 3", "Need 2", "Need 1"], {"People": (20, 30, 45, 60, 80)}, [MAIN], hi={4: HI}, fmt='0"%"', hide_values=True, vmax=100, label_pos=LP.OUTSIDE_END, alt="Sample bar chart. Replace with your data"); k.text(s, 9.1, 1.5, 3.8, .3, "What this tells us", 16, True)
for i in range(3): k.fact(s, ["users", "clock", "footprints"][i], 9.1, 2.25 + i * 1.4, 3.85, "Number", "what it means, in a few words", HI if i == 0 else MAIN)
s.notes_slide.notes_text_frame.text = "Right-click the chart > Edit Data. Sort from big to small. Colour only the bar you talk about."
s = new("Compare two groups of people", "Two columns", n="Keep the same order of points in both columns.")
for i in (0, 1): k.ph(s, 13 + 2 * i).text_frame.text = f"Group {i + 1}"; fill(s, 14 + 2 * i, ["Who they are", "What they do here", "What they need", "What they said"])
part(2, "Write the main message of this part here")
new("Say the idea in one sentence", "Full picture", n="Use your best drawing here. One picture, no text on top of it.")
s = new("Say how the idea works, part by part"); pillars(k, s); s.notes_slide.notes_text_frame.text = "Change the names, captions and numbers. Use three to five cards."
s = new("Say how we get there, step by step"); timeline(k, s)
part(3, "Write the main message of this part here")
s = new("Say the total cost and the largest part"); k.table(s, X0, 1.55, [5.49, 2.3, 2.3, 2.4], [["Part", "Rs lakh", "Share, %", "Who pays"]] + [[f"Part {i}", "0", "0", "Name"] for i in range(1, 7)] + [["Total", "0", "100", ""]], row_h=.58, align=[L, R, R, L], hi_rows=(7,)); s.notes_slide.notes_text_frame.text = "Sort from big to small. Round the numbers. Check that the total is right."
part(4, "Write the main message of this part here")
s = new("Say the biggest risk and what you will do about it"); risks(k, s)
part(5, "Write the main message of this part here")
s = new("Say exactly what you ask for, from whom and by when"); decision_bar(k, s)
k.section = "Closing"; s = new("Thank you. Any questions?", src=None); k.text(s, X0, 1.9, 8.3, .8, "Repeat your ask in one sentence", 24, True, NAVY); k.text(s, X0, 2.9, 8.3, .3, "Group 00: write your names here", 12); tower(k, s, 9.6, 6.6, .58, .42, .055); end = s
k.section = "Back-up"; s = new("Sources: who, what, when and where", "Text", None, "List every source: name of the person or office, title, date, web address.")
fill(s, 13, ["Name of person or office, ‘Title’, date, web address", "Our own survey: how many people, where and when", "Our own photos: place and date", "Map: name of the map, date, and what we changed"])
s = new("Back-up: short answers to the questions you expect", n="Write the questions you fear most. Practise the answers aloud.")
k.table(s, X0, 1.55, [5.2, 7.29], [["Question", "Short answer"]] + [[f"Question {i}", "One or two sentences, with a number and a source"] for i in range(1, 8)], row_h=.6)
k.drop_format_slides(); S_ = list(k.prs.slides); con_ = S_[1]; ids = [d.slide_id for d in div]; D = [s for s in S_ if s.slide_id in ids]
for i, d in enumerate(D): y = .78 + (i // 2) * 2.05; x = X0 + (i % 2) * 3.62; k.box(con_, x, y, 3.5, 1.92, SAND); k.badge(con_, IC[i], x + 1.25, y + .25, 1.0); k.text(con_, x + .1, y + 1.4, 3.3, .3, f"0{i + 1}", 16, True, NAVY, C); ia.hot_area(con_, x, y, 3.5, 1.92, d, "Go to " + ITEMS[i][0].lower())
rows(k, con_, ITEMS, None, D)
for i, d in enumerate(D): rows(k, d, ITEMS, i, D)
for s in S_[2:]: k.button(s, 11.9, .09, 1.2, "Contents", "list", con_)
for s in S_: ia.transition(s, "push" if s.slide_id in ids else "fade")
pos = {s.slide_id: i for i, s in enumerate(S_)}
ia.sections(k.prs, [("Opening", 0)] + [(ITEMS[i][0], pos[d]) for i, d in enumerate(ids)] + [("Closing and back-up", pos[end.slide_id])])
k.save(out + ".pptx", "Studio starter deck")
with zipfile.ZipFile(out + ".pptx") as a, zipfile.ZipFile(out + ".potx", "w", zipfile.ZIP_DEFLATED) as b:
    for it in a.infolist():
        d = a.read(it.filename)
        if it.filename == "[Content_Types].xml": d = d.replace(b"presentationml.presentation.main+xml", b"presentationml.template.main+xml")
        b.writestr(it, d)
print(out, len(S_), "slides")
