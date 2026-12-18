"""kitlib: building blocks for the class template kit (python-pptx).

Every shape uses THEME colours and the THEME font, so Design > Variants > Colors recolours a whole deck at once.
Positions are in inches on a 13.333 x 7.5 slide. The content zone is x 0.47-12.96, y 1.5-6.7.
"""
import copy, io, os, random, re, subprocess, uuid, zipfile
from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE as CT, XL_LABEL_POSITION as LP, XL_TICK_LABEL_POSITION as TP, XL_TICK_MARK as TM
from pptx.enum.dml import MSO_THEME_COLOR as TC, MSO_LINE
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT, CONTENT_TYPE as CTY
from pptx.opc.packuri import PackURI
from pptx.opc.package import Part
from pptx.parts.slide import SlideLayoutPart
from pptx.util import Emu, Inches, Pt
import interactive as ia

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "Product Sans"
# role -> theme slot. Text on any of these colours is always INK.
MAIN, SOFT, STRONG, SAND, HI, HIP = TC.ACCENT_1, TC.ACCENT_2, TC.ACCENT_3, TC.ACCENT_4, TC.ACCENT_5, TC.ACCENT_6
INK, WHITE = TC.TEXT_1, TC.BACKGROUND_1
NAVY, GREY, LINE = RGBColor(0x16, 0x3E, 0x64), RGBColor(0x65, 0x65, 0x65), RGBColor(0xBF, 0xBF, 0xBF)
PALETTES = {  # main, soft, strong, sand, highlight, pale highlight
    "Orange (default)": ("FFB586", "FFE2CF", "FF8A52", "F4F0EB", "5DB7B5", "D6EDEC"),
    "Green":            ("A9C9A4", "DDEBDA", "7DAF78", "F3F3EC", "E8A15C", "FAE6D2"),
    "Blue":             ("9CC3E6", "DCEAF7", "6BA3D6", "F0F3F6", "F2B35E", "FCEBD2"),
    "Plum":             ("CDB2DB", "ECE1F2", "AC87C2", "F5F2F6", "8CC29A", "DFF0E3"),
}
L, C, R = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
TOP, MID, BOT = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE, MSO_ANCHOR.BOTTOM
P, A, RN = ia.P, ia.A, ia.R
X0, X1, Y0, Y1 = .47, 12.96, 1.5, 6.62
CW = X1 - X0
E = lambda v: int(round(v * 914400))


# ------------------------------------------------------------------ theme and layouts
def _clr(name, v):
    return f'<a:{name}><a:srgbClr val="{v}"/></a:{name}>'


def colour_scheme(name, pal):
    """The <a:clrScheme> for one palette. Text is dark grey; the studio navy stays as the second dark colour."""
    return (f'<a:clrScheme name="{name}">' + _clr("dk1", "262626") + _clr("lt1", "FFFFFF") + _clr("dk2", "0E2841") + _clr("lt2", "E8E8E8")
            + "".join(_clr(f"accent{i + 1}", v) for i, v in enumerate(pal)) + _clr("hlink", "163E64") + _clr("folHlink", "163E64") + "</a:clrScheme>")


def set_theme(prs, palette="Orange (default)"):
    th = [r.target_part for r in prs.slide_masters[0].part.rels.values() if r.reltype == RT.THEME][0]
    t = th.blob.decode("utf8")
    t = re.sub(r"<a:clrScheme.*?</a:clrScheme>", colour_scheme("Studio " + palette.split(" ")[0], PALETTES[palette]), t, flags=re.S)
    for f in ("majorFont", "minorFont"):
        t = re.sub(rf'(<a:{f}>\s*)<a:latin [^>]*/>', rf'\1<a:latin typeface="{FONT}"/>', t)
    t = t.replace('name="Office Theme"', 'name="Studio Template Kit"')
    th._blob = t.encode("utf8")


NSD = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
       'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')


def _fill(c):
    if c is None: return ""
    return f'<a:solidFill><a:{"srgbClr" if len(c) == 6 and c != "accent" and not c.startswith("acc") else "schemeClr"} val="{c}"/></a:solidFill>'


