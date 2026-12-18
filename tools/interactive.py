"""Interactive delivery for a finished deck: morphs, transitions, slide zooms, links, sections, and a checker.

Work on a deck opened with python-pptx, AFTER the slides are final (slide order fixed, renders available):

    from pptx import Presentation
    import interactive as ia
    prs = Presentation("deck.pptx"); s = list(prs.slides)
    ia.pair(s[1], shape_a, s[2], shape_b, "card1")          # same object on two consecutive slides
    ia.transition(s[2], "morph", 1500)                       # goes on the SECOND slide of the pair
    ia.slide_zoom(prs, s[2], s[6], "render/slide-07.png", x, y, w, "Projects", returns=False)
    ia.hot_area(s[4], x, y, w, h, s[9], "Open P1")           # invisible click area over a card
    ia.link(button, s[2], "Go to the map"); ia.back_link(button2, "Back")
    ia.sections(prs, [("Opening", 0), ("Portfolio", 3)])
    prs.save("deck_interactive.pptx")

    python interactive.py deck_interactive.pptx              # check every link, zoom and morph pair

Read references/interactivity.md for when to use each one. Positions are in inches.
"""
import os, random, re, sys, tempfile, uuid
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Inches

NS = dict(p="http://schemas.openxmlformats.org/presentationml/2006/main",
          a="http://schemas.openxmlformats.org/drawingml/2006/main",
          r="http://schemas.openxmlformats.org/officeDocument/2006/relationships",
          mc="http://schemas.openxmlformats.org/markup-compatibility/2006",
          p14="http://schemas.microsoft.com/office/powerpoint/2010/main",
          p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main",
          pslz="http://schemas.microsoft.com/office/powerpoint/2016/slidezoom",
          p166="http://schemas.microsoft.com/office/powerpoint/2016/6/main")
DECL = " ".join(f'xmlns:{k}="{v}"' for k, v in NS.items())
P, A, R, MC = (f"{{{NS[k]}}}" for k in ("p", "a", "r", "mc"))


def _x(text):
    return etree.fromstring(text)


def _esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def _guid():
    return "{%s}" % str(uuid.uuid4()).upper()


# ---------------------------------------------------------------- morph and transitions
def pair(slide_a, shape_a, slide_b, shape_b, name):
    """Force two shapes on consecutive slides to morph into each other. They must be the same kind of object
    (picture to picture, rectangle to rectangle), and the name must be used once per slide."""
    for slide, shape in ((slide_a, shape_a), (slide_b, shape_b)):
        if any(h.name == "!!" + name and h.shape_id != shape.shape_id for h in slide.shapes):
            raise ValueError(f"'!!{name}' is already used on this slide")
        shape.name = "!!" + name


def transition(slide, kind="fade", ms=None):
    """Set one slide transition: "morph", "fade", "push", "wipe" or "cut". Old versions of PowerPoint get a plain fallback."""
    root = slide._element
    for e in list(root):
        if e.tag == P + "transition" or (e.tag == MC + "AlternateContent" and e.find(".//" + P + "transition") is not None):
            root.remove(e)
    if kind == "morph":
        req, inner, fallback, ms = "p159", '<p159:morph option="byObject"/>', "<p:fade/>", ms or 1500
    else:
        inner = {"fade": "<p:fade/>", "push": '<p:push dir="u"/>', "wipe": '<p:wipe dir="l"/>', "cut": "<p:cut/>"}[kind]
        req, fallback, ms = "p14", inner, ms or (600 if kind == "fade" else 800)
    el = _x(f'<mc:AlternateContent {DECL}><mc:Choice Requires="{req}"><p:transition spd="slow" p14:dur="{ms}">{inner}'
            f'</p:transition></mc:Choice><mc:Fallback><p:transition spd="slow">{fallback}</p:transition></mc:Fallback></mc:AlternateContent>')
    after = root.find(P + "clrMapOvr")
    (after if after is not None else root.find(P + "cSld")).addnext(el)     # schema order: before p:timing


# ---------------------------------------------------------------- links
def _hlink(shape):
    return shape._element.find(".//" + A + "hlinkClick")


