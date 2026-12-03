"""Localized captions for Atlas's Google Play phone screenshots.

The English set in play_store_screenshots/ was composed once by hand and has no
generator. This script keeps everything below the caption (phone frame, app UI,
background) pixel for pixel, and only replaces the caption block:

  1. Find the English kicker word, headline and subline pixels (everything that
     differs from the smooth background) and rebuild the background under them.
     The backgrounds are soft, grain-free gradients, so a harmonic (Laplace) fill
     reconstructs them without visible seams.
  2. Draw the translated caption in the brand fonts at the measured size,
     tracking, colour and baselines of the English set. Text is shaped with
     HarfBuzz so the fonts' GPOS kerning is applied, then rasterised by Pillow.

The four-point spark next to the kicker is left untouched.

Usage (from atlas_flutter_app/):
  python tool/screenshots/compose_localized.py            # writes id and es-419
  python tool/screenshots/compose_localized.py --check-en # re-renders English
                                                          # into a scratch dir
Requires: Pillow, numpy, scipy, uharfbuzz.
"""

from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import uharfbuzz as hb
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_dilation, gaussian_filter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONTS = os.path.join(ROOT, "assets", "fonts")
SRC_DIR = os.path.join(ROOT, "play_store_screenshots")

# ---------------------------------------------------------------- layout
# Measured on the English set (1080 x 1920). All captions are top anchored:
# kicker, two headline lines, then one or two subline lines.
KICKER = dict(font="FunnelSans-Bold.ttf", size=30, track=4.5, x=156, baselines=[153])
HEADLINE = dict(font="FunnelDisplay-ExtraBold.ttf", size=103, track=-5.0, x=97, baselines=[282, 385])
SUBLINE = dict(font="FunnelSans-Medium.ttf", size=39, track=0.5, x=96, baselines=[470, 524])
SUB_MAX_WIDTH = 808         # measured: English sublines wrap between 800 and 815 px
TEXT_RIGHT_LIMIT = 1080 - 60  # nothing may run past this

# Regions in which English caption pixels may be replaced (y0, y1, x0, x1).
# The spark (x < 146) is excluded from the kicker box on purpose.
KICKER_BOX = (110, 175, 148, 1080)
TEXT_BOX = (185, 600, 60, 1080)

# ---------------------------------------------------------------- captions
# (kicker, [headline line 1, headline line 2], subline). A "\n" in a subline is
# a deliberate break (the English 03 subline has one); otherwise it wraps.
CAPTIONS = {
    "01_home.png": {
        "en": ("ATLAS", ["Every day, a", "small sunrise."],
               "See how your day is going and tend what comes next."),
        "id": ("ATLAS", ["Setiap hari,", "fajar kecil."],
               "Lihat bagaimana harimu berjalan dan\nrawat apa yang datang berikutnya."),
        "es-419": ("ATLAS", ["Cada día, un", "amanecer suave."],
                   "Mira cómo va tu día y cuida lo que sigue."),
    },
    "02_habits.png": {
        "en": ("HABITS", ["Habits that", "actually stick."],
               "Week rings and streaks show your rhythm at a glance."),
        "id": ("KEBIASAAN", ["Kebiasaan baik", "yang bertahan."],
               "Cincin mingguan dan streak santai\nmenunjukkan ritmemu sekilas."),
        "es-419": ("HÁBITOS", ["Hábitos que", "sí perduran."],
                   "Anillos semanales y rachas muestran\ntu ritmo de un vistazo."),
    },
    "03_aurora_letter.png": {
        "en": ("AURORA", ["A weekly letter,", "just for you."],
               "Aurora looks back on your week\nwith kindness."),
        "id": ("AURORA", ["Surat mingguan,", "hanya untukmu."],
               "Aurora melihat kembali minggumu\ndengan lembut."),
        "es-419": ("AURORA", ["Cada semana,", "una carta para ti."],
                   "Aurora repasa tu semana con cariño."),
    },
    "04_aurora_chat.png": {
        "en": ("AURORA", ["Talk it through,", "gently."],
               "Ideas from Aurora you can add in one tap."),
        "id": ("AURORA", ["Cerita saja,", "dengan tenang."],
               "Ide dari Aurora yang bisa kamu\ntambahkan dengan sekali ketuk."),
        "es-419": ("AURORA", ["Háblalo,", "con calma."],
                   "Ideas de Aurora que agregas con un toque."),
    },
    "05_atlas_globe.png": {
        "en": ("YOUR ATLAS", ["Grow a world", "as you grow."],
               "Every bit of XP discovers a new place on your globe."),
        "id": ("ATLAS KAMU", ["Kamu tumbuh,", "duniamu juga."],
               "Setiap XP membuka tempat baru\ndi globe milikmu."),
        "es-419": ("TU ATLAS", ["Un mundo que", "crece contigo."],
                   "Cada punto de XP descubre un lugar\nnuevo en tu globo."),
    },
    "06_insights.png": {
        "en": ("INSIGHTS", ["See your", "week clearly."],
               "Your best day, your balance, and where your care went."),
        "id": ("STATISTIK", ["Minggumu,", "terlihat jelas."],
               "Hari terbaikmu, keseimbanganmu, dan\nke mana perhatianmu tercurah."),
        "es-419": ("ESTADÍSTICAS", ["Mira tu semana", "con claridad."],
                   "Tu mejor día, tu equilibrio\ny hacia dónde fue tu cuidado."),
    },
    "07_goals.png": {
        "en": ("GOALS", ["Big goals, one", "step at a time."],
               "Track progress toward what matters most."),
        "id": ("TARGET", ["Target besar,", "langkah kecil."],
               "Pantau progres menuju hal yang\npaling berarti bagimu."),
        "es-419": ("METAS", ["Metas grandes,", "paso a paso."],
                   "Sigue tu avance hacia lo que más te importa."),
    },
    "08_achievements.png": {
        "en": ("ACHIEVEMENTS", ["Celebrate every", "milestone."],
               "Earn badges for the small wins that add up."),
        "id": ("PENCAPAIAN", ["Rayakan setiap", "kemajuan."],
               "Raih lencana untuk kemenangan kecil\nyang terus bertambah."),
        "es-419": ("LOGROS", ["Celebra cada", "pequeño logro."],
                   "Gana insignias por las pequeñas\nvictorias que suman."),
    },
}