def ph(i, kind, name, box, prompt, sz=12, bold=False, color="tx1", align="l", anchor="t", bullets=False):
    """One layout placeholder. kind: title, body, pic, chart, tbl."""
    x, y, w, h = map(E, box)
    t = {"title": 'type="title"', "pic": f'type="pic" idx="{i}"', "chart": f'type="chart" idx="{i}"', "tbl": f'type="tbl" idx="{i}"',
         "body": f'type="body" sz="quarter" idx="{i}"'}[kind]
    rp = f'sz="{sz * 100}" b="{int(bold)}"'
    def lvl(n, mar, ind, bu):
        return (f'<a:lvl{n}pPr marL="{mar}" indent="{ind}" algn="{align}"><a:lnSpc><a:spcPct val="100000"/></a:lnSpc><a:spcBef><a:spcPts val="{600 if bullets else 0}"/></a:spcBef>'
                f'{bu}<a:defRPr {rp}>{_fill(color)}<a:latin typeface="+mn-lt"/></a:defRPr></a:lvl{n}pPr>')
    dot = '<a:buClr><a:schemeClr val="accent3"/></a:buClr><a:buFont typeface="Arial"/><a:buChar char="&#8226;"/>'
    ls = lvl(1, 171450, -171450, dot) + lvl(2, 400050, -171450, dot) if bullets else lvl(1, 0, 0, "<a:buNone/>")
    bg = '<a:solidFill><a:schemeClr val="accent4"/></a:solidFill>' if kind in ("pic", "chart", "tbl") else ""
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{100 + i}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph {t} hasCustomPrompt="1"/></p:nvPr></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>{bg}</p:spPr>'
            f'<p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}"><a:normAutofit/></a:bodyPr><a:lstStyle>{ls}</a:lstStyle><a:p><a:r><a:rPr lang="en-GB"/><a:t>{prompt}</a:t></a:r></a:p></p:txBody></p:sp>')


def static(i, box, runs, align="l"):
    x, y, w, h = map(E, box)
    rr = "".join(f'<a:r><a:rPr lang="en-GB" sz="{int(sz * 100)}" b="{int(b)}">{_fill(c)}<a:latin typeface="+mn-lt"/></a:rPr><a:t>{t}</a:t></a:r>' for t, sz, b, c in runs)
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Label {i}"/><p:cNvSpPr txBox="1"/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0"/><a:lstStyle/><a:p><a:pPr algn="{align}"/>{rr}</a:p></p:txBody></p:sp>')


