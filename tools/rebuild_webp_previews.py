#!/usr/bin/env python3
"""Rebuild selected package previews in scratch space and publish verified WebP.

Run only trusted commands with package-relative script and input paths.
For example, from the repository root:

    python tools/rebuild_webp_previews.py path/to/package \
      --preview previews/front.png --output-dir path/to/new-output \
      -- blender -b -P render_preview.py

The renderer still writes its original PNG intermediates. The new output
directory contains the WebP files with the same relative layout and an audit
record. Requires Pillow with PNG and WebP support.
"""

import argparse
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import struct
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from PIL import Image


PROOF_NAME = "webp-preview-proof.json"
WEBP_METADATA_FIELDS = ("icc_profile", "exif", "xmp")
SRGB_GAMMA = 0.45455
SRGB_CHROMATICITY = (0.3127, 0.329, 0.64, 0.33, 0.3, 0.6, 0.15, 0.06)


def digest(data):
    return sha256(data).hexdigest()


def preview_path(value, extension=".png"):
    if (
        "\\" in value or ":" in value or any(ord(char) < 32 for char in value)
        or any(part in ("", ".", "..") for part in value.split("/"))
    ):
        raise ValueError(f"Expected a package-relative image path: {value}")
    path = PurePosixPath(value)
    if path.suffix.lower() != extension:
        raise ValueError(f"Expected a {extension} preview path: {value}")
    return path


def package_file(root, relative):
    path = root.joinpath(*relative.parts)
    if path.resolve() != path:
        raise ValueError(f"Linked preview paths are unsupported: {relative}")
    return path


def skip_repository_files(directory, names):
    ignored = {name for name in names if name == ".git"}
    for name in names:
        if name in ignored:
            continue
        path = Path(directory) / name
        attributes = path.lstat()
        reparse = getattr(attributes, "st_file_attributes", 0)
        if stat.S_ISLNK(attributes.st_mode) or reparse & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"Cannot isolate linked package path: {path}")
    return ignored


def shared_metadata(info):
    result = {key: info[key] for key in WEBP_METADATA_FIELDS if info.get(key)}
    if "exif" in result:
        # Pillow exposes PNG EXIF with a wrapper that the WebP container omits.
        result["exif"] = result["exif"].removeprefix(b"Exif\0\0")
    xmp = result.get("xmp", info.get("XML:com.adobe.xmp"))
    if xmp:
        result["xmp"] = xmp.encode("utf-8") if isinstance(xmp, str) else xmp
    return result


def metadata_digests(metadata):
    return {
        key: digest(value if isinstance(value, bytes) else repr(value).encode("utf-8"))
        for key, value in sorted(metadata.items())
    }


@dataclass
class ImageData:
    size: tuple
    rgba: bytes
    metadata: dict
    png_only_metadata: dict


def read_png(data):
    with Image.open(BytesIO(data)) as image:
        if image.format != "PNG" or image.n_frames != 1 or data[24] > 8:
            raise ValueError("Expected a static PNG with at most eight bits per channel")
        image.load()
        metadata = shared_metadata(image.info)
        gamma = image.info.get("gamma")
        chromaticity = image.info.get("chromaticity")
        if "icc_profile" not in metadata and (
            gamma not in (None, SRGB_GAMMA)
            or chromaticity not in (None, SRGB_CHROMATICITY)
        ):
            raise ValueError("Cannot preserve the PNG color space without an embedded ICC profile")
        png_only = {
            key: value for key, value in image.info.items()
            if key not in (*WEBP_METADATA_FIELDS, "XML:com.adobe.xmp")
        }
        return ImageData(image.size, image.convert("RGBA").tobytes(), metadata, metadata_digests(png_only))


def lossless_webp(data):
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP" or len(data) < 12:
        return False
    if struct.unpack_from("<I", data, 4)[0] + 8 != len(data):
        return False
    offset = 12
    image_chunks = []
    while offset + 8 <= len(data):
        kind, size = struct.unpack_from("<4sI", data, offset)
        offset += 8 + size + (size % 2)
        if kind in (b"VP8L", b"VP8 ", b"ANMF"):
            image_chunks.append(kind)
    return offset == len(data) and image_chunks == [b"VP8L"]


def encode_webp(source):
    buffer = BytesIO()
    with Image.frombytes("RGBA", source.size, source.rgba) as image:
        image.save(buffer, format="WEBP", lossless=True, exact=True, **source.metadata)
    data = buffer.getvalue()
    result = read_webp(data)
    if result.size != source.size or result.rgba != source.rgba:
        raise ValueError("WebP dimensions or decoded RGBA differ from the PNG")
    if result.metadata != source.metadata:
        raise ValueError("WebP ICC, EXIF or XMP metadata differ from the PNG")
    return data


