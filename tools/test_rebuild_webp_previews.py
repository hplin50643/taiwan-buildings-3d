import hashlib
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from PIL import Image, ImageCms, PngImagePlugin

import rebuild_webp_previews as migration


VIEW = migration.preview_path("previews/front.png")
ICC_PROFILE = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()


def png_with_metadata(note):
    info = PngImagePlugin.PngInfo()
    info.add_text("Description", note)
    info.add_itxt("XML:com.adobe.xmp", "<test>retained metadata</test>")
    exif = Image.Exif()
    exif[0x0112] = 1
    out = BytesIO()
    with Image.frombytes("RGBA", (2, 1), bytes((230, 19, 87, 0, 8, 29, 46, 255))) as image:
        image.save(out, "PNG", pnginfo=info, exif=exif, icc_profile=ICC_PROFILE)
    return out.getvalue()


class WebPRebuildTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.package = self.root / "package"
        self.views = self.package / "previews"
        self.views.mkdir(parents=True)
        self.output = self.root / "output"
        self.generated = png_with_metadata("fresh encoding")
        self.archived = png_with_metadata("older encoding")
        (self.views / "front.png").write_bytes(b"stale preview")
        (self.package / "renderer-fixture.png").write_bytes(self.generated)
        (self.package / "model.stl").write_bytes(b"canonical model")
        (self.package / "render.py").write_text(
            "from pathlib import Path\n"
            "preview = Path('previews/front.png')\n"
            "assert not preview.exists()\n"
            "preview.write_bytes(Path('renderer-fixture.png').read_bytes())\n"
            "Path('model.stl').write_bytes(b'private rebuild result')\n",
            encoding="utf-8",
        )
        self.command = [sys.executable, "render.py"]

    def test_isolated_rebuild_keeps_pixels_and_historical_digest(self):
        original = self.root / "original"
        (original / "previews").mkdir(parents=True)
        (original / VIEW).write_bytes(self.archived)
        image = migration.read_png(self.archived)
        proof = self.root / "historical.json"
        proof.write_text(
            json.dumps({"images": [{
                "png": VIEW.as_posix(),
                "png_size": len(self.archived),
                "png_sha256": hashlib.sha256(self.archived).hexdigest(),
                "dimensions": list(image.size),
                "rgba_sha256": hashlib.sha256(image.rgba).hexdigest(),
            }]}),
            encoding="utf-8",
        )
        records = migration.rebuild(self.package, [VIEW], self.output, self.command, original, proof)
        webp = (self.output / VIEW.with_suffix(".webp")).read_bytes()
        rebuilt = migration.read_webp(webp)
        self.assertEqual(rebuilt.size, image.size)
        self.assertEqual(rebuilt.rgba, image.rgba)
        self.assertEqual(rebuilt.metadata, image.metadata)
        self.assertIn("Description", records[0]["png_only_metadata_sha256"])
        self.assertEqual(records[0]["historical_png_sha256"], hashlib.sha256(self.archived).hexdigest())
        self.assertNotEqual(records[0]["png_sha256"], records[0]["historical_png_sha256"])
        self.assertEqual((self.views / "front.png").read_bytes(), b"stale preview")
        self.assertEqual((self.package / "model.stl").read_bytes(), b"canonical model")
        self.assertEqual(
            {file.relative_to(self.output).as_posix() for file in self.output.rglob("*") if file.is_file()},
            {"previews/front.webp", migration.PROOF_NAME},
        )

    def test_no_publication_without_fresh_output_or_matching_pixels(self):
        with self.assertRaisesRegex(ValueError, "front.png"):
            migration.rebuild(self.package, [VIEW], self.output, [sys.executable, "-c", "pass"])
        self.assertFalse(self.output.exists())
        manifest = self.root / "publication.json"
        manifest.write_text(
            json.dumps({"images": [{
                "png": "package/previews/front.png",
                "webp": "package/previews/front.webp",
                "width": 2,
                "height": 1,
                "rgba_sha256": "0" * 64,
            }]}),
            encoding="utf-8",
        )
        records = migration.publication_records(manifest, self.package, self.root)
        self.assertEqual(list(records), [VIEW])
        with self.assertRaisesRegex(ValueError, "differ from the publication manifest"):
            migration.rebuild(self.package, [VIEW], self.output, self.command, publication=records)
        self.assertFalse(self.output.exists())

    def test_creates_missing_output_parent_only_in_scratch(self):
        (self.package / VIEW).unlink()
        self.views.rmdir()

        migration.rebuild(self.package, [VIEW], self.output, self.command)

        self.assertTrue((self.output / VIEW.with_suffix(".webp")).is_file())
        self.assertFalse(self.views.exists())

    def test_existing_output_and_failed_command_are_safe(self):
        self.output.mkdir()
        sentinel = self.output / "keep.txt"
        sentinel.write_text("keep", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "already exists"):
            migration.rebuild(self.package, [VIEW], self.output, self.command)
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "keep")
        unused = self.root / "fresh-output"
        with self.assertRaises(subprocess.CalledProcessError):
            migration.rebuild(self.package, [VIEW], unused, [sys.executable, "-c", "raise SystemExit(5)"])
        self.assertFalse(unused.exists())

    def test_pinned_package_rebuild_respects_an_alternate_webp_name(self):
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=self.root)

        git("init", "-q")
        git("add", "package")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "Original package")
        original = git("rev-parse", "HEAD").decode().strip()
        (self.package / "render.py").write_text("raise SystemExit(1)\n", encoding="utf-8")
        manifest = self.root / "publication.json"
        manifest.write_text(
            json.dumps({"images": [{
                "png": "package/previews/front.png",
                "webp": "package/previews/front-full-lossless.webp",
                "width": 2,
                "height": 1,
                "rgba_sha256": hashlib.sha256(migration.read_png(self.generated).rgba).hexdigest(),
            }]}),
            encoding="utf-8",
        )
        records = migration.publication_records(manifest, self.package, self.root)
        result = migration.rebuild(
            self.package, [VIEW], self.output, self.command, publication=records,
            rebuild_ref=original, repository=self.root,
        )
        self.assertEqual(result[0]["webp"], "previews/front-full-lossless.webp")
        self.assertTrue((self.output / result[0]["webp"]).is_file())
        self.assertEqual((self.package / "model.stl").read_bytes(), b"canonical model")


if __name__ == "__main__":
    unittest.main()