SEC = ph(10, "body", "Section", (.47, .64, 9, .22), "SECTION NAME", 12, True, "7F7F7F")
TIT = ph(0, "title", "Title", (.47, .88, 12.49, .3), "Write the main message here as one short sentence", 16, True)
SRC = static(60, (.35, 7.25, 1.1, .2), [("Source/Figure –", 10.5, True, "163E64")]) + ph(11, "body", "Source", (1.5, 7.265, 9.9, .2), "Where the facts or pictures come from", 9, False, "7F7F7F")
GRP = static(61, (8.4, 7.11, 2.9, .2), [("Group / Student Name:", 10.5, True, "163E64")], "r") + ph(12, "body", "Group name", (11.37, 7.11, 1.6, .2), "Group 00", 10.5 and 10, True, "7F7F7F")
BASE = SEC + TIT + SRC + GRP
LAYOUTS = [
    ("Title only", BASE, True),
    ("Text", BASE + ph(13, "body", "Text", (.47, 1.5, 12.49, 5.1), "Main points. Keep each one to two lines.", 12, bullets=True), True),
    ("Text and picture", BASE.replace(f'cx="{E(12.49)}"', f'cx="{E(6.9)}"') + ph(13, "body", "Text", (.47, 1.5, 6.9, 5.1), "Main points. Keep each one to two lines.", 12, bullets=True)
     + ph(14, "pic", "Picture", (7.74, .64, 5.22, 6.28), "Click the icon to add a picture or map"), True),
    ("Two columns", BASE + "".join(ph(13 + 2 * k, "body", f"Heading {k + 1}", (.47 + k * 6.37, 1.5, 6.12, .3), "Heading", 16, True, "163E64")
     + ph(14 + 2 * k, "body", f"Text {k + 1}", (.47 + k * 6.37, 1.95, 6.12, 4.65), "Main points", 12, bullets=True) for k in range(2)), True),
    ("Three columns", BASE + "".join(ph(13 + 2 * k, "body", f"Heading {k + 1}", (.47 + k * 4.25, 1.5, 3.99, .3), "Heading", 16, True, "163E64")
     + ph(14 + 2 * k, "body", f"Text {k + 1}", (.47 + k * 4.25, 1.95, 3.99, 4.65), "Main points", 12, bullets=True) for k in range(3)), True),
    ("Chart and facts", BASE + ph(13, "body", "Chart heading", (.47, 1.5, 8.2, .3), "What the chart shows, with the unit", 16, True, "163E64") + ph(14, "chart", "Chart", (.47, 1.95, 8.2, 4.65), "Click the icon to add a chart")
     + ph(15, "body", "Facts heading", (9.1, 1.5, 3.86, .3), "What this tells us", 16, True, "163E64") + ph(16, "body", "Facts", (9.1, 1.95, 3.86, 4.65), "Two to four short facts", 12, bullets=True), True),
    ("Table", BASE + ph(14, "tbl", "Table", (.47, 1.5, 12.49, 5.1), "Click the icon to add a table"), True),
    ("Full picture", BASE + ph(14, "pic", "Picture", (.47, 1.5, 12.49, 5.1), "Click the icon to add a picture, map or drawing"), True),
    ("Picture row", BASE + "".join(ph(13 + 2 * k, "pic", f"Picture {k + 1}", (.47 + k * 4.25, 1.5, 3.99, 4.3), "Add a picture")
     + ph(14 + 2 * k, "body", f"Caption {k + 1}", (.47 + k * 4.25, 5.95, 3.99, .6), "Caption: what we should notice", 12) for k in range(3)), True),
    ("Contents or divider", "", False),
]


def add_layouts(prs, studio="Finance and Accounting Studio", term="M 2026"):
    """Add real, named layouts with placeholders to the studio format's master."""
    m = prs.slide_masters[0]; base = [l for l in prs.slide_layouts if l.name == "Blank"][0]; pkg = prs.part.package
    ids = m._element.find(P + "sldLayoutIdLst"); out = {}
    for k, (name, body, header) in enumerate(LAYOUTS):
        t = copy.deepcopy(base._element); t.find(P + "cSld").set("name", name); t.attrib.pop("type", None); t.set("userDrawn", "1")
        tree = t.find(P + "cSld").find(P + "spTree")
        if not header:
            for e in list(tree)[2:]: tree.remove(e)
            t.set("showMasterSp", "0")
        for e in etree.fromstring(f"<x {NSD}>{body}</x>"): tree.append(e)
        for n, c in enumerate(t.iter(P + "cNvPr"), 1): c.set("id", str(n))
        for c in t.iter("{http://schemas.microsoft.com/office/drawing/2014/main}creationId"): c.set("id", ia._guid())
        part = SlideLayoutPart.load(PackURI(f"/ppt/slideLayouts/slideLayout{k + 3}.xml"), CTY.PML_SLIDE_LAYOUT, pkg, etree.tostring(t))
        rid = part.relate_to(m.part, RT.SLIDE_MASTER)
        for r_, rel in base.part.rels.items():
            if rel.reltype == RT.IMAGE:
                new = part.relate_to(rel.target_part, RT.IMAGE)
                for b in part._element.iter(A + "blip"):
                    if b.get(RN + "embed") == r_: b.set("_n", new)
        for b in part._element.iter(A + "blip"):
            if b.get("_n"): b.set(RN + "embed", b.attrib.pop("_n"))
        el = ids.makeelement(P + "sldLayoutId", {}); el.set("id", str(2147483700 + k)); el.set(RN + "id", m.part.relate_to(part, RT.SLIDE_LAYOUT)); ids.append(el)
        out[name] = part.slide_layout
    return out


# ------------------------------------------------------------------ the kit
ICON_SRC = os.environ.get("KIT_ICONS", os.path.join(HERE, "..", "icons"))