def read_webp(data):
    if not lossless_webp(data):
        raise ValueError("Expected a static lossless WebP")
    with Image.open(BytesIO(data)) as image:
        if image.format != "WEBP" or image.n_frames != 1:
            raise ValueError("Expected a single WebP image")
        return ImageData(image.size, image.convert("RGBA").tobytes(), shared_metadata(image.info), {})


def historical_records(proof):
    if proof is None:
        return {}
    entries = json.loads(proof.read_text(encoding="utf-8"))["images"]
    result = {}
    for entry in entries:
        path = preview_path(entry["png"])
        if path in result:
            raise ValueError(f"Duplicate historic proof entry: {path}")
        result[path] = entry
    return result


def publication_records(manifest, package, repository):
    entries = json.loads(manifest.read_text(encoding="utf-8"))["images"]
    prefix = PurePosixPath(package.resolve().relative_to(repository.resolve()).as_posix())
    records = {}
    for entry in entries:
        path = preview_path(entry["png"])
        if not path.is_relative_to(prefix):
            continue
        relative = path.relative_to(prefix)
        webp = preview_path(entry["webp"], ".webp")
        if not webp.is_relative_to(prefix):
            raise ValueError(f"Publication WebP path leaves the package: {webp}")
        if relative in records:
            raise ValueError(f"Duplicate publication record: {path}")
        records[relative] = dict(entry, output=webp.relative_to(prefix))
    return records


def preview_record(relative, webp, native, image, webp_bytes, historical_bytes, expected):
    rgba_hash = digest(image.rgba)
    record = {
        "png": relative.as_posix(),
        "png_size": len(native),
        "png_sha256": digest(native),
        "webp": webp.as_posix(),
        "webp_size": len(webp_bytes),
        "webp_sha256": digest(webp_bytes),
        "dimensions": list(image.size),
        "rgba_sha256": rgba_hash,
        "webp_metadata_sha256": metadata_digests(image.metadata),
        "png_only_metadata_sha256": image.png_only_metadata,
    }
    if historical_bytes is not None or expected is not None:
        old = native if historical_bytes is None else historical_bytes
        old_image = image if historical_bytes is None else read_png(old)
        if (old_image.size, old_image.rgba, old_image.metadata) != (image.size, image.rgba, image.metadata):
            raise ValueError("Rebuilt pixels or shared metadata differ from the historical PNG")
        old_digest = digest(old)
        if expected is not None:
            if expected["png_sha256"] != old_digest or expected["png_size"] != len(old):
                raise ValueError("PNG bytes differ from the historical proof")
            if expected["dimensions"] != list(image.size) or expected["rgba_sha256"] != rgba_hash:
                raise ValueError("PNG dimensions or pixels differ from the historical proof")
        record["historical_png_sha256"] = old_digest
        record["historical_png_size"] = len(old)
    return record


def archive_package(repository, package, ref, scratch):
    if not re.fullmatch(r"[0-9a-f]{40}", ref):
        raise ValueError("The rebuild source must be a full Git commit ID")
    relative = package.relative_to(repository)
    if not relative.parts:
        raise ValueError("Select a package inside the repository")
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1")
    with subprocess.Popen(
        ["git", "archive", "--format=tar", ref, "--", relative.as_posix()],
        cwd=repository,
        env=env,
        stdout=subprocess.PIPE,
    ) as git:
        with tarfile.open(fileobj=git.stdout, mode="r|") as archive:
            for member in archive:
                if not (member.isdir() or member.isfile()):
                    raise ValueError(f"Cannot isolate linked package path: {member.name}")
                archive.extract(member, scratch, filter="data")
        if git.wait() != 0:
            raise ValueError(f"Cannot read the pinned package at {ref}")
    staged = scratch.joinpath(*relative.parts)
    if not staged.is_dir():
        raise ValueError(f"Pinned package directory is missing at {ref}")
    return staged


