#!/usr/bin/env python3
"""Checks, packs and unpacks AlkuGram skins (.alkuskin). Python 3.8+, no packages needed.

  python3 alkuskin.py check  <skin folder>
  python3 alkuskin.py pack   <skin folder> [-o out.alkuskin]
  python3 alkuskin.py unpack <file.alkuskin> <new folder>

The rules are the ones AlkuGram for Android applies on import. The pages are compiled when loom-compile is found:
--compiler PATH, the LOOM_COMPILE variable, or PATH.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MIN_ENGINE, ENGINE = 24, 35  # build 69 takes only 24
SCREENS = ("settings", "chats")
MAX_FILES, MAX_FILE, MAX_PHOTO, MAX_PACKAGE = 64, 512 * 1024, 1536 * 1024, 2 * 1024 * 1024
ID = re.compile(r"[a-z0-9][a-z0-9_.-]{0,40}\Z")
FILE = re.compile(r"[a-z0-9_-]{1,40}\.(loom|json|png|jpg)\Z")
PNG = b"\x89PNG\r\n\x1a\n"
HEX = re.compile(r"#[0-9a-fA-F]{6}\Z")
HEX_ALPHA = re.compile(r"#(?:[0-9a-fA-F]{2})?[0-9a-fA-F]{6}\Z")
SINGLE = ("accent", "background", "card", "text", "secondary", "separator", "onAccent", "bubbleIn", "bubbleInText", "bubbleOutText")
FONTS = ("inter", "rubik", "golos", "manrope", "montserrat", "nunito", "opensans", "raleway", "exo2", "comfortaa", "jetbrains")
TABS = ("chats", "news", "contacts", "calls", "settings", "profile")
MAX_WALLPAPER_SIDE, MAX_TAB_SIDE = 4096, 512
COLORS = {"text", "secondary", "background", "card", "separator", "chevron", "pressed", "accent", "badge", "badgeText", "clear"}
COLOR_CALL = re.compile(r"\.(?:color|foreground|background|fill|tint|pressColor|border|borderColor|pressTint)\(\s*\.([A-Za-z]\w*)")
FUNCTIONS = {"settings": {"window", "profile", "settings", "open"}, "chats": {"row"}}
PARTS = ("row", "avatar", "name", "date", "text", "badge", "line")
TEXTS = ("name", "date", "text", "author")
INSTALL = ("loom-compile not found: the pages were NOT compiled. Install it once (needs Rust, https://rustup.rs):\n"
           "  cargo install --git https://github.com/TelegramMessenger/loom-rs "
           "--rev a6a0e2f5fe340fbb8d957f76aa40f8be8737c182 loom-compile")


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def code_only(source):
    """The page without // comments and with its strings kept."""
    return re.sub(r'("(?:\\.|[^"\\\n])*")|//[^\n]*', lambda m: m.group(1) or "", source)


def check_manifest(data, errors, warnings):
    try:
        manifest = json.loads(data.decode("utf-8"))
    except ValueError as e:
        errors.append(f"manifest.json: {e}")
        return None
    if not isinstance(manifest, dict):
        errors.append("manifest.json: must be an object")
        return None
    skin = manifest.get("id")
    if not isinstance(skin, str) or not ID.match(skin):
        errors.append("manifest.json: id must be 1-41 of a-z 0-9 _ . - and start with a letter or a digit")
    elif skin in ("builtin", "ios"):
        errors.append(f"manifest.json: the id {skin} belongs to a built-in skin")
    engine = manifest.get("engine")
    if not is_int(engine) or not MIN_ENGINE <= engine <= ENGINE:
        errors.append(f"manifest.json: engine must be {ENGINE}, or {MIN_ENGINE} for a skin that must work in build 69")
    name = manifest.get("name")
    if not isinstance(name, str) or not name.strip() or len(name.strip()) > 40:
        warnings.append("manifest.json: name must be 1-40 characters, or the app shows the id")
    if not is_int(manifest.get("version", 1)):
        errors.append("manifest.json: version must be a whole number")
    screens = manifest.get("screens", [])
    if not isinstance(screens, list):
        errors.append('manifest.json: screens must be a list, such as ["settings", "chats"] or []')
        screens = []
    for screen in screens:
        if screen not in SCREENS:
            errors.append(f"manifest.json: unknown screen {screen!r}; there are {', '.join(SCREENS)}")
    palette = manifest.get("palette") or {}
    if not isinstance(palette, dict):
        errors.append("manifest.json: palette must be an object")
        palette = {}
    if "accent" in palette and not HEX.match(str(palette["accent"])):
        warnings.append("manifest.json: palette.accent must be #RRGGBB, or the app ignores it")
    for key in palette:
        if key != "accent":
            warnings.append(f"manifest.json: palette.{key} is ignored, only accent is read")
    manifest["screens"] = [s for s in screens if s in SCREENS]
    return manifest