class Kit:
    def __init__(self, base=None, palette="Orange (default)"):
        self.prs = Presentation(base or os.path.join(HERE, "studio_format.pptx"))
        set_theme(self.prs, palette); self.lay = add_layouts(self.prs)
        self.fmt = list(self.prs.slides); self.keep = []; self.section = ""; self.group = "Group 00"
        self._png = {}

    def drop_format_slides(self):
        ids = self.prs.slides._sldIdLst
        for e in list(ids)[:len(self.fmt)]: self.prs.part.drop_rel(e.rId); ids.remove(e)

    # -------- slides
    def slide(self, title=None, layout="Title only", source=None, section=None, notes=None, group=None):
        s = self.prs.slides.add_slide(self.lay[layout]); self.keep.append(s)
        f = {p.placeholder_format.idx: p for p in s.placeholders}
        if 0 in f and title: f[0].text_frame.text = title
        if 10 in f: f[10].text_frame.text = (section or self.section).upper()
        if 11 in f:
            if source: f[11].text_frame.text = source
            else: f[11]._element.getparent().remove(f[11]._element)
        if 12 in f: f[12].text_frame.text = group or self.group
        if notes: s.notes_slide.notes_text_frame.text = notes
        return s

    def ph(self, s, idx): return [p for p in s.placeholders if p.placeholder_format.idx == idx][0]

    # -------- shapes
    def shape(self, s, kind, x, y, w, h, fill=SAND, line=None, lw=1.0, name=None):
        b = s.shapes.add_shape(kind, E(x), E(y), E(w), E(h)); self._plain(b)
        self.color(b.fill, fill); self.outline(b, line, lw)
        if name: b.name = name
        return b

    def _plain(self, b):
        st = b._element.find(P + "style")
        if st is not None: b._element.remove(st)

    def color(self, fill, c):
        if c is None: fill.background(); return
        fill.solid()
        if isinstance(c, RGBColor): fill.fore_color.rgb = c
        else: fill.fore_color.theme_color = c

    def outline(self, b, c, lw=1.0):
        if c is None: b.line.fill.background(); return
        self.color(b.line.fill, c); b.line.width = Pt(lw)

    def box(self, s, x, y, w, h, fill=SAND, **k): return self.shape(s, S.RECTANGLE, x, y, w, h, fill, **k)
    def dot(self, s, x, y, d, fill=MAIN, **k): return self.shape(s, S.OVAL, x, y, d, d, fill, **k)

    def text(self, s, x, y, w, h, t, size=12, bold=False, color=INK, align=L, anchor=TOP, name=None, spacing=None):
        """t: a string, or a list of paragraphs; a paragraph is a string or a list of (text, bold[, size[, colour]]) runs."""
        b = s.shapes.add_textbox(E(x), E(y), E(w), E(h)); f = b.text_frame; f.word_wrap = True
        f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0; f.vertical_anchor = anchor
        for i, par in enumerate(t if isinstance(t, list) else [t]):
            p = f.paragraphs[0] if i == 0 else f.add_paragraph(); p.alignment = align
            if spacing and i: p.space_before = Pt(spacing)
            for run in ([(par, bold)] if isinstance(par, str) else par):
                r = p.add_run(); r.text = run[0]; r.font.bold = run[1]; r.font.size = Pt(run[2] if len(run) > 2 else size)
                c = run[3] if len(run) > 3 else color
                if isinstance(c, RGBColor): r.font.color.rgb = c
                else: r.font.color.theme_color = c
        if name: b.name = name
        return b

    def label(self, b, t, size=12, bold=True, align=C, anchor=MID, color=INK, inset=.08):
        """Write text inside a shape."""
        f = b.text_frame; f.word_wrap = True; f.vertical_anchor = anchor
        f.margin_left = f.margin_right = E(inset); f.margin_top = f.margin_bottom = E(.04)
        for i, par in enumerate(t if isinstance(t, list) else [t]):
            p = f.paragraphs[0] if i == 0 else f.add_paragraph(); p.alignment = align
            for run in ([(par, bold)] if isinstance(par, str) else par):
                r = p.add_run(); r.text = run[0]; r.font.bold = run[1]; r.font.size = Pt(run[2] if len(run) > 2 else size)
                if isinstance(color, RGBColor): r.font.color.rgb = color
                else: r.font.color.theme_color = color
        return b

    def line(self, s, x1, y1, x2, y2, color=LINE, w=1.0, dash=False, arrow=False, name=None):
        c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2)); self._plain(c)
        self.color(c.line.fill, color); c.line.width = Pt(w)
        if dash: c.line.dash_style = MSO_LINE.DASH
        if arrow:
            ln = c.line._get_or_add_ln(); ln.append(etree.fromstring(f'<a:tailEnd {NSD} type="triangle" w="med" len="med"/>'))
        if name: c.name = name
        return c

    def curve(self, s, pts, color=MAIN, w=2.5, close=False, fill=None, name=None):
        fb = s.shapes.build_freeform(E(pts[0][0]), E(pts[0][1])); fb.add_line_segments([(E(a), E(b)) for a, b in pts[1:]], close=close)
        sh = fb.convert_to_shape(); self._plain(sh); self.color(sh.fill, fill); self.outline(sh, color, w)
        if name: sh.name = name
        return sh

    # -------- icons: PNG for old versions, SVG inside so PowerPoint can recolour it (Graphics Format > Graphics Fill)
    def _icon_files(self, name):
        if name not in self._png:
            f = os.path.join(ICON_SRC, "svg", name + ".svg")
            png = subprocess.run(["rsvg-convert", "-w", "192", "-h", "192", f], capture_output=True, check=True).stdout
            self._png[name] = (png, open(f, "rb").read())
        return self._png[name]

    def icon(self, s, name, x, y, d, label=None):
        png, svg = self._icon_files(name)
        pic = s.shapes.add_picture(io.BytesIO(png), E(x), E(y), E(d), E(d)); pic.name = label or "Icon " + name
        key = f"/ppt/media/icon-{name}.svg"; pkg = self.prs.part.package
        part = self.__dict__.setdefault("_svg", {}).get(name)
        if part is None: part = self._svg[name] = Part(PackURI(key), "image/svg+xml", pkg, svg)
        rid = s.part.relate_to(part, RT.IMAGE); blip = pic._element.find(".//" + A + "blip")
        blip.append(etree.fromstring(f'<a:extLst {NSD}><a:ext uri="{{96DAC541-7B7A-43D3-8B79-37D633B846F1}}"><asvg:svgBlip xmlns:asvg="http://schemas.microsoft.com/office/drawing/2016/SVG/main" r:embed="{rid}"/></a:ext></a:extLst>'))
        c = pic._element.find(".//" + P + "cNvPr"); c.set("descr", name.replace("-", " ") + " icon")
        return pic

    def badge(self, s, name, x, y, d=.62, fill=MAIN):
        """An icon in a circle: the house style for every icon. Returns (circle, icon)."""
        o = self.dot(s, x, y, d, fill); k = d * .26
        return o, self.icon(s, name, x + k, y + k, d - 2 * k)

    def fact(self, s, icon, x, y, w, head, text, fill=MAIN, d=.62, hs=16):
        """Icon + short value + one-line caption."""
        o, p = self.badge(s, icon, x, y, d, fill)
        a = self.text(s, x + d + .18, y - .01, w - d - .18, .28, head, hs, True); b = self.text(s, x + d + .18, y + .3, w - d - .18, .42, text, 12)
        return [o, p, a, b]

    # -------- charts
    def style_chart(self, ch, legend=False):
        ch.has_legend = legend; ch.has_title = False; ch.font.size = Pt(12); ch.font.color.theme_color = INK; ch.font.name = FONT
        if legend:
            from pptx.enum.chart import XL_LEGEND_POSITION
            ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False

    def axes(self, ch, vmax=None, unit=None, fmt="#,##0", hide_values=False, grid=False, vmin=None):
        v, c = ch.value_axis, ch.category_axis
        v.has_major_gridlines = grid; v.major_tick_mark = TM.NONE; c.major_tick_mark = TM.NONE; c.has_major_gridlines = False
        c.tick_label_position = TP.LOW
        for a in (v, c): a.format.line.width = Pt(.75); a.format.line.color.rgb = LINE
        v.tick_labels.number_format = fmt; v.tick_labels.number_format_is_linked = False
        if vmax is not None: v.maximum_scale = vmax
        if vmin is not None: v.minimum_scale = vmin
        if hide_values: v.visible = False
        elif unit:
            v.has_title = True; t = v.axis_title.text_frame; t.text = unit; r = t.paragraphs[0].runs[0]; r.font.size = Pt(12); r.font.bold = False

    def chart(self, s, kind, x, y, w, h, cats, series, colors, legend=False, labels=True, fmt="#,##0", gap=55, overlap=None, vmax=None, unit=None,
              hi=None, hide_values=False, label_pos=None, vmin=None, alt="", grid=False):
        """series: {name: values}. hi: {point index: colour} for the first series."""
        cd = CategoryChartData(); cd.categories = cats
        for n, v in series.items(): cd.add_series(n, v)
        gf = s.shapes.add_chart(kind, E(x), E(y), E(w), E(h), cd); ch = gf.chart; self.style_chart(ch, legend); pl = ch.plots[0]
        if kind not in (CT.DOUGHNUT, CT.PIE): self.axes(ch, vmax, unit, fmt, hide_values, grid, vmin)
        is_line = kind in (CT.LINE, CT.LINE_MARKERS)
        if not is_line and kind not in (CT.DOUGHNUT, CT.PIE, CT.AREA): pl.gap_width = gap
        if overlap is not None: pl.overlap = overlap
        for i, (se, c) in enumerate(zip(pl.series, colors)):
            if kind in (CT.DOUGHNUT, CT.PIE): break
            if is_line:
                se.smooth = False; self.color(se.format.line.fill, c); se.format.line.width = Pt(2.5)
                from pptx.enum.chart import XL_MARKER_STYLE
                se.marker.style = XL_MARKER_STYLE.NONE
            else:
                self.color(se.format.fill, c)
                if hasattr(se, "invert_if_negative"): se.invert_if_negative = False
        if kind in (CT.DOUGHNUT, CT.PIE):
            for j, c in enumerate(colors): pt = pl.series[0].points[j]; self.color(pt.format.fill, c); self.color(pt.format.line.fill, WHITE)
        for j, c in (hi or {}).items(): self.color(pl.series[0].points[j].format.fill, c)
        if labels:
            pl.has_data_labels = True; d = pl.data_labels; d.number_format = fmt; d.number_format_is_linked = False; d.font.size = Pt(12); d.font.bold = True
            if label_pos: d.position = label_pos
        if alt: gf._element.find(".//" + P + "cNvPr").set("descr", alt)
        return gf

    def waterfall(self, s, x, y, w, h, cats, steps, vmax, unit):
        """steps: [(value, 'total'|'step'|'end')]; a running total is worked out for you."""
        base, up, run = [], [], 0
        for v, k in steps:
            if k == "total": base.append(0); up.append(v); run = v
            elif k == "end": base.append(0); up.append(run)
            else: base.append(min(run, run + v)); up.append(abs(v)); run += v
        gf = self.chart(s, CT.COLUMN_STACKED, x, y, w, h, cats, {"Hidden base": base, "Value": up}, [None, MAIN], labels=False, gap=45, overlap=100, vmax=vmax, unit=unit, vmin=0)
        se = gf.chart.plots[0].series[1]
        for i, (v, k) in enumerate(steps):
            self.color(se.points[i].format.fill, {"total": STRONG, "end": HI, "step": SOFT}[k])
            d = se.points[i].data_label; d.has_text_frame = True; d.text_frame.text = f"{run if k == 'end' else v:,}".replace("-", "−"); d.position = LP.INSIDE_END if k != "step" else LP.CENTER
            r = d.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(12); r.font.bold = True
        return gf

    # -------- tables
    def table(self, s, x, y, widths, rows, row_h=.42, head=MAIN, size=12, align=None, hi_rows=(), first_bold=True):
        gf = s.shapes.add_table(len(rows), len(widths), E(x), E(y), E(sum(widths)), E(row_h * len(rows))); t = gf.table
        tp = t._tbl.tblPr
        for k in list(tp.attrib): del tp.attrib[k]
        for e in list(tp): tp.remove(e)
        tp.set("firstRow", "1"); etree.SubElement(tp, A + "tableStyleId").text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
        for j, w in enumerate(widths): t.columns[j].width = E(w)
        for i, row in enumerate(rows):
            t.rows[i].height = E(row_h)
            for j, v in enumerate(row):
                c = t.cell(i, j); c.vertical_anchor = MID; c.margin_left = c.margin_right = E(.1); c.margin_top = c.margin_bottom = E(.03)
                self.color(c.fill, head if i == 0 else HIP if i in hi_rows else SAND if i % 2 == 0 else WHITE)
                p = c.text_frame.paragraphs[0]; p.alignment = (align[j] if align else L); r = p.add_run(); r.text = str(v); r.font.size = Pt(size)
                r.font.bold = i == 0 or (j == 0 and first_bold); r.font.color.theme_color = INK
        return gf

    # -------- links
    def button(self, s, x, y, w, label, icon, target=None, tip=""):
        b = self.box(s, x, y, w, .3, SAND, name="Button " + label); self.label(b, label, 12, True, L, inset=0); b.text_frame.margin_left = E(.33); b.text_frame.word_wrap = False
        i = self.icon(s, icon, x + .09, y + .05, .2)
        for h in (b, i):
            if target is None: ia.back_link(h, tip or "Go back")
            else: ia.link(h, target, tip or "Go to " + label.lower())
        return b

    def save(self, path, title):
        c = self.prs.core_properties; c.title = title; c.author = "Studio Template Kit"; c.last_modified_by = "Studio Template Kit"; c.keywords = "template"
        for s in self.prs.slides:
            for e in list(s._element.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}endParaRPr")): pass
        self.prs.save(path)