def rebuild(
    package, previews, destination, command, historical_root=None, historical_proof=None,
    publication=None, rebuild_ref=None, repository=None,
):
    package = package.resolve(strict=True)
    destination = destination.parent.resolve(strict=True) / destination.name
    if destination.exists() or destination.is_symlink():
        raise ValueError("Output directory already exists")
    if historical_root is not None:
        historical_root = historical_root.resolve(strict=True)
    proofs = historical_records(historical_proof)
    if historical_proof is not None:
        missing = sorted(p for p in previews if p not in proofs)
        if missing:
            raise ValueError(f"No historical proof entry for {missing[0]}")
    if any(
        str(package).casefold() in argument.casefold().replace("/", os.sep)
        for argument in command
    ):
        raise ValueError("Use package-relative paths in the rebuild command")

    with TemporaryDirectory(prefix="webp-rebuild-") as temporary:
        scratch = Path(temporary).resolve()
        if scratch.is_relative_to(package):
            raise ValueError("Package contains the temporary rebuild directory")
        if rebuild_ref is not None:
            staged_package = archive_package(repository, package, rebuild_ref, scratch)
        else:
            staged_package = scratch / "package"
            shutil.copytree(package, staged_package, ignore=skip_repository_files)
        for relative in previews:
            preview = package_file(staged_package, relative)
            preview.parent.mkdir(parents=True, exist_ok=True)
            preview.unlink(missing_ok=True)
        subprocess.run(command, cwd=staged_package, stdin=subprocess.DEVNULL, check=True)

        records = []
        with TemporaryDirectory(prefix=".webp-output-", dir=destination.parent) as pending:
            prepared = Path(pending) / "publication"
            prepared.mkdir()
            for relative in previews:
                output_path = publication[relative]["output"] if publication else relative.with_suffix(".webp")
                try:
                    source = package_file(staged_package, relative).read_bytes()
                    original = package_file(historical_root, relative).read_bytes() if historical_root else None
                    image = read_png(source)
                    if publication is not None:
                        expected = publication[relative]
                        if image.size != (expected["width"], expected["height"]) or digest(image.rgba) != expected["rgba_sha256"]:
                            raise ValueError("Rebuilt PNG dimensions or pixels differ from the publication manifest")
                        if original is not None and digest(original) != expected["png_sha256"]:
                            raise ValueError("Archived PNG bytes differ from the publication manifest")
                    webp = encode_webp(image)
                    records.append(preview_record(relative, output_path, source, image, webp, original, proofs.get(relative)))
                except (OSError, ValueError, KeyError, TypeError) as error:
                    raise ValueError(f"{relative}: {error}") from error
                output = prepared.joinpath(*output_path.parts)
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(webp)
            (prepared / PROOF_NAME).write_text(
                json.dumps({"schema_version": 1, "images": records}, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            if destination.exists() or destination.is_symlink():
                raise ValueError("Output directory already exists")
            prepared.rename(destination)
    return records


def main(argv=None):
    items = list(sys.argv[1:] if argv is None else argv)
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("package", type=Path, help="Existing package directory to copy into scratch space")
    parser.add_argument("--preview", action="append", help="Generated package-relative PNG path, repeatable")
    parser.add_argument("--output-dir", required=True, type=Path, help="New directory for the verified WebP files and proof")
    parser.add_argument("--historical-root", type=Path, help="Archived package with the original encoded PNGs")
    parser.add_argument("--historical-proof", type=Path, help="Existing JSON proof with an images array and original PNG records")
    parser.add_argument("--publication-manifest", type=Path, help="Repository publication manifest to select and compare preview pixels")
    parser.add_argument("--rebuild-from-ref", help="Build a package extracted from this locally available Git commit")
    split = items.index("--") if "--" in items else len(items)
    args = parser.parse_args(items[:split])
    command = items[split + 1:]
    if not command:
        parser.error("supply the rebuild executable and arguments after --")
    try:
        repository = Path(__file__).resolve().parents[1]
        publication = None
        if args.publication_manifest is not None:
            publication = publication_records(args.publication_manifest, args.package, repository)
        previews = [preview_path(value) for value in args.preview] if args.preview else sorted(publication or {})
        if not previews:
            raise ValueError("No preview selected; supply --preview or a publication manifest with entries for this package")
        if publication is not None and any(path not in publication for path in previews):
            raise ValueError("A selected preview is missing from the publication manifest")
        outputs = [publication[path]["output"] if publication else path.with_suffix(".webp") for path in previews]
        if len({path.as_posix().casefold() for path in outputs}) != len(previews):
            raise ValueError("Preview output paths must be unique")
        records = rebuild(
            args.package, previews, args.output_dir, command,
            historical_root=args.historical_root, historical_proof=args.historical_proof, publication=publication,
            rebuild_ref=args.rebuild_from_ref, repository=repository,
        )
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Rebuild command exited with status {error.returncode}\n")
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError) as error:
        parser.exit(1, f"WebP publication failed: {error}\n")
    print(f"Verified {len(records)} lossless WebP preview(s) in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