def picture_size(data):
    """(width, height) of a PNG or a JPEG, or None."""
    if data.startswith(PNG) and data[12:16] == b"IHDR" and len(data) >= 24:
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if not data.startswith(b"\xff\xd8"):
        return None
    at = 2
    while at + 9 <= len(data):
        if data[at] != 0xFF:
            return None
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(data[at + 7:at + 9], "big"), int.from_bytes(data[at + 5:at + 7], "big")
        else:
            at += 2 + int.from_bytes(data[at + 2:at + 4], "big")
    return None


def contrast(a, b):
    def light(color):
        parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        red, green, blue = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
        return 0.2126 * red + 0.7152 * green + 0.0722 * blue
    high, low = sorted((light(a), light(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def check_palette(theme, palette, files, errors, warnings):
    where = f"style.{theme}"
    if not isinstance(palette, dict):
        errors.append(f"{where}: must be an object")
        return
    for name in sorted(set(palette) - set(SINGLE) - {"bubbleOut", "wallpaper", "keys"}):
        warnings.append(f"{where}.{name} is ignored, the app has no such color")
    good = {}
    for name in SINGLE:
        if name in palette:
            if isinstance(palette[name], str) and HEX.match(palette[name]):
                good[name] = palette[name]
            else:
                errors.append(f"{where}.{name}: {palette[name]!r} is not #RRGGBB")
    for name in ("bubbleOut", "wallpaper"):
        value = palette.get(name)
        if name not in palette:
            continue
        if name == "wallpaper" and isinstance(value, str) and not value.startswith("#"):
            if not FILE.match(value) or not value.endswith((".png", ".jpg")):
                errors.append(f"{where}.wallpaper: {value!r} is not a .jpg or .png file name")
            elif value not in files:
                errors.append(f"{where}.wallpaper: {value} is missing")
            else:
                size = picture_size(files[value])
                if not size or not 0 < min(size) <= max(size) <= MAX_WALLPAPER_SIDE:
                    errors.append(f"{value}: not a picture, or a side over {MAX_WALLPAPER_SIDE} pixels")
            continue
        colors = [value] if isinstance(value, str) else value
        if not isinstance(colors, list) or not 1 <= len(colors) <= 4 or not all(isinstance(c, str) and HEX.match(c) for c in colors):
            errors.append(f"{where}.{name}: must be #RRGGBB or a list of 1 to 4 of them")
        else:
            good[name] = colors
    keys = palette.get("keys", {})
    if not isinstance(keys, dict):
        errors.append(f"{where}.keys: must be an object")
        keys = {}
    known = set((HERE / "theme-keys.txt").read_text(encoding="utf-8").split())
    for name, value in keys.items():
        if name not in known:
            errors.append(f"{where}.keys: unknown color {name}, see theme-keys.txt")
        if not isinstance(value, str) or not HEX_ALPHA.match(value):
            errors.append(f"{where}.keys.{name}: {value!r} is not #RRGGBB or #AARRGGBB")
    pairs = [("text", "card", 4.5), ("text", "background", 4.5), ("secondary", "card", 2.5), ("accent", "card", 2.5),
             ("accent", "background", 2.5), ("onAccent", "accent", 2.5), ("bubbleInText", "bubbleIn", 4)]
    pairs = [(a, good[a], b, good[b], least) for a, b, least in pairs if a in good and b in good]
    if "bubbleOutText" in good:
        pairs += [("bubbleOutText", good["bubbleOutText"], "bubbleOut", color, 3) for color in good.get("bubbleOut", [])]
    for a, first, b, second, least in pairs:
        ratio = contrast(first, second)
        if ratio < least:
            warnings.append(f"{where}: {a} {first} is hard to read on {b} {second} (contrast {ratio:.1f}, want {least})")


def check_style(manifest, files, errors, warnings):
    tabs = [name for name in files if name.startswith("tab-")]
    for name in sorted(tabs):
        size = picture_size(files[name])
        if name not in {f"tab-{tab}.png" for tab in TABS}:
            warnings.append(f"{name}: no such tab; there are {', '.join(TABS)}, all .png")
        elif not size or max(size) > MAX_TAB_SIDE:
            warnings.append(f"{name}: ignored by the app, it must be a PNG up to {MAX_TAB_SIDE}x{MAX_TAB_SIDE}")
    if "style" not in manifest:
        if not manifest["screens"] and not tabs:
            warnings.append("manifest.json: no screens, no style and no tab icons, so the skin changes nothing")
        if tabs and manifest.get("engine") == MIN_ENGINE:
            warnings.append("tab icons need build 70: set engine to 35, or build 69 installs the skin without them")
        return
    style = manifest["style"]
    if not isinstance(style, dict):
        errors.append("manifest.json: style must be an object")
        return
    if manifest.get("engine") == MIN_ENGINE:
        warnings.append("manifest.json: style needs build 70: set engine to 35, or build 69 installs the skin without its style")
    for name in sorted(set(style) - {"light", "dark", "bubbleRadius", "glass", "font", "tintTabs"}):
        warnings.append(f"style.{name} is ignored, the app doesn't read it")
    for theme in ("light", "dark"):
        if theme in style:
            check_palette(theme, style[theme], files, errors, warnings)
        elif "light" in style or "dark" in style:
            warnings.append(f"style: no {theme}, so {theme} themes keep their own colors")
    radius = style.get("bubbleRadius", 0)
    if not is_int(radius) or not 0 <= radius <= 17:
        errors.append("style.bubbleRadius: must be a whole number, 0 to 17")
    glass = style.get("glass", {})
    if not isinstance(glass, dict):
        errors.append("style.glass: must be an object")
        glass = {}
    opacity = glass.get("opacity", 100)
    if not is_int(opacity) or not 20 <= opacity <= 100:
        errors.append("style.glass.opacity: must be a whole number, 20 to 100")
    if not isinstance(glass.get("border", True), bool):
        errors.append("style.glass.border: must be true or false")
    if not isinstance(style.get("tintTabs", True), bool):
        errors.append("style.tintTabs: must be true or false")
    if "font" in style and style["font"] not in FONTS:
        errors.append(f"style.font: {style['font']!r} is not one of {', '.join(FONTS)}")


def check_page(screen, source, errors, warnings):
    page, code = f"{screen}.loom", code_only(source)
    if re.search(r"\bimport\s+[\w{][^\n]*\bfrom\s+\"", code):
        errors.append(f"{page}: a skin can't import other .loom files, put its components in the page")
    for name in sorted(set(re.findall(r"\balku\.(\w+)\s*\(", code)) - FUNCTIONS[screen]):
        errors.append(f"{page}: alku.{name} isn't available on this screen")
    for name in sorted(set(COLOR_CALL.findall(code)) - COLORS):
        warnings.append(f"{page}: the app gives no color .{name}, so it draws nothing")
    if re.search(r"\bemit\s*\(", code):
        warnings.append(f"{page}: emit() reaches nobody, open things with alku.open")
    media = re.findall(r'\bMedia\(\s*"([^"]*)"', code)
    if screen == "settings":
        if "header" not in media:
            warnings.append(f'{page}: no Media("header"), see "The header" in SKIN_FORMAT.md')
        if 'notice"' not in code:
            warnings.append(f'{page}: rows of the kind "notice" need Media("notice")')
        if not re.search(r"\bScrollView\b", code):
            warnings.append(f"{page}: no ScrollView, the list is longer than a screen")
        return
    parts = {}
    for name in media:
        bits = name.split(":")
        try:
            parts[bits[0]] = [float(b) for b in bits[1:3]]
        except ValueError:
            errors.append(f'{page}: a size is not a number in Media("{name}")')
    for name in PARTS:
        if name not in parts:
            errors.append(f'{page}: needs Media("{name}")')
    for name in TEXTS:
        if name in parts and not (parts[name] and 8 <= parts[name][0] <= 32):
            errors.append(f'{page}: Media("{name}") needs a text size of 8 to 32, as in Media("{name}:15")')
    for name in sorted(set(parts) - set(PARTS) - {"author", "tags"}):
        warnings.append(f'{page}: Media("{name}") is not a part of a chat row')
    for name in ("author", "tags"):
        if name not in parts:
            warnings.append(f'{page}: no Media("{name}")')
    drawn = sorted(set(re.findall(r"\b(Text|Image|Rect|Circle|Path|Button|Toggle)\s*\(", code)))
    if drawn:
        warnings.append(f"{page}: {', '.join(drawn)} won't be drawn, only the places of Media are used")


def compile_page(compiler, name, source, errors, warnings):
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / name
        page.write_text(source, encoding="utf-8")
        run = subprocess.run([compiler, "--library", str(HERE / "alku.json"), "-o", str(page) + "p", str(page)],
                             capture_output=True, text=True, encoding="utf-8")
        text = (run.stderr + run.stdout).replace(folder + os.sep, "").strip()
        if run.returncode:
            errors.append(text or f"{name}: loom-compile failed")
        elif text:
            warnings.append(text)


def check(files, compiler):
    """files: name -> bytes. Returns (manifest, errors, warnings)."""
    errors, warnings = [], []
    if "manifest.json" not in files:
        return None, ["manifest.json is missing"], warnings
    for name, data in sorted(files.items()):
        if not FILE.match(name):
            errors.append(f"{name}: not allowed; only .loom, .json, .png and .jpg, named with a-z 0-9 _ -, no folders")
        elif name.endswith(".png") and not data.startswith(PNG):
            errors.append(f"{name}: not a PNG")
        elif name.endswith(".jpg") and not data.startswith(b"\xff\xd8"):
            errors.append(f"{name}: not a JPEG")
        limit = MAX_PHOTO if name.endswith(".jpg") else MAX_FILE
        if len(data) > limit:
            errors.append(f"{name}: {len(data)} bytes, the limit for this file is {limit}")
    if len(files) > MAX_FILES:
        errors.append(f"{len(files)} files, the limit is {MAX_FILES}")
    size = sum(map(len, files.values()))
    if size > MAX_PACKAGE:
        errors.append(f"{size} bytes unpacked, the limit is {MAX_PACKAGE}")
    manifest = check_manifest(files["manifest.json"], errors, warnings)
    screens = manifest["screens"] if manifest else []
    if manifest:
        check_style(manifest, files, errors, warnings)
    for screen in dict.fromkeys(screens):
        name = f"{screen}.loom"
        if name not in files:
            errors.append(f"{name} is missing")
            continue
        try:
            source = files[name].decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"{name}: not UTF-8")
            continue
        check_page(screen, source, errors, warnings)
        if compiler:
            compile_page(compiler, name, source, errors, warnings)
    for name in files:
        if name.endswith(".loom") and name[:-5] not in screens:
            warnings.append(f"{name}: not listed in screens, the app won't use it")
    if screens and not compiler:
        warnings.append(INSTALL)
    return manifest, errors, warnings


def read_folder(folder):
    files = {}
    for path in sorted(folder.rglob("*")):
        relative = path.relative_to(folder)
        if any(part.startswith(".") for part in relative.parts):
            continue
        if path.is_symlink():
            sys.exit(f"{relative}: links are not allowed")
        if path.is_file():
            files[relative.as_posix()] = path.read_bytes()
    return files


def unpack(package, folder):
    if folder.exists() and any(folder.iterdir()):
        sys.exit(f"{folder} is not empty")
    files, total = {}, 0
    with zipfile.ZipFile(package) as archive:
        for entry in archive.infolist():
            parts = entry.filename.split("/")
            name = parts[-1]
            if entry.is_dir() or name.startswith(".") or parts[0] == "__MACOSX":
                continue
            total += entry.file_size
            if len(parts) > 2 or not FILE.match(name) or name in files or total > MAX_PACKAGE or len(files) >= MAX_FILES:
                sys.exit(f"{entry.filename!r}: not a valid skin package")
            files[name] = archive.read(entry)
    folder.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (folder / name).write_bytes(data)
    print(f"{len(files)} files in {folder}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("check", "pack", "unpack"))
    parser.add_argument("path", type=Path)
    parser.add_argument("folder", type=Path, nargs="?", help="for unpack: the new folder")
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("--compiler", default=os.environ.get("LOOM_COMPILE") or shutil.which("loom-compile"))
    args = parser.parse_args()
    if args.command == "unpack":
        if not args.folder:
            parser.error("unpack needs a new folder")
        return unpack(args.path, args.folder)
    if not args.path.is_dir():
        parser.error(f"{args.path} is not a folder")
    files = read_folder(args.path)
    manifest, errors, warnings = check(files, args.compiler)
    for text in warnings:
        print("warning:", text)
    for text in errors:
        print("error:", text)
    if errors:
        return 1
    if args.command == "check":
        print("ok" if args.compiler or not manifest["screens"] else "ok, except that the pages were not compiled")
        return 0
    output = args.output or args.path.resolve().parent / f"{manifest['id']}.alkuskin"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, data)
    print(f"{output} ({output.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