# ------------------------------------------------------------------ object animations (markup taken from files made in PowerPoint)
class Anim:
    """Build a click sequence, then call .apply().
        a = Anim(slide); a.click().fade(s1); a.after().wipe(s2); a.click().out(s1).fade(s3); a.apply()
    click(): next effect waits for a click. after(): plays when the last one ends. together(): plays with the last one."""
    def __init__(self, slide):
        self.s = slide; self.n = 2; self.clicks = []; self.mode = "click"; self.bld = []; self.gr = {}

    def _id(self): self.n += 1; return self.n
    def click(self): self.mode = "click"; return self
    def after(self): self.mode = "after"; return self
    def together(self): self.mode = "with"; return self

    def _add(self, shape, pid, cls, sub, body, dur, extra="", graphic=None, attrs=""):
        if not self.clicks and self.mode != "click": self.clicks.append([[0, []]]); self.auto = True
        if self.mode == "click": self.clicks.append([[0, []]])
        elif self.mode == "after":
            t = self.clicks[-1]; d0, ef = t[-1]
            if ef: t.append([d0 + max(e[1] for e in ef), []])
        g = self.gr.setdefault(shape.shape_id, -1) + 1; self.gr[shape.shape_id] = g
        grp = 0 if graphic else g
        is_pic = etree.QName(shape._element).localname == "pic" or etree.QName(shape._element).localname == "cxnSp" or etree.QName(shape._element).localname == "grpSp"
        node = {"click": "clickEffect", "after": "afterEffect", "with": "withEffect"}[self.mode]
        gid = "" if is_pic else f' grpId="{grp}"'
        xml = (f'<p:par><p:cTn id="@" presetID="{pid}" presetClass="{cls}" presetSubtype="{sub}"{attrs} fill="hold"{gid} nodeType="{node}">'
               f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par>')
        self.clicks[-1][-1][1].append((xml, dur))
        if not is_pic and graphic is None:
            self.bld.append(f'<p:bldP spid="{shape.shape_id}" grpId="{grp}" animBg="1"/>')
        self.mode = "with"; return self

    def _t(self, shape, g=""): return f'<p:tgtEl><p:spTgt spid="{shape.shape_id}">{g}</p:spTgt></p:tgtEl>' if g else f'<p:tgtEl><p:spTgt spid="{shape.shape_id}"/></p:tgtEl>'
    def _show(self, shape, g=""):
        return (f'<p:set><p:cBhvr><p:cTn id="@" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{self._t(shape, g)}'
                f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>')
    def _eff(self, shape, flt, dur, way="in", g=""):
        return f'<p:animEffect transition="{way}" filter="{flt}"><p:cBhvr><p:cTn id="@" dur="{dur}"/>{self._t(shape, g)}</p:cBhvr></p:animEffect>'

    def _many(self, shapes): return shapes if isinstance(shapes, (list, tuple)) else [shapes]
    def appear(self, shapes):
        for h in self._many(shapes): self._add(h, 1, "entr", 0, self._show(h), 1)
        return self
    def fade(self, shapes, dur=500):
        for h in self._many(shapes): self._add(h, 10, "entr", 0, self._show(h) + self._eff(h, "fade", dur), dur)
        return self
    def wipe(self, shapes, side="left", dur=500):
        sub = {"up": 1, "right": 2, "down": 4, "left": 8}[side]
        for h in self._many(shapes): self._add(h, 22, "entr", sub, self._show(h) + self._eff(h, f"wipe({side})", dur), dur)
        return self
    def out(self, shapes, dur=500):
        for h in self._many(shapes):
            hide = (f'<p:set><p:cBhvr><p:cTn id="@" dur="1" fill="hold"><p:stCondLst><p:cond delay="{dur - 1}"/></p:stCondLst></p:cTn>{self._t(h)}'
                    f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="hidden"/></p:to></p:set>')
            self._add(h, 10, "exit", 0, self._eff(h, "fade", dur, "out") + hide, dur)
        return self
    def grow(self, shapes, pct=115, dur=600):
        """Emphasis: grow, then return to normal size."""
        for h in self._many(shapes):
            self._add(h, 6, "emph", 0, f'<p:animScale><p:cBhvr><p:cTn id="@" dur="{dur}" fill="hold"/>{self._t(h)}</p:cBhvr><p:by x="{pct * 1000}" y="{pct * 1000}"/></p:animScale>', dur, attrs=' autoRev="1"')
        return self
    def move(self, shapes, dx, dy, dur=1000):
        """Straight motion path, in inches."""
        for h in self._many(shapes):
            self._add(h, 42, "path", 0, f'<p:animMotion origin="layout" path="M 0 0 L {dx / 13.3333:.5f} {dy / 7.5:.5f} " pathEditMode="relative" rAng="0" ptsTypes="AA"><p:cBhvr><p:cTn id="@" dur="{dur}" fill="hold"/>'
                      f'{self._t(h)}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr></p:animMotion>', dur, attrs=' accel="50000" decel="50000"')
        return self
    def chart(self, gf, n, side="down", dur=500):
        """One click per category: the axes first, then each bar."""
        for i in range(-1, n):
            g = '<a:chart seriesIdx="-3" categoryIdx="-3" bldStep="gridLegend"/>' if i < 0 else f'<a:chart seriesIdx="-4" categoryIdx="{i}" bldStep="category"/>'
            self.click(); g = f"<p:graphicEl>{g}</p:graphicEl>"
            self._add(gf, 22, "entr", 4, self._show(gf, g) + self._eff(gf, "wipe(down)", dur, g=g), dur, graphic=True)
        self.bld.append(f'<p:bldGraphic spid="{gf.shape_id}" grpId="0"><p:bldSub><a:bldChart bld="category"/></p:bldSub></p:bldGraphic>'); return self

    def apply(self):
        out = ""
        for k, steps in enumerate(self.clicks):
            inner = "".join(f'<p:par><p:cTn id="@" fill="hold"><p:stCondLst><p:cond delay="{d}"/></p:stCondLst><p:childTnLst>{"".join(x for x, _ in ef)}</p:childTnLst></p:cTn></p:par>' for d, ef in steps)
            first = getattr(self, "auto", False) and k == 0
            cond = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if first else "")
            out += f'<p:par><p:cTn id="@" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>'
        n = [2]
        def num(_): n[0] += 1; return f'id="{n[0]}"'
        out = re.sub('id="@"', num, out); bld = "".join(dict.fromkeys(self.bld))
        x = (f'<p:timing {NSD}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek">'
             f'<p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{out}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
             f'<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
             + (f"<p:bldLst>{bld}</p:bldLst>" if bld else "") + "</p:timing>")
        el = etree.fromstring(x); root = self.s._element; ext = root.find(P + "extLst")
        (ext.addprevious(el) if ext is not None else root.append(el))