# ---------------------------------------------------------------- text
class Face:
    """A font at one size: HarfBuzz for shaping, Pillow for rasterising."""

    _cache: dict = {}

    def __init__(self, font: str, size: float):
        path = os.path.join(FONTS, font)
        key = (path, size)
        if key not in Face._cache:
            blob = hb.Blob.from_file_path(path)
            hbface = hb.Face(blob)
            hbfont = hb.Font(hbface)
            upem = hbface.upem
            Face._cache[key] = (hbfont, upem, ImageFont.truetype(path, size))
        self.hbfont, self.upem, self.pil = Face._cache[key]
        self.size = size

    def layout(self, text: str, track: float):
        """Return [(substring, pen_x)] and the total advance, with kerning and tracking."""
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, {"liga": False, "clig": False, "dlig": False})
        scale = self.size / self.upem
        infos, poss = buf.glyph_infos, buf.glyph_positions
        # group glyphs by cluster so a base + mark stays one draw call
        clusters = []
        x = 0.0
        for i, (info, pos) in enumerate(zip(infos, poss)):
            if not clusters or clusters[-1][0] != info.cluster:
                clusters.append([info.cluster, x])
            x += pos.x_advance * scale
            last_of_cluster = i + 1 == len(infos) or infos[i + 1].cluster != info.cluster
            if last_of_cluster:
                x += track
        out = []
        for j, (c, px) in enumerate(clusters):
            end = clusters[j + 1][0] if j + 1 < len(clusters) else len(text)
            out.append((text[c:end], px))
        return out, x - track if text else 0.0

    def width(self, text: str, track: float) -> float:
        return self.layout(text, track)[1]


def draw_line(cov: Image.Image, spec: dict, text: str, baseline: float, x: float | None = None):
    face = Face(spec["font"], spec["size"])
    d = ImageDraw.Draw(cov)
    x0 = spec["x"] if x is None else x
    pieces, _ = face.layout(text, spec["track"])
    for s, px in pieces:
        d.text((x0 + px, baseline), s, font=face.pil, fill=255, anchor="ls")


def wrap(text: str, spec: dict, max_width: float) -> list[str]:
    face = Face(spec["font"], spec["size"])
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            trial = f"{cur} {w}".strip()
            if cur and face.width(trial, spec["track"]) > max_width:
                lines.append(cur)
                cur = w
            else:
                cur = trial
        if cur:
            lines.append(cur)
    return lines


# ---------------------------------------------------------------- background
def coverage(caption, size) -> np.ndarray:
    """Antialiased coverage (0..1) of a caption drawn with the layout above."""
    w, h = size
    kicker, head, sub = caption
    cov = Image.new("L", (w, h), 0)
    draw_line(cov, KICKER, kicker, KICKER["baselines"][0])
    for line, base in zip(head, HEADLINE["baselines"]):
        draw_line(cov, HEADLINE, line, base)
    for line, base in zip(wrap(sub, SUBLINE, SUB_MAX_WIDTH), SUBLINE["baselines"]):
        draw_line(cov, SUBLINE, line, base)
    return np.asarray(cov).astype(float) / 255.0


def caption_mask(img: np.ndarray, english) -> np.ndarray:
    """Pixels of the English caption text, dilated to cover antialiased edges.

    The English caption is re-rendered with the calibrated layout (it matches the
    original to about a pixel), so the mask hugs the real glyphs. Any pixel that
    still differs from a smooth background right next to it is added as well.
    """
    h, w, _ = img.shape
    allowed = np.zeros((h, w), bool)
    for y0, y1, x0, x1 in (KICKER_BOX, TEXT_BOX):
        allowed[y0:y1, x0:x1] = True
    seed = coverage(english, (w, h)) > 0.02
    # The re-render can drift a few pixels on long headline lines, so also look
    # for leftover glyph pixels in a wide band: predict the background there
    # from outside the band and flag anything that departs from it.
    band = binary_dilation(seed, iterations=18) & allowed
    predicted = fill(img, band)
    stray = (np.abs(img - predicted).max(2) > 8) & band
    mask = binary_dilation(seed, iterations=4) | binary_dilation(stray, iterations=4)
    return mask & allowed