def link(shape, target, tip=""):
    """Click the shape to jump to a slide. Text boxes lying on top of the shape block the click: use hot_area."""
    shape.click_action.target_slide = target
    if tip:
        _hlink(shape).set("tooltip", tip)


def back_link(shape, tip="Return to the slide you came from"):
    """Click the shape to return to the last slide viewed."""
    c = shape._element.find(".//" + P + "cNvPr")
    for old in c.findall(A + "hlinkClick"):
        c.remove(old)
    c.insert(0, _x(f'<a:hlinkClick {DECL} r:id="" action="ppaction://hlinkshowjump?jump=lastslideviewed" tooltip="{_esc(tip)}"/>'))


def hot_area(slide, x, y, w, h, target, tip):
    """An invisible click area over a card made of several shapes. It has a fully transparent FILL: a shape with
    no fill at all only responds on its outline."""
    b = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    b.shadow.inherit = False
    b.line.fill.background(); b.fill.solid(); b.fill.fore_color.rgb = RGBColor(255, 255, 255)
    b._element.find(f".//{P}spPr/{A}solidFill/{A}srgbClr").append(_x(f'<a:alpha {DECL} val="0"/>'))
    b.name = "Link: " + tip
    link(b, target, tip)
    return b


# ---------------------------------------------------------------- slide zoom
def _creation_id(slide):
    for e in slide._element.iter("{%s}creationId" % NS["p14"]):
        return int(e.get("val"))
    v = random.randrange(1 << 28, 1 << 31)
    slide._element.find(P + "cSld").append(_x(
        f'<p:extLst {DECL}><p:ext uri="{{BB962C8B-B14F-4D97-AF65-F5344CB8AC3E}}"><p14:creationId val="{v}"/></p:ext></p:extLst>'))
    return v


def slide_zoom(prs, slide, target, png, x, y, w, name, returns=False, line="BFBFBF", as_picture=False):
    """A live thumbnail that zooms into another slide. png: a render of the target slide.
    returns=False carries on from the target slide; returns=True comes back here on the next click.
    as_picture=True adds only the clickable picture (for the fallback copy of the deck)."""
    from PIL import Image
    h = w * prs.slide_height / prs.slide_width
    with tempfile.TemporaryDirectory() as d:
        small = os.path.join(d, "zoom.png")
        with Image.open(png) as im:
            im.convert("RGB").resize((960, round(960 * h / w))).save(small)
        _, rimg = slide.part.get_or_add_image_part(small)
    rsld = slide.part.relate_to(target.part, RT.SLIDE)
    sld = next(e.id for e in prs.slides._sldIdLst if prs.part.related_part(e.rId) is target.part)
    i = max(int(e.get("id")) for e in slide._element.iter(P + "cNvPr")) + 1
    X, Y, W, H = (int(v * 914400) for v in (x, y, w, h)); n = _esc(name)
    box = f'<a:off x="{X}" y="{Y}"/><a:ext cx="{W}" cy="{H}"/>'
    rect = f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
    pic = (f'<p:pic {DECL}><p:nvPicPr><p:cNvPr id="{i}" name="Zoom: {n}" descr="Link to {n}"><a:hlinkClick r:id="{rsld}" '
           f'action="ppaction://hlinksldjump"/></p:cNvPr><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
           f'<p:blipFill><a:blip r:embed="{rimg}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm>{box}</a:xfrm>{rect}</p:spPr></p:pic>')
    if as_picture:
        slide.shapes._spTree.append(_x(pic)); return
    slide.shapes._spTree.append(_x(
        f'<mc:AlternateContent {DECL}><mc:Choice Requires="pslz"><p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{i}" name="Zoom: {n}" '
        f'descr="Slide zoom to {n}"/><p:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>'
        f'<p:xfrm>{box}</p:xfrm><a:graphic><a:graphicData uri="{NS["pslz"]}"><pslz:sldZm><pslz:sldZmObj sldId="{sld}" cId="{_creation_id(target)}">'
        f'<pslz:zmPr id="{_guid()}" returnToParent="{int(returns)}" transitionDur="1000"><p166:blipFill><a:blip r:embed="{rimg}"/><a:stretch>'
        f'<a:fillRect/></a:stretch></p166:blipFill><p166:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{W}" cy="{H}"/></a:xfrm>{rect}</p166:spPr>'
        f'</pslz:zmPr></pslz:sldZmObj></pslz:sldZm></a:graphicData></a:graphic></p:graphicFrame></mc:Choice><mc:Fallback>{pic}</mc:Fallback></mc:AlternateContent>'))


