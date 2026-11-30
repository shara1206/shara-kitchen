#!/usr/bin/env python3
"""
make_stickers.py — turn the menu-sticker PNGs into the web copies used by the site.

Source PNGs stay in Google Drive (never in this repo): My Drive/Photo/手帐素材/menu-stickers/
  Windows: G:\\My Drive\\Photo\\手帐素材\\menu-stickers
  Mac:     ~/Library/CloudStorage/GoogleDrive-<account>/My Drive/Photo/手帐素材/menu-stickers
The script finds that folder by itself on either computer (Google Drive for desktop must be running).
Pass the folder as the first argument only if it can't.

    python3 assets/stickers/make_stickers.py --only 236 --lg 236   # new dish that has a recipe page: sm/236 + lg/236
    python3 assets/stickers/make_stickers.py --only 236            # new menu dish, no recipe page: sm/236 only
    python3 assets/stickers/make_stickers.py --only 25 --lg 25     # existing dish just got a recipe page: lg/025
    python3 assets/stickers/make_stickers.py                       # rebuild every sticker (see note below)
    python3 assets/stickers/make_stickers.py "<folder>" --only 236 # source folder given by hand

(Windows: `python` instead of `python3`.)
Use --only for day-to-day work. A full rebuild opens all ~235 PNGs (~1.8 MB each): on a Mac where Drive
streams files, that downloads ~420 MB first. --only opens just the files you name.

Source PNGs: 1254x1254 transparent, named NNN-菜名.png in category subfolders
(mapping: 菜名与文件对照表.csv there; the site's copy with page links is index.csv here).
Each sticker is trimmed to its visible pixels, centred in a 4:3 transparent canvas, saved as WebP:
    sm/NNN.webp  160x120  q80  (~8 KB)   menu.html icon / picture card — every menu dish
    lg/NNN.webp  640x480  q82  (~80 KB)  recipe-page header — only dishes that have a recipe page
An lg/ file is (re)made when it already exists or its number is given with --lg.
Needs Pillow (pip install pillow).
"""
import argparse, csv, glob, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DRIVE_SUBPATH = os.path.join("My Drive", "Photo", "手帐素材", "menu-stickers")


def find_source():
    """Locate the Drive sticker folder on this computer; return its path or exit with a hint."""
    home = os.path.expanduser("~")
    candidates = []
    # Mac: Google Drive for desktop mounts under ~/Library/CloudStorage/GoogleDrive-<account>/
    candidates += glob.glob(os.path.join(home, "Library", "CloudStorage", "GoogleDrive-*", DRIVE_SUBPATH))
    # Windows: a drive letter (G: by default), or a mirrored "My Drive" folder in the user profile
    if os.name == "nt":
        candidates += [f"{letter}:\\{DRIVE_SUBPATH}" for letter in "GHIJKLMNOPQRSTUVWXYZDEF"]
    candidates += [os.path.join(home, DRIVE_SUBPATH), os.path.join(home, "Google Drive", DRIVE_SUBPATH)]
    found = []
    for c in candidates:
        if os.path.isdir(c) and os.path.realpath(c) not in {os.path.realpath(f) for f in found}:
            found.append(c)
    if len(found) == 1:
        return found[0]
    if not found:
        sys.exit("Can't find the Drive folder My Drive/Photo/手帐素材/menu-stickers on this computer.\n"
                 "Is Google Drive for desktop running? Or pass the folder as the first argument.")
    sys.exit("Found more than one sticker folder — pass the one to use as the first argument:\n  "
             + "\n  ".join(found))


def fit(im, w, h, margin):
    alpha = im.getchannel("A").point(lambda p: 255 if p > 12 else 0)
    c = im.crop(alpha.getbbox())
    s = min(w * (1 - 2 * margin) / c.width, h * (1 - 2 * margin) / c.height)
    c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.LANCZOS)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(c, ((w - c.width) // 2, (h - c.height) // 2), c)
    return out


def main():
    ap = argparse.ArgumentParser(description="Make sm/ and lg/ WebP stickers from the Drive PNGs.",
                                 epilog="Example: python3 assets/stickers/make_stickers.py --only 236 --lg 236")
    ap.add_argument("src", nargs="?", help="sticker source folder (default: found automatically)")
    ap.add_argument("--only", type=int, nargs="+", metavar="N",
                    help="process only these sticker numbers (opens only those PNGs)")
    ap.add_argument("--lg", type=int, nargs="+", default=[], metavar="N",
                    help="also make lg/NNN.webp for these numbers (dishes with a recipe page)")
    args = ap.parse_args()

    src = args.src or find_source()
    if not os.path.isdir(src):
        sys.exit(f"Not a folder: {src}")
    only = set(args.only) if args.only else None
    extra_lg = set(args.lg)
    if only is not None and extra_lg - only:
        print("note: --lg " + " ".join(str(n) for n in sorted(extra_lg - only))
              + " skipped — not in --only")

    os.makedirs(os.path.join(HERE, "sm"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "lg"), exist_ok=True)
    have_lg = {int(f[:3]) for f in os.listdir(os.path.join(HERE, "lg")) if f.endswith(".webp")}

    # Match by file name first, so --only never opens (or downloads) the other PNGs.
    pngs = sorted(glob.glob(os.path.join(src, "*", "[0-9][0-9][0-9]-*.png")))
    if only is not None:
        pngs = [p for p in pngs if int(os.path.basename(p)[:3]) in only]
        missing = only - {int(os.path.basename(p)[:3]) for p in pngs}
        if missing:
            sys.exit("No PNG named NNN-菜名.png for: " + ", ".join(f"{n:03d}" for n in sorted(missing))
                     + f"\n(looked in the category subfolders of {src})")

    done = []
    for p in pngs:
        n = int(os.path.basename(p)[:3])
        im = Image.open(p).convert("RGBA")
        fit(im, 160, 120, 0.03).save(os.path.join(HERE, "sm", f"{n:03d}.webp"), "WEBP", quality=80, method=6)
        make_lg = n in have_lg or n in extra_lg
        if make_lg:
            fit(im, 640, 480, 0.02).save(os.path.join(HERE, "lg", f"{n:03d}.webp"), "WEBP", quality=82, method=6)
        print(f"{n:03d}", "sm" + (" + lg" if make_lg else ""), "←", os.path.relpath(p, src))
        done.append(n)
    print(f"done: {len(done)} sticker{'s' if len(done) != 1 else ''}")

    # Remind about the site's mapping file — check.py and the pages rely on it.
    try:
        with open(os.path.join(HERE, "index.csv"), encoding="utf-8-sig") as f:
            listed = {int(r[0]) for r in csv.reader(f) if r and r[0].isdigit()}
        new = [n for n in done if n not in listed]
        if new:
            print("add to assets/stickers/index.csv: " + ", ".join(f"{n:03d}" for n in new))
    except FileNotFoundError:
        pass


if __name__ == "__main__":
    main()