def fill(img: np.ndarray, mask: np.ndarray, iters: int = 250) -> np.ndarray:
    """Harmonic fill of masked pixels from their surroundings."""
    out = img.copy()
    known = (~mask).astype(float)
    # start from a multi scale normalized convolution
    est = np.zeros_like(img)
    have = np.zeros(mask.shape, bool)
    for sigma in (3, 6, 12, 24, 48):
        wsum = gaussian_filter(known, sigma)
        ok = (wsum > 0.05) & ~have
        for c in range(3):
            num = gaussian_filter(img[..., c] * known, sigma)
            est[..., c][ok] = num[ok] / wsum[ok]
        have |= ok
    out[mask] = est[mask]
    ys, xs = np.nonzero(mask)
    if len(ys) == 0:
        return out
    y0, y1 = max(ys.min() - 1, 0), min(ys.max() + 2, img.shape[0])
    x0, x1 = max(xs.min() - 1, 0), min(xs.max() + 2, img.shape[1])
    sub = out[y0:y1, x0:x1]
    m = mask[y0:y1, x0:x1]
    for _ in range(iters):
        avg = 0.25 * (np.roll(sub, 1, 0) + np.roll(sub, -1, 0) + np.roll(sub, 1, 1) + np.roll(sub, -1, 1))
        sub[m] = avg[m]
    return out


def element_coverage(spec, lines, size) -> np.ndarray:
    cov = Image.new("L", size, 0)
    for line, base in zip(lines, spec["baselines"]):
        draw_line(cov, spec, line, base)
    return np.asarray(cov).astype(float) / 255.0


def text_color(img: np.ndarray, spec, lines) -> np.ndarray:
    """The solid colour of one English text element: median of fully covered pixels."""
    h, w, _ = img.shape
    core = element_coverage(spec, lines, (w, h)) > 0.99
    # erode by one pixel so a sub pixel misregistration can't pull in background
    core &= ~binary_dilation(~core, iterations=1)
    return np.median(img[core], 0)


# ---------------------------------------------------------------- compose
CAP_H = 620  # rows that hold the caption; the phone frame starts below this


def compose(src: str, caption, english, out_path: str | None):
    rgba = Image.open(src).convert("RGBA")
    full = np.asarray(rgba.convert("RGB"))
    img = full[:CAP_H].astype(float)
    h, w, _ = img.shape
    mask = caption_mask(img, english)
    bg = fill(img, mask)

    en_k, en_h, en_s = english
    colors = [
        text_color(img, KICKER, [en_k]),
        text_color(img, HEADLINE, en_h),
        text_color(img, SUBLINE, wrap(en_s, SUBLINE, SUB_MAX_WIDTH)),
    ]

    kicker, head, sub = caption
    if len(head) != 2:
        raise ValueError(f"{os.path.basename(src)}: headline must be two lines: {head}")
    sub_lines = wrap(sub, SUBLINE, SUB_MAX_WIDTH)
    if len(sub_lines) > 2:
        raise ValueError(f"{os.path.basename(src)}: subline wraps to {len(sub_lines)} lines: {sub_lines}")

    result = bg.copy()
    problems = []
    for (spec, lines), color in zip([(KICKER, [kicker]), (HEADLINE, head), (SUBLINE, sub_lines)], colors):
        face = Face(spec["font"], spec["size"])
        for line in lines:
            right = spec["x"] + face.width(line, spec["track"])
            if right > TEXT_RIGHT_LIMIT:
                problems.append(f"'{line}' ends at x={right:.0f}")
        a = element_coverage(spec, lines, (w, h))[..., None]
        result = result * (1 - a) + color[None, None, :] * a

    final = full.copy()
    final[:CAP_H] = np.clip(np.round(result), 0, 255).astype(np.uint8)
    im = Image.fromarray(final, "RGB").convert("RGBA")
    if out_path:
        im.save(out_path, optimize=True)
    return im, problems, sub_lines, colors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-en", metavar="DIR", help="re-render the English captions into DIR")
    ap.add_argument("--only", help="process just this file name")
    args = ap.parse_args()

    langs = ["en"] if args.check_en else ["id", "es-419"]
    ok = True
    for lang in langs:
        out_dir = args.check_en or os.path.join(ROOT, f"play_store_screenshots_{lang}")
        os.makedirs(out_dir, exist_ok=True)
        for name, caps in CAPTIONS.items():
            if args.only and name != args.only:
                continue
            _, problems, sub_lines, colors = compose(
                os.path.join(SRC_DIR, name), caps[lang], caps["en"], os.path.join(out_dir, name))
            status = "OK" if not problems else "CHECK: " + "; ".join(problems)
            cs = " ".join("#%02X%02X%02X" % tuple(int(round(v)) for v in c) for c in colors)
            print(f"{lang:7} {name:22} colors={cs} sub={sub_lines}  {status}")
            ok &= not problems
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