# ---------------------------------------------------------------- sections
def sections(prs, starts):
    """starts: [(name, index of its first slide, counted from 0)], in order, the first at 0."""
    ids = [e.id for e in prs.slides._sldIdLst]; out = ""
    if not starts or starts[0][1] != 0:
        raise ValueError("the first section must start at slide index 0")
    for k, (name, b) in enumerate(starts):
        end = starts[k + 1][1] if k + 1 < len(starts) else len(ids)
        out += (f'<p14:section name="{_esc(name)}" id="{_guid()}"><p14:sldIdLst>'
                + "".join(f'<p14:sldId id="{v}"/>' for v in ids[b:end]) + "</p14:sldIdLst></p14:section>")
    root = prs.part._element; ext = root.find(P + "extLst")
    if ext is None:
        ext = etree.SubElement(root, P + "extLst")
    uri = "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}"
    for e in ext.findall(P + "ext"):
        if e.get("uri") == uri:
            ext.remove(e)
    ext.insert(0, _x(f'<p:ext {DECL} uri="{uri}"><p14:sectionLst>{out}</p14:sectionLst></p:ext>'))


# ---------------------------------------------------------------- checker
def check(path):
    """Return (report lines, problems). Covers what check_deck.py and Microsoft's validator do not."""
    prs = Presentation(path); S = list(prs.slides); rep, bad = [], []
    num = {s.part: i for i, s in enumerate(S, 1)}; byid = {e.id: i for i, e in enumerate(prs.slides._sldIdLst, 1)}

    def named(s):
        out = {}
        for h in s.shapes:
            if h.name.startswith("!!"):
                g = h._element.find(".//" + A + "prstGeom"); kind = (etree.QName(h._element).localname, g.get("prst") if g is not None else None)
                out.setdefault(h.name, []).append(kind)
        return out
    for i, s in enumerate(S, 1):
        links = set(); n_links = 0
        for e in s._element.iter(A + "hlinkClick"):
            act, rid = e.get("action") or "", e.get(R + "id"); n_links += 1
            if "hlinksldjump" in act:
                try:
                    t = num.get(s.part.related_part(rid))
                except KeyError:
                    t = None
                if t is None: bad.append(f"slide {i}: a link goes nowhere")
                else: links.add(t)
        if n_links: rep.append(f"slide {i}: {n_links} click targets, to slides {sorted(links)}")
        for z in s._element.iter("{%s}sldZmObj" % NS["pslz"]):
            t = byid.get(int(z.get("sldId"))); pr = z[0]
            if t is None: bad.append(f"slide {i}: a zoom points to a missing slide"); continue
            if z.get("cId") not in [c.get("val") for c in S[t - 1]._element.iter("{%s}creationId" % NS["p14"])]:
                bad.append(f"slide {i}: the zoom to slide {t} has the wrong creation id")
            rep.append(f"slide {i}: zoom to slide {t}, " + ("returns here" if pr.get("returnToParent") in ("1", "true", None) else "carries on"))
        names = named(s)
        bad += [f"slide {i}: morph name {k} is used {len(v)} times" for k, v in names.items() if len(v) > 1]
        if s._element.find(".//{%s}morph" % NS["p159"]) is not None:
            prev = named(S[i - 2]) if i > 1 else {}; m = set(prev) & set(names)
            if not m: bad.append(f"slide {i}: a morph with no matching !! names on slide {i - 1}")
            bad += [f"slide {i}: {k} is a different kind of object on slide {i - 1}" for k in m if prev[k][0] != names[k][0]]
            rep.append(f"slide {i}: morph from slide {i - 1}, {len(m)} matched objects")
    return rep, bad


if __name__ == "__main__":
    report, problems = check(sys.argv[1])
    print("\n".join(report)); print("\n".join("PROBLEM  " + p for p in problems)); print(f"{len(problems)} problem(s)")
    sys.exit(bool(problems))
