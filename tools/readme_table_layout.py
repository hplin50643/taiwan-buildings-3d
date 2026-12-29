#!/usr/bin/env python3
"""Lay out model previews in equal-width GitHub README table columns."""

import argparse
import hashlib
import html
import io
import json
import os
import posixpath
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
THUMBNAIL_DIR = "docs/display/table-thumbnails"
THUMBNAIL_SIZE = (640, 480)
SOURCE_INDEX = f"{THUMBNAIL_DIR}/sources.json"
RAW_REPOSITORY = "https://raw.githubusercontent.com/hplin50643/taiwan-buildings-3d/"
MODEL_README = re.compile(r"(?:.*/buildings/[^/]+|臺灣地標/[^/]+)/README(?:\.(?:zh-TW|en))?\.md")
OVERVIEW_README = re.compile(
    r"(?:大專校院(?:/[^/]+){0,2}|國家衛生研究院竹南院區(?:/[^/]+)?"
    r"|臺灣地標|全國大專院校(?:/[^/]+){0,2})/README(?:\.(?:zh-TW|en))?\.md"
)
DISPLAY_README = re.compile(r"docs/display/.+/README(?:\.(?:zh-TW|en))?\.md")
TABLE_BLOCK = re.compile(
    r'(?m)^<table width="100%">\n(?s:.*?)^</table>[ \t]*(?:\n|$)|(?:^\|[^\n]*(?:\n|$))+'
)
SEPARATOR = re.compile(r":?-+:?")
HTML_ROW = re.compile(r"(?ms)^<tr>\n(.*?)^</tr>$")
HTML_CELL = re.compile(
    r'(?ms)^<(th|td) width="(?:\d+(?:\.\d+)?)%"(?: align="(left|center|right)")?>'
    r'(?:\n\n(.*?)\n\n)?</\1>$'
)
IMAGE = re.compile(
    r'''(?P<tag><img\b(?:[^"'<>]|"[^"]*"|'[^']*')*>)'''
    r'''|!\[(?P<alt>(?:\\.|[^\]\\\n])*)\]\((?P<destination><[^>\n]+>|(?:[^()\n]|\([^()\n]*\))+?)\)''',
    re.IGNORECASE,
)
IMG_ATTRIBUTE = re.compile(
    r'''\s+(?P<name>[^\s=/>]+)(?:\s*=\s*(?P<value>"[^"]*"|'[^']*'|[^\s>]+))?'''
)


def table_rows(block):
    """Return the header, alignment row and cells of either gallery syntax."""
    if block.startswith("|"):
        rows = [
            [cell.strip().replace(r"\|", "|") for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
            for line in block.splitlines()
        ]
        if (
            len(rows) < 3
            or not rows[0]
            or any(len(row) != len(rows[0]) for row in rows)
            or not all(SEPARATOR.fullmatch(cell) for cell in rows[1])
        ):
            return None
        return rows

    rows = []
    alignment = []
    for row in HTML_ROW.finditer(block):
        cells = list(HTML_CELL.finditer(row[1]))
        if not cells or HTML_CELL.sub("", row[1]).strip():
            return None
        if not rows:
            if any(cell[1] != "th" for cell in cells):
                return None
            alignment = [
                {"left": ":---", "center": ":---:", "right": "---:"}.get(cell[2], "---")
                for cell in cells
            ]
        elif any(cell[1] != "td" for cell in cells):
            return None
        rows.append([cell[3] or "" for cell in cells])
    if len(rows) < 2 or any(len(row) != len(alignment) for row in rows):
        return None
    return [rows[0], alignment, *rows[1:]]


def render_table(rows):
    """Use width attributes retained by GitHub and Markdown inside each cell."""
    width = f"{100 / len(rows[0]):.2f}".rstrip("0").rstrip(".") + "%"
    alignments = []
    for cell in rows[1]:
        if cell.startswith(":") and cell.endswith(":"):
            alignments.append(' align="center"')
        elif cell.endswith(":"):
            alignments.append(' align="right"')
        elif cell.startswith(":"):
            alignments.append(' align="left"')
        else:
            alignments.append("")

    def row_html(tag, row):
        parts = ["<tr>"]
        for cell, align in zip(row, alignments):
            start = f'<{tag} width="{width}"{align}>'
            body = f"\n\n{cell}\n\n" if cell else ""
            parts.append(f"{start}{body}</{tag}>")
        parts.append("</tr>")
        return "\n".join(parts)

    return "\n".join([
        '<table width="100%">', "<thead>", row_html("th", rows[0]), "</thead>",
        "<tbody>", *(row_html("td", row) for row in rows[2:]), "</tbody>", "</table>", "",
    ])


def source_index(root):
    index = root / SOURCE_INDEX
    return json.loads(index.read_text(encoding="utf-8")) if index.is_file() else {}


def thumbnail_sources(root):
    return {target: entry["source"] for target, entry in source_index(root).items()}


def local_target(url, page):
    parts = urlsplit(html.unescape(url))
    if parts.scheme or parts.netloc or not parts.path or parts.path.startswith("/"):
        return None
    path = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(parts.path)))
    if path == ".." or path.startswith("../"):
        return None
    return path


