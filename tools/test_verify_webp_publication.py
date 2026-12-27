from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from PIL import Image

import verify_webp_publication as publication


def encoded_view(format, rgba):
    data = BytesIO()
    with Image.new("RGBA", (2, 1), rgba) as image:
        image.save(data, format, lossless=True, exact=True)
    return data.getvalue()


class PublicationTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.blue = (10, 30, 240, 255)
        self.red = (240, 30, 10, 255)

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def image(self, package, png=None, webp=None):
        png = encoded_view("PNG", self.blue) if png is None else png
        webp = encoded_view("WEBP", self.blue) if webp is None else webp
        name = package + "/front.webp"
        self.write(name, webp)
        return {
            "png": package + "/front.png",
            "webp": name,
            "png_sha256": publication.sha256(png),
            "webp_sha256": publication.sha256(webp),
            "rgba_sha256": publication.sha256(bytes(self.blue) * 2),
            "width": 2,
            "height": 1,
        }

    def manifest(self, *images, original="0" * 40):
        self.write(
            publication.MANIFEST_PATH,
            json.dumps({"schema_version": 1, "original_commit": original, "images": images}).encode(),
        )

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-c", "user.name=Publication test", "-c", "user.email=tests@users.noreply.github.com", *args],
            cwd=self.root,
            stderr=subprocess.PIPE,
        ).decode().strip()

    def archive(self, png=None):
        data = encoded_view("PNG", self.blue) if png is None else png
        self.git("init")
        self.write("校園/front.png", data)
        self.git("add", "--", "校園/front.png")
        self.git("commit", "-m", "Test fixture original")
        return self.git("rev-parse", "HEAD")

    def test_gitless_release_guard_is_global_with_package_filter(self):
        first, second = self.image("校園"), self.image("second")
        self.manifest(first, second)
        (self.root / second["webp"]).unlink()
        _, images, _ = publication.verify_publication(self.root, None, package="校園")
        self.assertEqual(images, [first])
        self.write("elsewhere/legacy.PNG", encoded_view("PNG", self.blue))
        with self.assertRaisesRegex(ValueError, "Publication directory contains 1 PNG"):
            publication.verify_publication(self.root, None, package="校園")
        publication.verify_publication(self.root, None, package="校園", allow_legacy_png=True)

    def test_encoded_png_disguised_as_manifest_webp_is_rejected(self):
        self.manifest(self.image("校園", webp=encoded_view("PNG", self.blue)))
        with self.assertRaisesRegex(ValueError, "Expected a static lossless WebP"):
            publication.verify_publication(self.root, None)

    def test_git_snapshot_verifies_selected_tree_and_actual_blobs(self):
        previous = self.archive()
        self.git("rm", "--", "校園/front.png")
        entry = self.image("校園")
        self.manifest(entry, original=previous)
        self.git("add", "--", "tools", "校園")
        self.git("commit", "-m", "Test fixture publication")
        published = self.git("rev-parse", "HEAD")
        self.write(entry["webp"], b"not the staged WebP")

        publication.verify_publication(self.root, None, git_index=True)
        publication.verify_publication(self.root, None, git_ref=published)
        with self.assertRaisesRegex(ValueError, "encoded WebP SHA-256 mismatch"):
            publication.verify_publication(self.root, None)
        with self.assertRaisesRegex(ValueError, "Git commit .+ contains 1 PNG"):
            publication.verify_publication(self.root, None, git_ref=previous)

        self.write("index-only.PnG", b"PNG filename")
        self.git("add", "--", "index-only.PnG")
        (self.root / "index-only.PnG").unlink()
        with self.assertRaisesRegex(ValueError, "Git index contains 1 PNG"):
            publication.verify_publication(self.root, None, git_index=True)
        with self.assertRaisesRegex(ValueError, "Git index contains 1 PNG"):
            publication.verify_publication(self.root, None)

    def test_original_decode_must_match_even_when_both_encoded_hashes_match(self):
        original = encoded_view("PNG", self.red)
        commit = self.archive(original)
        self.git("rm", "--", "校園/front.png")
        entry = self.image("校園", png=original)
        self.manifest(entry, original=commit)
        _, images, documents = publication.verify_publication(self.root, None)
        with self.assertRaisesRegex(ValueError, "pinned PNG decoded RGBA differs"):
            publication.verify_originals(self.root, commit, images, documents)

        correct = self.image("校園", png=original, webp=encoded_view("WEBP", self.red))
        correct["rgba_sha256"] = publication.sha256(bytes(self.red) * 2)
        self.manifest(correct, original=commit)
        _, images, documents = publication.verify_publication(self.root, None)
        publication.verify_originals(self.root, commit, images, documents)


if __name__ == "__main__":
    unittest.main()
