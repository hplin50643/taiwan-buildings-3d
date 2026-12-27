from contextlib import redirect_stderr
import hashlib
from io import BytesIO, StringIO
import json
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
import unittest
import zipfile

import run_historical_qa as historical


class HistoricalQATest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.package = "校區/模型"
        self.scratch = self.root / "scratch"
        self.scratch.mkdir()
        probe = self.scratch / "UpperCase"
        probe.touch()
        case_sensitive = not (self.scratch / "uppercase").exists()
        probe.unlink()
        if not case_sensitive:
            self.skipTest("Historical QA extraction requires a case-sensitive scratch directory")

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.repo), *args], check=True, capture_output=True,
        ).stdout.decode("utf-8").strip()

    def write_repo(self, name, payload):
        filename = self.repo / name
        filename.parent.mkdir(parents=True, exist_ok=True)
        filename.write_bytes(payload)
        return filename

    def setup_git(self):
        self.git("init", "-q")
        self.write_repo(f"{self.package}/Proof.json", b"uppercase")
        self.write_repo(f"{self.package}/proof.json", b"lowercase")
        self.png = self.write_repo(f"{self.package}/front.png", b"original PNG bytes")
        self.write_repo("shared/inputs.txt", b"pinned dependency")
        self.write_repo("shared/other.txt", b"exclude me")
        self.write_repo(".gitattributes", b"*.png export-ignore\n")
        self.git("add", ".")
        self.git("-c", "user.name=QA fixture", "-c", "user.email=qa-fixture", "commit", "-qm", "fixture")
        self.ref = self.git("rev-parse", "HEAD")

    def main(self, options, command, *, repository=None):
        errors = StringIO()
        with redirect_stderr(errors):
            status = historical.main(
                [self.package, "--scratch-parent", str(self.scratch), *options, "--", *command],
                repository=repository or self.repo,
            )
        self.assertEqual(list(self.scratch.iterdir()), [])
        return status, errors.getvalue()

    def test_git_exact_blobs_dependencies_and_case_are_isolated(self):
        self.setup_git()
        self.png.write_bytes(b"current PNG differs from the pin")
        command = [sys.executable, "-c", "\n".join([
            "from pathlib import Path",
            "assert Path('front.png').read_bytes() == b'original PNG bytes'",
            "assert Path('Proof.json').read_bytes() == b'uppercase'",
            "assert Path('proof.json').read_bytes() == b'lowercase'",
            "assert Path('../../shared/inputs.txt').read_bytes() == b'pinned dependency'",
            "assert not Path('../../shared/other.txt').exists()",
            "Path('front.png').write_bytes(b'QA can modify its own isolated copy')",
        ])]
        status, errors = self.main(["--source-git", str(self.repo), "--ref", self.ref,
                                    "--dependency", "shared/inputs.txt"], command, repository=self.root)
        self.assertEqual((status, errors), (0, ""))
        self.assertEqual(self.png.read_bytes(), b"current PNG differs from the pin")

    def test_default_pin_validates_manifest_sha_before_command(self):
        self.setup_git()
        manifest = self.write_repo("tools/webp-publication.json", b"")
        manifest.write_text(json.dumps({
            "original_commit": self.ref,
            "images": [{"png": f"{self.package}/front.png", "png_sha256": "0" * 64}],
        }), encoding="utf-8")
        status, errors = self.main([], [sys.executable, "-c", "raise SystemExit(23)"])
        self.assertEqual(status, 1)
        self.assertIn("Publication SHA-256 does not match", errors)
        manifest.write_text(json.dumps({
            "original_commit": self.ref,
            "images": [{"png": f"{self.package}/front.png", "png_sha256": hashlib.sha256(self.png.read_bytes()).hexdigest()}],
        }), encoding="utf-8")
        status, errors = self.main([], [sys.executable, "-c", "raise SystemExit(23)"])
        self.assertEqual((status, errors), (23, ""))

    def test_missing_dependency_is_detected_before_command(self):
        self.setup_git()
        status, errors = self.main(["--ref", self.ref, "--dependency", "shared/missing.txt"],
                                   [sys.executable, "-c", "raise SystemExit(23)"])
        self.assertEqual(status, 1)
        self.assertIn("Historical dependency not found", errors)

    def test_rejects_scratch_inside_a_working_tree(self):
        self.setup_git()
        in_repo = self.repo / "scratch"
        in_repo.mkdir()
        status, errors = self.main(["--ref", self.ref, "--scratch-parent", str(in_repo)],
                                   [sys.executable, "-c", "raise SystemExit(23)"])
        self.assertEqual(status, 1)
        self.assertIn("scratch space must be outside Git working trees", errors)
        self.assertEqual(list(in_repo.iterdir()), [])

    def tar_archive(self, name, entries):
        filename = self.root / name
        with tarfile.open(filename, "w:gz") as archive:
            for member, payload in entries:
                archive.addfile(member, BytesIO(payload) if payload is not None else None)
        return filename

    def file_entry(self, name, data):
        member = tarfile.TarInfo(name)
        member.size = len(data)
        return member, data

    def test_archive_digest_cwd_and_requested_directory(self):
        archive = self.tar_archive("snapshot.tar.gz", [
            self.file_entry(f"{self.package}/front.png", b"archived PNG bytes"),
            self.file_entry("shared/qa.txt", b"dependency"),
            self.file_entry("other/unused.txt", b"not requested"),
        ])
        sha = hashlib.sha256(archive.read_bytes()).hexdigest()
        status, errors = self.main(["--archive", str(archive), "--archive-sha256", sha,
                                    "--dependency", "shared", "--cwd", "."],
                                   [sys.executable, "-c", "\n".join([
            "from pathlib import Path",
            f"assert Path({self.package!r}, 'front.png').read_bytes() == b'archived PNG bytes'",
            "assert Path('shared/qa.txt').read_bytes() == b'dependency'",
            "assert not Path('other').exists()",
        ])])
        self.assertEqual((status, errors), (0, ""))
        status, errors = self.main(["--archive", str(archive), "--archive-sha256", "0" * 64],
                                   [sys.executable, "-c", "raise SystemExit(23)"])
        self.assertEqual(status, 1)
        self.assertIn("Historical archive SHA-256 does not match", errors)

    def test_zip_archive(self):
        archive = self.root / "snapshot.zip"
        with zipfile.ZipFile(archive, "w") as stream:
            stream.writestr(f"{self.package}/front.png", b"archived PNG bytes")
        sha = hashlib.sha256(archive.read_bytes()).hexdigest()
        status, errors = self.main(["--archive", str(archive), "--archive-sha256", sha],
                                   [sys.executable, "-c", "from pathlib import Path; assert Path('front.png').is_file()"])
        self.assertEqual((status, errors), (0, ""))

    def test_unsafe_tar_members_do_not_execute_command(self):
        link = tarfile.TarInfo(f"{self.package}/linked.png")
        link.type = tarfile.SYMTYPE
        link.linkname = "../../outside.png"
        member_sets = [
            [self.file_entry("../../outside.png", b"outside")],
            [(link, None)],
            [self.file_entry(f"{self.package}/front.png", b"duplicate")],
        ]
        for index, entries in enumerate(member_sets):
            with self.subTest(index=index):
                archive = self.tar_archive(f"unsafe-{index}.tar.gz", [
                    self.file_entry(f"{self.package}/front.png", b"original"), *entries,
                ])
                status, errors = self.main(["--archive", str(archive), "--archive-sha256",
                                            hashlib.sha256(archive.read_bytes()).hexdigest()],
                                           [sys.executable, "-c", "raise SystemExit(23)"])
                self.assertEqual(status, 1)
                self.assertTrue(errors)
                self.assertFalse((self.root / "outside.png").exists())


if __name__ == "__main__":
    unittest.main()
