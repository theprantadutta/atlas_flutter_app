"""App Store screenshots for Atlas: iPhone 6.9" (1320x2868) and iPad 13" (2064x2752).

Takes raw simulator captures and sets them in a device frame under a caption,
in the Daylight style of the hand made set. Captions come from the CAPTIONS
table in compose_localized.py, so Play and the App Store say the same thing.

Raw captures:  ios_screenshots/<name>.png    ipad_screenshots/<name>.png
Output:        ios_app_store_screenshots[_id|_es-419]/<nn>_<name>.png  (iPad alike)

Usage (from atlas_flutter_app/):
  python3 tool/screenshots/compose_ios.py [--device ios|ipad] [--lang en]
Requires Google Chrome, which renders the pages headless.
"""

import argparse
import ast
import html
import pathlib
import re
import subprocess
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Order on the store page, and the caption each one borrows.
SHOTS = [
    ("atlas_globe", "05_atlas_globe.png", "ink"),
    ("habits", "02_habits.png", "canvas"),
    ("aurora_letter", "03_aurora_letter.png", "ink"),
    ("home", "01_home.png", "canvas"),
    ("aurora_chat", "04_aurora_chat.png", "letter"),
    ("insights", "06_insights.png", "canvas"),
    ("goals", "07_goals.png", "letter"),
    ("achievements", "08_achievements.png", "ink"),
]

DEVICES = {
    "ios": dict(w=1320, h=2868, pad=114, top=164, kick=34, head=122, sub=46, frame_w=946,
                frame_top=832, bezel=24, radius=132, align="left"),
    "ipad": dict(w=2064, h=2752, pad=120, top=170, kick=38, head=140, sub=54, frame_w=1560,
                 frame_top=640, bezel=30, radius=84, align="center"),
}

THEMES = {
    "canvas": dict(bg="#F4F1EA", fg="#16140F", sub="#5C574C", a=".62"),
    "ink": dict(bg="#16140F", fg="#FFFFFF", sub="#D8D2C6", a=".85"),
    "letter": dict(bg="linear-gradient(160deg,#FFE7D6,#FFDDE3 45%,#E9E2FF)", fg="#16140F", sub="#5C574C", a=".45"),
}

SPARK = "M50 0 C54 34 66 46 100 50 C66 54 54 66 50 100 C46 66 34 54 0 50 C34 46 46 34 50 0Z"


def captions():
    """The CAPTIONS literal, read without importing (that needs scipy etc.)."""
    src = (ROOT / "tool/screenshots/compose_localized.py").read_text(encoding="utf-8")
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "CAPTIONS":
            return ast.literal_eval(node.value)
    raise SystemExit("CAPTIONS not found")


def page(d, theme, caption, shot):
    kicker, head, sub = caption
    t, c = THEMES[theme], d["align"] == "center"
    # A one line headline shrinks once it is longer than about 26 characters.
    size = int(d["head"] * min(1, 26 / len(" ".join(head)))) if c else d["head"]
    headline = " ".join(head) if c else "<br>".join(html.escape(x) for x in head)
    sub = html.escape(re.sub(r"\s+", " ", sub))
    font = (ROOT / "assets/fonts").as_uri()
    inner = d["radius"] - d["bezel"]
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:D;src:url({font}/FunnelDisplay-ExtraBold.ttf)}}
@font-face{{font-family:K;src:url({font}/FunnelSans-Bold.ttf)}}
@font-face{{font-family:S;src:url({font}/FunnelSans-Medium.ttf)}}
*{{margin:0;box-sizing:border-box}}
body{{width:{d['w']}px;height:{d['h']}px;overflow:hidden;position:relative;background:{t['bg']};color:{t['fg']}}}
.glow{{position:absolute;right:-18%;top:-{int(d['w'] * .42)}px;width:{int(d['w'] * .98)}px;height:{int(d['w'] * .98)}px;border-radius:50%;
 background:radial-gradient(circle,#FFB36B 0,#FF5E62 40%,#8E6CFF 62%,transparent 71%);filter:blur({int(d['w'] * .06)}px);opacity:{t['a']}}}
.cap{{position:absolute;left:{d['pad']}px;right:{d['pad']}px;top:{d['top']}px;text-align:{d['align']}}}
.k{{font:{d['kick']}px K;letter-spacing:.15em;display:flex;align-items:center;gap:20px;justify-content:{'center' if c else 'flex-start'}}}
h1{{font:{size}px/1.0 D;letter-spacing:-.045em;margin:{int(d['kick'] * 1.1)}px 0 {int(d['sub'] * .75)}px;{'white-space:nowrap' if c else ''}}}
p{{font:{d['sub']}px/1.35 S;color:{t['sub']};text-wrap:balance}}
.f{{position:absolute;left:{(d['w'] - d['frame_w']) // 2}px;top:{d['frame_top']}px;width:{d['frame_w']}px;padding:{d['bezel']}px;background:#0B0A08;
 border-radius:{d['radius']}px;box-shadow:0 50px 130px rgba(22,20,15,.30),0 0 0 2px rgba(255,255,255,.13)}}
.f img{{display:block;width:100%;border-radius:{inner}px}}
</style><div class=glow></div><div class=cap><div class=k><svg width={int(d['kick'] * 1.5)} height={int(d['kick'] * 1.5)} viewBox="0 0 100 100">
<defs><linearGradient id=g x1=0 y1=0 x2=1 y2=1><stop stop-color="#FFB36B"/><stop offset=.5 stop-color="#FF5E62"/><stop offset=1 stop-color="#8E6CFF"/></linearGradient></defs>
<path fill="url(#g)" d="{SPARK}"/></svg>{html.escape(kicker)}</div><h1>{headline}</h1><p>{sub}</p></div>
<div class=f><img src="{shot.as_uri()}"></div>"""


def render(url, png, d, tmp):
    """Headless Chrome writes the file but does not always exit, so stop it ourselves."""
    png.unlink(missing_ok=True)
    chrome = subprocess.Popen(
        [CHROME, "--headless=new", "--hide-scrollbars", "--allow-file-access-from-files", "--no-first-run",
         f"--user-data-dir={tmp}/c", "--force-device-scale-factor=1", f"--window-size={d['w']},{d['h']}",
         f"--screenshot={png}", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(300):
            if png.exists() and png.read_bytes()[-8:-4] == b"IEND":
                return
            time.sleep(.2)
        raise SystemExit(f"Chrome did not render {png.name}")
    finally:
        chrome.kill()
        chrome.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--device", choices=DEVICES)
    ap.add_argument("--lang", choices=["en", "id", "es-419"])
    ap.add_argument("--only")
    a = ap.parse_args()
    caps = captions()
    with tempfile.TemporaryDirectory() as tmp:
        for dev in [a.device] if a.device else DEVICES:
            d = DEVICES[dev]
            for lang in [a.lang] if a.lang else ["en", "id", "es-419"]:
                out = ROOT / (f"{dev}_app_store_screenshots" + ("" if lang == "en" else f"_{lang}"))
                out.mkdir(exist_ok=True)
                for i, (name, cap, theme) in enumerate(SHOTS, 1):
                    if a.only and a.only != name:
                        continue
                    f = pathlib.Path(tmp) / "p.html"
                    f.write_text(page(d, theme, caps[cap][lang], ROOT / f"{dev}_screenshots/{name}.png"), encoding="utf-8")
                    png = out / f"{i:02d}_{name}.png"
                    render(f.as_uri(), png, d, tmp)
                    print(png.relative_to(ROOT))


if __name__ == "__main__":
    main()
