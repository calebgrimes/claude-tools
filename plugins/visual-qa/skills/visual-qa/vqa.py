#!/usr/bin/env python3
"""visual-qa helper. Commands:
  shoot <file-or-url> [--out=DIR] [theme ...]   screenshots to qa/ beside the file (or DIR); prints metrics JSON
  sheet <qa-dir> [verdicts.json]    contact-sheet.png + table.md in qa/
  selftest                          shoots a planted-fault page, checks overflow is found
"""
import sys, re, json, pathlib, tempfile
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

SIZES = {"desktop": (1440, 900), "phone": (390, 844)}

def shoot(target, extra=None, outdir=None):
    if re.match(r"https?://", target):
        url, out = target, pathlib.Path.cwd() / "qa"; src = ""
    else:
        f = pathlib.Path(target).resolve(); url = f.as_uri(); out = f.parent / "qa"; src = f.read_text(errors="ignore")
    out = pathlib.Path(outdir).resolve() if outdir else out
    out.mkdir(parents=True, exist_ok=True)
    themes = extra or sorted(set(re.findall(r'data-theme\s*=\s*["\']?([\w-]+)', src)) - {"light", "dark"})
    runs = [("light", None), ("dark", None)] + [(t, t) for t in themes]
    metrics = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, theme in runs:
            for dev, (w, h) in SIZES.items():
                ctx = b.new_context(viewport={"width": w, "height": h},
                                    color_scheme="dark" if name == "dark" else "light")
                pg = ctx.new_page(); pg.goto(url); pg.wait_for_timeout(400)
                if theme: pg.evaluate("t=>document.documentElement.setAttribute('data-theme',t)", theme); pg.wait_for_timeout(200)
                m = pg.evaluate("()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,"
                                "wide:[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1)"
                                ".slice(0,5).map(e=>e.tagName+'.'+e.className+': '+(e.textContent||'').trim().slice(0,30))})")
                png = out / f"{dev}-{name}.png"; pg.screenshot(path=str(png), full_page=True); ctx.close()
                metrics.append({"shot": png.name, "h_scroll": m["sw"] > m["iw"], "wide_elements": m["wide"]})
        b.close()
    from PIL import ImageChops
    for m in metrics:  # shortcut: only flags dark == light; other themes are not compared
        if m["shot"].endswith("-dark.png"):
            a, b2 = out / m["shot"], out / m["shot"].replace("dark", "light")
            m["same_as_light"] = ImageChops.difference(Image.open(a).convert("RGB"), Image.open(b2).convert("RGB")).getbbox() is None
    (out / "metrics.json").write_text(json.dumps(metrics, indent=1))
    return metrics

def sheet(qa, verdicts=None):
    qa = pathlib.Path(qa); pngs = sorted(qa.glob("*.png")); pngs = [q for q in pngs if q.name != "contact-sheet.png"]
    cell_h, pad, cols = 520, 12, 4
    tiles = []
    for q in pngs:
        im = Image.open(q).convert("RGB"); im.thumbnail((cell_h, cell_h)); tiles.append((q.name, im))
    if not tiles: sys.exit('no PNGs in ' + str(qa))
    cw = max(i.width for _, i in tiles) + pad; rows = -(-len(tiles) // cols)
    S = Image.new("RGB", (cols * cw + pad, rows * (cell_h + 30) + pad), "white"); d = ImageDraw.Draw(S)
    for n, (name, im) in enumerate(tiles):
        x, y = pad + (n % cols) * cw, pad + (n // cols) * (cell_h + 30)
        d.text((x, y), name, fill="black"); S.paste(im, (x, y + 16)); d.rectangle([x, y + 16, x + im.width, y + 16 + im.height], outline="gray")
    S.save(qa / "contact-sheet.png")
    if verdicts:
        v = json.loads(pathlib.Path(verdicts).read_text())
        L = ["| Screenshot | Rule | Result | Reason |", "|---|---|---|---|"]
        L += [f"| {r['shot']} | {r['rule']} | {'✔ PASS' if r['result']=='PASS' else '✖ FAIL'} | {r.get('reason','')} |" for r in v]
        (qa / "table.md").write_text("\n".join(L) + "\n")
    return qa / "contact-sheet.png"

def selftest():
    d = pathlib.Path(tempfile.mkdtemp())
    (d / "t.html").write_text('<body><h1 style="white-space:nowrap;font-size:40px">Overflowing_title_that_is_far_too_long_for_a_phone</h1></body>')
    m = {x["shot"]: x for x in shoot(str(d / "t.html"))}
    sheet(d / "qa")
    ok = m["phone-light.png"]["h_scroll"] and not m["desktop-light.png"]["h_scroll"] and (d / "qa" / "contact-sheet.png").exists()
    print("SELFTEST", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)

if __name__ == "__main__":
    c, a = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if c == "shoot" and not a: print(__doc__)
    elif c == "shoot":
        o = [x[6:] for x in a if x.startswith("--out=")]; t = [x for x in a[1:] if not x.startswith("--out=")]
        print(json.dumps(shoot(a[0], t, o[0] if o else None), indent=1))
    elif c == "sheet": print(sheet(*a))
    elif c == "selftest": selftest()
    else: print(__doc__)
