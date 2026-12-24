"""HTML for the synthetic notices.

A notice is described once (see specs.py) and drawn in one of six page styles. Field values are
written in the text as [[field:shown text]] so the builder can find where each one sits on the
page; [[p:shown text]] marks a private detail (account number, phone, address).
"""
import html
import re

PAGE_W, PAGE_H = 992, 1403  # A4 at 120 dots per inch

MARK = re.compile(r"\[\[([a-z_]+):(.*?)\]\]", re.S)
NUMERIC = re.compile(r"[\[\]a-z_:₹Rs. 0-9,/()+-]+")


def marked(text: str, hide: dict) -> str:
    """Escape text and turn [[field:value]] into spans the builder can measure."""
    out, pos = [], 0
    for m in MARK.finditer(text):
        out.append(html.escape(text[pos:m.start()], quote=False))
        field, shown = m.group(1), m.group(2)
        cls = f"f f-{field}"
        if field in hide:
            cls += f" hide hide-{hide[field]}"
        out.append(f'<span class="{cls}" data-f="{field}">{html.escape(shown, quote=False)}</span>')
        pos = m.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out).replace("\n", "<br>")


BASE_CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; }
body { width: %(w)dpx; min-height: %(h)dpx; color: #111; }
.page { width: %(w)dpx; min-height: %(h)dpx; padding: 56px 64px 40px; position: relative; }
.hi { font-family: 'Kohinoor Devanagari', 'Devanagari Sangam MN', 'Noto Sans Devanagari', sans-serif; }
table { border-collapse: collapse; width: 100%%; }
td, th { padding: 5px 8px; vertical-align: top; text-align: left; }
.num { text-align: right; }
.org { font-weight: 700; }
.kv td:first-child { width: 44%%; color: #333; }
.to { margin: 14px 0; line-height: 1.45; }
.sign { margin-top: 34px; text-align: right; line-height: 1.4; }
.box { line-height: 2; }
.foot { position: absolute; left: 64px; right: 64px; bottom: 16px; font: 9px Arial, sans-serif; color: #999;
        text-align: center; }
.f { position: relative; white-space: nowrap; }
.hide::after { content: ''; position: absolute; z-index: 5; }
.hide-stain::after { left: -22px; right: -30px; top: -7px; bottom: -22px;
  background: radial-gradient(ellipse at 45%% 50%%, #3d2812 0%%, #4a3218 58%%, rgba(92,64,30,.9) 76%%, rgba(120,90,50,0) 100%%);
  border-radius: 46%% 54%% 58%% 42%% / 55%% 44%% 56%% 45%%; }
.hide-marker::after { left: -10px; right: -12px; top: -3px; bottom: -3px; background: #0b0b0b;
  border-radius: 5px 9px 6px 8px; transform: rotate(-1.2deg); }
.hide-hole::after { left: -18px; right: -24px; top: -7px; bottom: -20px; background: #6f6455;
  border-radius: 38%% 62%% 47%% 53%% / 58%% 41%% 59%% 42%%; box-shadow: inset 3px 4px 7px rgba(0,0,0,.55), 0 0 0 2px #e9e6df; }
.hide-worn::after { left: -260px; right: -260px; top: -9px; bottom: -9px;
  background: linear-gradient(180deg, rgba(255,255,255,0) 0%%, #f4f2ee 22%%, #f1efea 78%%, rgba(255,255,255,0) 100%%); }
""" % {"w": PAGE_W, "h": PAGE_H}

SKINS = {
    # government letter: serif, centred head, double rule
    "govt": """
body { font: 16.5px/1.5 'Times New Roman', Times, serif; }
.head { text-align: center; border-bottom: 4px double #222; padding-bottom: 10px; }
.emblem { width: 58px; height: 58px; border: 2px solid #222; border-radius: 50%; margin: 0 auto 6px; font-size: 26px;
          line-height: 54px; }
.org { font-size: 24px; letter-spacing: .3px; }
.orgline { font-size: 14px; }
.refs { display: flex; justify-content: space-between; margin-top: 12px; font-size: 15px; }
.title { text-align: center; font-weight: 700; text-decoration: underline; font-size: 19px; margin: 18px 0 6px; }
.box { border: 1.5px solid #222; padding: 9px 12px; margin: 12px 0; }
table.t th, table.t td { border: 1px solid #333; }
p { margin: 9px 0; text-align: justify; }
""",
    # utility bill: coloured band, boxes, ruled table
    "utility": """
body { font: 14.5px/1.42 Arial, Helvetica, sans-serif; }
.page { padding: 40px 48px; }
.head { background: #17477a; color: #fff; padding: 14px 18px; display: flex; gap: 14px; align-items: center; }
.emblem { width: 52px; height: 52px; background: #f2b632; color: #17477a; border-radius: 8px; font-size: 26px;
          font-weight: 700; text-align: center; line-height: 52px; flex: none; }
.org { font-size: 22px; }
.orgline { font-size: 12.5px; opacity: .95; }
.title { background: #e7eef6; border: 1px solid #17477a; border-top: 0; padding: 7px 18px; font-weight: 700;
         font-size: 16px; display: flex; justify-content: space-between; }
.refs { display: grid; grid-template-columns: 1fr 1fr; gap: 3px 28px; border: 1px solid #9ab; padding: 9px 12px;
        margin-top: 10px; font-size: 13.5px; }
.to { border: 1px solid #9ab; padding: 8px 12px; }
table.t th { background: #17477a; color: #fff; font-weight: 600; border: 1px solid #17477a; }
table.t td { border: 1px solid #9ab; }
.box { border: 2px solid #b3261e; background: #fff4f2; padding: 10px 14px; margin: 12px 0; font-size: 16px; }
p { margin: 8px 0; }
.small { font-size: 12px; color: #333; }
""",
    # bank letter: letterhead, formal paragraphs
    "letter": """
body { font: 16px/1.55 Georgia, 'Times New Roman', serif; }
.page { padding: 64px 84px 48px; }
.head { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #7a1f3d;
        padding-bottom: 10px; }
.emblem { display: none; }
.org { font-size: 27px; color: #7a1f3d; font-family: Arial, Helvetica, sans-serif; }
.orglines { text-align: right; font: 12.5px/1.4 Arial, Helvetica, sans-serif; color: #333; }
.refs { margin-top: 18px; font-size: 15px; line-height: 1.5; }
.title { font-weight: 700; margin: 16px 0 4px; font-size: 17px; }
.box { border-left: 5px solid #7a1f3d; background: #f7f1f3; padding: 9px 14px; margin: 12px 0; }
table.t th, table.t td { border-bottom: 1px solid #999; }
p { margin: 10px 0; }
.sign { text-align: left; }
""",
    # computer-printed form: fixed-width type, dashed rules
    "printed": """
body { font: 14.5px/1.48 'Courier New', Courier, monospace; }
.page { padding: 46px 52px; }
.head { text-align: center; border-top: 2px dashed #222; border-bottom: 2px dashed #222; padding: 8px 0; }
.emblem { display: none; }
.org { font-size: 19px; text-transform: uppercase; }
.orgline { font-size: 13.5px; }
.title { text-align: center; font-weight: 700; margin: 12px 0 6px; letter-spacing: 2px; }
.refs { margin-top: 8px; }
.to { border-bottom: 1px dashed #222; padding-bottom: 8px; }
table.t th { border-top: 1px dashed #222; border-bottom: 1px dashed #222; }
table.t tr:last-child td { border-bottom: 1px dashed #222; }
.box { border: 1px dashed #222; padding: 8px 10px; margin: 12px 0; font-weight: 700; }
p { margin: 8px 0; }
.refs, .box, p { white-space: pre-wrap; }
""",
    # admit card / slip: bordered card, photo box, grid
    "card": """
body { font: 15px/1.45 Verdana, Arial, sans-serif; }
.page { padding: 44px 48px; }
.frame { border: 3px solid #1d5c3a; padding: 0 0 12px; }
.head { background: #eaf4ee; border-bottom: 3px solid #1d5c3a; padding: 12px 16px; display: flex; gap: 14px;
        align-items: center; }
.emblem { width: 60px; height: 60px; border: 2px solid #1d5c3a; border-radius: 50%; text-align: center; line-height: 56px;
          font-size: 24px; color: #1d5c3a; flex: none; }
.org { font-size: 20px; color: #1d5c3a; }
.orgline { font-size: 12.5px; }
.title { text-align: center; background: #1d5c3a; color: #fff; font-weight: 700; padding: 6px; font-size: 17px;
         letter-spacing: 1px; }
.inner { padding: 4px 16px; }
.photo { float: right; width: 118px; height: 146px; border: 1.5px solid #555; margin: 12px 0 8px 16px; font-size: 11px;
         color: #777; text-align: center; padding-top: 58px; }
table.kv td { border-bottom: 1px dotted #999; }
table.t th, table.t td { border: 1px solid #1d5c3a; }
.box { border: 1.5px solid #1d5c3a; background: #f6fbf8; padding: 8px 12px; margin: 10px 0; }
li { margin: 3px 0; }
p { margin: 8px 0; }
.small, ol { font-size: 13px; }
""",
    # shop receipt: narrow column in the middle of the sheet
    "receipt": """
body { font: 14px/1.4 'Courier New', Courier, monospace; }
.page { padding: 60px 0; }
.slip { width: 560px; margin: 0 auto; border: 1px solid #ccc; padding: 22px 26px; }
.head { text-align: center; border-bottom: 1px solid #222; padding-bottom: 8px; }
.emblem { display: none; }
.org { font-size: 20px; }
.orgline { font-size: 12.5px; }
.title { text-align: center; font-weight: 700; margin: 8px 0; }
.refs { font-size: 13px; }
table.t th { border-top: 1px solid #222; border-bottom: 1px solid #222; }
table.t td, table.t th { padding: 3px 4px; font-size: 13px; }
.box { border-top: 1px solid #222; border-bottom: 1px solid #222; padding: 6px 0; margin: 8px 0; font-weight: 700; }
p { margin: 6px 0; }
.small { font-size: 12px; }
.sign { margin-top: 18px; }
.box, p { white-space: pre-wrap; }
""",
}


def render(spec: dict) -> str:
    hide = spec.get("hide", {})
    m = lambda s: marked(s, hide)  # noqa: E731
    skin = spec["skin"]
    parts = []

    org_lines = "".join(f'<div class="orgline">{m(x)}</div>' for x in spec.get("org_lines", []))
    emblem = f'<div class="emblem">{html.escape(spec.get("emblem", "✦"))}</div>'
    org = f'<div class="org">{m("[[sender:" + spec["org"] + "]]")}</div>'
    if spec.get("org_hi"):
        org += f'<div class="orgline hi">{m(spec["org_hi"])}</div>'
    if skin == "letter":
        parts.append(f'<div class="head"><div>{org}</div><div class="orglines">{org_lines}</div></div>')
    elif skin in ("utility", "card"):
        parts.append(f'<div class="head">{emblem}<div>{org}{org_lines}</div></div>')
    else:
        parts.append(f'<div class="head">{emblem}{org}{org_lines}</div>')

    title = m(spec["title"])
    if spec.get("title_hi"):
        title += f' <span class="hi">/ {m(spec["title_hi"])}</span>'
    if skin == "utility" and spec.get("title_right"):
        title = f'<span>{title}</span><span>{m(spec["title_right"])}</span>'
    title_html = f'<div class="title">{title}</div>'

    body = []
    if spec.get("refs"):
        if skin in ("govt",):
            body.append('<div class="refs">' + "".join(f"<span>{m(r)}</span>" for r in spec["refs"]) + "</div>")
        else:
            body.append('<div class="refs">' + "".join(f"<div>{m(r)}</div>" for r in spec["refs"]) + "</div>")
    if spec.get("photo"):
        body.append('<div class="photo">Affix recent<br>photograph</div>')
    if spec.get("to"):
        name, *addr = spec["to"]
        lines = [m(spec.get("to_label", "To,")), m(f"[[addressee:{name}]]")] if spec.get("to_label", "To,") else [
            m(f"[[addressee:{name}]]")]
        lines += [m(f"[[p:{a}]]") for a in addr]
        body.append('<div class="to">' + "<br>".join(lines) + "</div>")

    for block in spec["blocks"]:
        kind = block[0]
        if kind == "p":
            body.append(f"<p>{m(block[1])}</p>")
        elif kind == "hi":
            body.append(f'<p class="hi">{m(block[1])}</p>')
        elif kind == "small":
            body.append(f'<p class="small">{m(block[1])}</p>')
        elif kind == "box":
            body.append(f'<div class="box">{m(block[1])}</div>')
        elif kind == "kv":
            rows = "".join(f"<tr><td>{m(k)}</td><td>{m(v)}</td></tr>" for k, v in block[1])
            body.append(f'<table class="kv">{rows}</table>')
        elif kind == "table":
            head = "".join(f"<th>{m(h)}</th>" for h in block[1])
            rows = ""
            for row in block[2]:
                cells = "".join(
                    f'<td class="{"num" if i and NUMERIC.fullmatch(c) else ""}">{m(c)}</td>'
                    for i, c in enumerate(row))
                rows += f"<tr>{cells}</tr>"
            body.append(f'<table class="t"><tr>{head}</tr>{rows}</table>')
        elif kind == "list":
            items = "".join(f"<li>{m(x)}</li>" for x in block[1])
            body.append(f"<ol>{items}</ol>")
        elif kind == "sign":
            body.append('<div class="sign">' + "<br>".join(m(x) for x in block[1]) + "</div>")
        else:
            raise ValueError(kind)

    inner = "".join(body)
    if skin == "card":
        page = f'<div class="frame">{parts[0]}{title_html}<div class="inner">{inner}</div></div>'
    elif skin == "receipt":
        page = f'<div class="slip">{parts[0]}{title_html}{inner}</div>'
    else:
        page = parts[0] + title_html + inner

    foot = '<div class="foot">Synthetic test document made for the Sunao evaluation set. Not a real notice.</div>'
    probe = """<script>
window.addEventListener('load', () => {
  const rects = [...document.querySelectorAll('.f')].map(e => {
    const r = e.getBoundingClientRect();
    return {f: e.dataset.f, x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height),
            hidden: e.classList.contains('hide'), text: e.textContent};
  });
  const pre = document.createElement('pre');
  pre.id = 'rects'; pre.style.display = 'none';
  pre.textContent = JSON.stringify({height: document.documentElement.scrollHeight, rects});
  document.body.appendChild(pre);
});
</script>"""
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{BASE_CSS}{SKINS[skin]}</style></head>'
            f'<body><div class="page">{page}{foot}</div>{probe}</body></html>')
