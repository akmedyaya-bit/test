"""Build the hieroglyph background paper: python3 build.py  (needs the font woff2 path as argv[1])."""
import base64, random, sys, pathlib

FONT = base64.b64encode(pathlib.Path(sys.argv[1]).read_bytes()).decode()
PAGES = 30          # 28 cover a standard 36" x 48" trifold, plus 2 spares
CELLS = 10          # glyph cells per row; 8.5in / 10 = 0.85in pitch, so pages line up side by side
random.seed(7)

GLYPHS = [0x13080, 0x132F9, 0x131A3, 0x13153, 0x13143, 0x13000, 0x13050, 0x13193, 0x130ED,
          0x131F3, 0x13216, 0x132AA, 0x133CF, 0x1308B, 0x1313F, 0x131CB, 0x13191, 0x1339B,
          0x132F4, 0x13283, 0x1337F, 0x130C0, 0x1309D, 0x1320E, 0x133A1, 0x13171, 0x132B9,
          0x132BD, 0x13184, 0x131EF, 0x13250, 0x130D2, 0x1319B, 0x131FC, 0x13079, 0x1302D]
SMALL = [0x1308B, 0x13216, 0x133CF, 0x132AA, 0x131CB, 0x13171, 0x132F4, 0x13191, 0x1313F, 0x13153, 0x131F3]
INK = ["navy"] * 6 + ["red", "nile", "gold"]
g = lambda c: f"&#x{c:X};"

def row():
    out, i = [], 0
    while i < CELLS:
        if i <= CELLS - 3 and random.random() < 0.06:          # a royal cartouche across 3 cells
            name = "".join(f'<span class="{random.choice(INK)}">{g(random.choice(SMALL))}</span>'
                           for _ in range(random.randint(3, 4)))
            out.append(f'<div class="cart">{name}</div>')
            i += 3
        else:
            out.append(f'<div class="cell {random.choice(INK)}"><span>{g(random.choice(GLYPHS))}</span></div>')
            i += 1
    return f'<div class="row">{"".join(out)}</div>'

def page():
    units = "".join('<div class="frieze"></div><div class="gap"></div>' + row() +
                    '<div class="line"></div>' + row() + '<div class="gap"></div>' for _ in range(4))
    return f'<section class="page">{units}</section>'

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Hieroglyph paper</title><style>
@font-face {{ font-family: Hiero; src: url(data:font/woff2;base64,{FONT}) format("woff2"); }}
@page {{ size: letter portrait; margin: 0; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
:root {{ --navy:#14254a; --gold:#c9962b; --red:#a3221c; --nile:#1f6f8b; --pap:#ecd9ac; }}
.page {{ width: 8.5in; height: 11in; overflow: hidden; break-after: page;
  background: radial-gradient(ellipse at 30% 20%, #f4e6c2 0, transparent 60%),
              radial-gradient(ellipse at 80% 85%, #e2c993 0, transparent 55%),
              repeating-linear-gradient(90deg, rgba(150,110,40,.06) 0 2px, transparent 2px 9px),
              repeating-linear-gradient(0deg, rgba(150,110,40,.05) 0 3px, transparent 3px 13px), var(--pap); }}
.page:last-child {{ break-after: auto; }}
.frieze {{ height: .3in; border-top: 2px solid var(--navy); border-bottom: 2px solid var(--navy);
  background: repeating-linear-gradient(90deg,
     var(--navy) 0 .1in, var(--gold) .1in .2125in, var(--red) .2125in .3125in, var(--gold) .3125in .425in,
     var(--nile) .425in .525in, var(--gold) .525in .6375in, var(--red) .6375in .7375in, var(--gold) .7375in .85in); }}
.gap {{ height: .15in; }}
.line {{ height: .15in; position: relative; }}
.line::before {{ content: ""; position: absolute; left: 0; right: 0; top: .055in; height: .04in; background: var(--gold); }}
.row {{ height: 1in; display: flex; }}
.cell {{ width: .85in; display: flex; align-items: center; justify-content: center;
  font: 52pt/1 Hiero; -webkit-text-stroke: 1.6px currentColor; }}
.cell span {{ display: inline-block; white-space: nowrap; }}
.cart {{ width: 2.55in; margin: .1in .08in; border: 3px solid var(--navy); border-right-width: 9px;
  border-radius: .4in / .4in; display: flex; align-items: center; justify-content: space-evenly;
  font: 36pt/1 Hiero; -webkit-text-stroke: 1.2px; padding: 0 .12in; background: rgba(255,248,225,.45); }}
.navy {{ color: var(--navy); }} .red {{ color: var(--red); }} .nile {{ color: var(--nile); }} .gold {{ color: #a8761a; }}
</style></head><body>{"".join(page() for _ in range(PAGES))}<script>
document.fonts.ready.then(() => document.querySelectorAll('.cell span').forEach(s => {{
  const max = 0.78 * 96, w = s.getBoundingClientRect().width;
  if (w > max) s.style.transform = `scale(${{max / w}})`;
}}));
</script></body></html>"""
pathlib.Path(__file__).with_name("hieroglyph-paper.html").write_text(html)