class ThumbnailStore:
    def __init__(self, root, *, fetch_pinned_images=False):
        self.root = root
        self.entries = source_index(root)
        self.checked = {}
        self.unavailable = set()
        self.changed = False
        self.publication = None
        self.fetch_pinned_images = fetch_pinned_images

    def read_source(self, source):
        if not source.startswith(RAW_REPOSITORY):
            path = self.root / source
            return (path.read_bytes(), source) if path.is_file() else (None, source)

        ref, _, encoded_path = source.removeprefix(RAW_REPOSITORY).partition("/")
        path = unquote(encoded_path)
        if not re.fullmatch(r"[a-f0-9]{40}", ref) or not path:
            return None, source
        # Prefer the verified lossless WebP equivalent of a pinned historical PNG.
        if self.publication is None:
            publication = json.loads(
                (self.root / "tools/webp-publication.json").read_text(encoding="utf-8")
            )
            self.publication = (
                publication["original_commit"],
                {image["png"]: image for image in publication["images"]},
            )
        original_commit, equivalents = self.publication
        if ref == original_commit and path in equivalents:
            entry = equivalents[path]
            equivalent = self.root / entry["webp"]
            if equivalent.is_file():
                raw = equivalent.read_bytes()
                if hashlib.sha256(raw).hexdigest() == entry["webp_sha256"]:
                    return raw, entry["webp"]
        result = subprocess.run(
            ["git", "show", f"{ref}:{path}"],
            cwd=self.root,
            capture_output=True,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
            check=False,
        )
        if result.returncode == 0:
            return result.stdout, source
        if self.fetch_pinned_images:
            try:
                with urlopen(source, timeout=30) as response:
                    return response.read(), source
            except URLError:
                pass
        return None, source

    def thumbnail(self, url, page):
        target = local_target(url, page)
        source = self.entries[target]["source"] if target in self.entries else target
        if source is None and url.startswith(RAW_REPOSITORY):
            source = url
        if source is None:
            self.unavailable.add((page, url))
            return url
        if source not in self.checked:
            self.checked[source] = self.prepare(source)
        thumbnail = self.checked[source]
        if thumbnail is None:
            self.unavailable.add((page, url))
            return url
        if thumbnail == source and target == source:
            return url
        return posixpath.relpath(thumbnail, posixpath.dirname(page))

    def prepare(self, source):
        from PIL import Image, ImageOps, UnidentifiedImageError

        filename = hashlib.sha256(source.encode("utf-8")).hexdigest()[:24] + ".webp"
        thumbnail = f"{THUMBNAIL_DIR}/{filename}"
        output = self.root / thumbnail
        existing = self.entries.get(thumbnail, {})
        raw, input_path = self.read_source(source)
        if raw is None:
            if source.startswith(RAW_REPOSITORY) and existing.get("source") == source and output.is_file():
                return thumbnail
            return None
        digest = hashlib.sha256(raw).hexdigest()
        entry = {"source": source, "source_sha256": digest}
        if input_path != source:
            entry["input"] = input_path
        if existing.get("source") == source and existing.get("source_sha256") == digest and output.is_file():
            if existing != entry:
                self.entries[thumbnail] = entry
                self.changed = True
            return thumbnail
        try:
            with Image.open(io.BytesIO(raw)) as opened:
                image = ImageOps.exif_transpose(opened)
                if not source.startswith(RAW_REPOSITORY) and image.size == THUMBNAIL_SIZE:
                    return source
                contained = ImageOps.contain(image.convert("RGBA"), THUMBNAIL_SIZE)
                frame = Image.new("RGBA", THUMBNAIL_SIZE)
                frame.paste(
                    contained,
                    ((frame.width - contained.width) // 2, (frame.height - contained.height) // 2),
                )
                output.parent.mkdir(parents=True, exist_ok=True)
                encoded = io.BytesIO()
                frame.save(encoded, format="WEBP", quality=88)
                replace_file(output, encoded.getvalue())
        except UnidentifiedImageError:
            return None
        self.entries[thumbnail] = entry
        self.changed = True
        return thumbnail

    def save(self):
        if not self.changed:
            return
        index = self.root / SOURCE_INDEX
        replace_file(
            index,
            (json.dumps(self.entries, sort_keys=True, indent=2, ensure_ascii=False) + "\n").encode("utf-8"),
        )
        self.changed = False


def replace_file(destination, data):
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as temporary:
        path = Path(temporary.name)
        try:
            temporary.write(data)
            temporary.close()
            path.replace(destination)
        finally:
            temporary.close()
            path.unlink(missing_ok=True)


def image_cell(cell, page, store, display_width):
    def replace(match):
        tag = match["tag"]
        if tag:
            attributes = list(IMG_ATTRIBUTE.finditer(tag[4:-1]))
            source = next((attr for attr in attributes if attr["name"].lower() == "src"), None)
            if source is None or source["value"] is None:
                return tag
            url = html.unescape(source["value"].strip("\"'"))
        else:
            destination = match["destination"]
            parsed = re.fullmatch(r'(?:<([^>]+)>|(\S+?))(?:\s+"([^"]+)")?', destination)
            if not parsed:
                return match[0]
            url = parsed[1] or parsed[2]

        thumb = store.thumbnail(url, page)
        if tag:
            kept = (
                f' src="{html.escape(thumb, quote=True)}"' if attr is source and thumb != url else attr[0]
                for attr in attributes if attr["name"].lower() not in {"width", "height"}
            )
            image_tag = "<img" + "".join(kept) + f' width="{display_width}">'
        else:
            alt = html.escape(html.unescape(match["alt"]), quote=True)
            title = f' title="{html.escape(parsed[3], quote=True)}"' if parsed[3] else ""
            image_tag = (
                f'<img src="{html.escape(thumb, quote=True)}" alt="{alt}"{title} width="{display_width}">'
            )

        prefix = cell[:match.start()]
        suffix = cell[match.end():]
        is_linked = (prefix.endswith("[") and suffix.startswith("]")) or (
            prefix.lower().rfind("<a ") > prefix.lower().rfind("</a>")
        )
        if thumb != url and not is_linked:
            return f"[{image_tag}](<{url}>)"
        return image_tag

    return IMAGE.sub(replace, cell)


def fenced_regions(text):
    start = None
    fence = ""
    for line in re.finditer(r"(?m)^ {0,3}([\x60~])\1{2,}[^\n]*", text):
        marker = re.match(r" {0,3}([\x60~]+)", line[0])[1]
        if start is None:
            start, fence = line.start(), marker
        elif marker.startswith(fence) and not line[0].lstrip()[len(marker):].strip():
            yield start, line.end()
            start = None
    if start is not None:
        yield start, len(text)


def normalize_readme(text, page, store, display_width=220):
    fences = tuple(fenced_regions(text))
    homepage_catalog = text.find("\n## 新增大專校院圖鑑\n") if page == "README.md" else -1

    def replace(match):
        block = match[0]
        if any(start <= match.start() < end for start, end in fences) or not IMAGE.search(block):
            return block
        rows = table_rows(block)
        if rows is None:
            return block
        if homepage_catalog >= 0 and match.start() > homepage_catalog and len(rows[0]) == 3:
            cards = [cell for row in rows[2:] for cell in row if cell]
            cards.extend([""] * (-len(cards) % 3))
            rows = [*rows[:2], *(cards[offset:offset + 3] for offset in range(0, len(cards), 3))]
        rows = [
            [image_cell(cell, page, store, display_width) for cell in row] if index != 1 else row
            for index, row in enumerate(rows)
        ]
        return render_table(rows)

    return TABLE_BLOCK.sub(replace, text)


def readme_width(path):
    if path == "README.md":
        return 260
    if OVERVIEW_README.fullmatch(path):
        return 220
    if MODEL_README.fullmatch(path) or DISPLAY_README.fullmatch(path):
        return 240
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readmes", nargs="*", help="Repository-relative paths. Defaults to active galleries.")
    parser.add_argument("--report", type=Path, help="Write a report on updated pages and unavailable images.")
    parser.add_argument("--fetch-pinned-images", action="store_true", help="Read missing historical previews from their pinned GitHub URLs.")
    args = parser.parse_args()
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    active = {path for path in tracked if readme_width(path) is not None}
    if set(args.readmes) - active:
        parser.error("Supply a tracked active README path relative to the repository root")
    pages = args.readmes or sorted(active)
    store = ThumbnailStore(ROOT, fetch_pinned_images=args.fetch_pinned_images)
    changed = {}
    for page in pages:
        path = ROOT / page
        if not path.is_file():
            continue
        with path.open(encoding="utf-8", newline="") as file:
            original = file.read()
        text = original.replace("\r\n", "\n")
        updated = normalize_readme(text, page, store, readme_width(page) or 220)
        if updated != text:
            if "\r\n" in original:
                updated = updated.replace("\n", "\r\n")
            changed[page] = updated
    store.save()
    for page, updated in changed.items():
        (ROOT / page).write_text(updated, encoding="utf-8", newline="")
    report = {"readmes_updated": list(changed), "thumbnails": len(store.entries), "unavailable": sorted(store.unavailable)}
    if args.report:
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(changed)} READMEs updated, {len(store.entries)} thumbnails, {len(store.unavailable)} unavailable images")


if __name__ == "__main__":
    main()
