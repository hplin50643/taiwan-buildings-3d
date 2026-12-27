#!/usr/bin/env python3
"""Run a trusted QA command against exact, isolated historical package files."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tarfile
from tempfile import gettempdir, TemporaryDirectory, TemporaryFile
import zipfile


REPOSITORY = Path(__file__).resolve().parents[1]
PUBLICATION = Path("tools/webp-publication.json")
COMMIT_ID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
SHA256 = re.compile(r"[0-9a-f]{64}")
CHUNK_SIZE = 1024 * 1024


def relative_path(value, *, allow_root=False):
    if allow_root and value == ".":
        return PurePosixPath(".")
    if (
        "\\" in value or ":" in value or any(ord(char) < 32 or ord(char) == 127 for char in value)
        or any(not part or part != part.rstrip(" .") or part.casefold() == ".git" for part in value.split("/"))
    ):
        raise ValueError(f"Expected a repository-relative path: {value!r}")
    return PurePosixPath(value)


def git_environment():
    env = os.environ.copy()
    for variable in (
        "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    ):
        env.pop(variable, None)
    env.update(GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    return env


def git_command(repository, *arguments):
    return ["git", "--literal-pathspecs", "-C", str(repository), *arguments]


def git_output(repository, *arguments):
    return subprocess.run(
        git_command(repository, *arguments), env=git_environment(), stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True,
    ).stdout


def selected(path, requests):
    return any(path.is_relative_to(request) for request in requests)


def assert_present(root, package, dependencies):
    if not (root / package).is_dir():
        raise ValueError(f"Historical package directory not found: {package}")
    for dependency in dependencies:
        if not (root / dependency).exists():
            raise ValueError(f"Historical dependency not found: {dependency}")


def write_file(root, path, stream, executable, *, size=None, git_oid=None, manifest_sha=None):
    destination = root / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    if git_oid is not None:
        object_digest = hashlib.new("sha1" if len(git_oid) == 40 else "sha256", usedforsecurity=False)
        object_digest.update(f"blob {size}\0".encode("ascii"))
    if manifest_sha is not None:
        manifest_digest = hashlib.sha256()
    with destination.open("xb") as output:
        while size is None or size > 0:
            block = stream.read(CHUNK_SIZE if size is None else min(CHUNK_SIZE, size))
            if not block:
                if size is not None:
                    raise ValueError(f"Incomplete historical file: {path}")
                break
            output.write(block)
            if git_oid is not None:
                object_digest.update(block)
            if manifest_sha is not None:
                manifest_digest.update(block)
            if size is not None:
                size -= len(block)
    if git_oid is not None and object_digest.hexdigest() != git_oid:
        raise ValueError(f"Pinned Git object does not match the restored file: {path}")
    if manifest_sha is not None and manifest_digest.hexdigest() != manifest_sha:
        raise ValueError(f"Publication SHA-256 does not match the restored file: {path}")
    if executable:
        destination.chmod(0o755)


def git_entries(repository, ref, requests):
    try:
        if git_output(repository, "cat-file", "-t", ref) != b"commit\n":
            raise ValueError(f"Historical Git object is not a commit: {ref}")
        listing = git_output(repository, "ls-tree", "-rz", "--full-tree", ref, "--", *map(str, requests))
    except subprocess.CalledProcessError as error:
        raise ValueError(f"Cannot read the pinned commit {ref} from the local Git repository") from error
    entries = []
    for record in listing.split(b"\0"):
        if not record:
            continue
        descriptor, name = record.split(b"\t", 1)
        mode, kind, oid = descriptor.decode("ascii").split()
        path = relative_path(name.decode("utf-8"))
        if not selected(path, requests) or kind != "blob" or mode not in ("100644", "100755"):
            raise ValueError(f"Unsupported linked or special path in historical Git tree: {path}")
        entries.append((path, oid, mode == "100755"))
    return entries


def restore_git(root, repository, ref, requests, expected_hashes):
    entries = git_entries(repository, ref, requests)
    with subprocess.Popen(
        git_command(repository, "cat-file", "--batch"), env=git_environment(),
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    ) as git:
        try:
            for path, oid, executable in entries:
                git.stdin.write(oid.encode("ascii") + b"\n")
                git.stdin.flush()
                header = git.stdout.readline().split()
                if len(header) != 3 or header[:2] != [oid.encode("ascii"), b"blob"]:
                    raise ValueError(f"Historical Git blob unavailable: {path}")
                write_file(root, path, git.stdout, executable, size=int(header[2]), git_oid=oid,
                           manifest_sha=expected_hashes.get(path))
                if git.stdout.read(1) != b"\n":
                    raise ValueError(f"Incomplete Git blob response: {path}")
            git.stdin.close()
            if git.wait() != 0:
                raise ValueError("Git failed to restore the pinned historical files")
        except BaseException:
            git.kill()
            raise


def archive_path(name, seen, *, is_directory):
    while name.startswith("./"):
        name = name[2:]
    if is_directory and name in ("", "."):
        return None
    path = relative_path(name.removesuffix("/") if is_directory else name)
    if path in seen:
        raise ValueError(f"Duplicate archive member: {path}")
    seen.add(path)
    return path


def restore_tar(root, stream, requests):
    seen = set()
    with tarfile.open(fileobj=stream, mode="r|*") as tar:
        for member in tar:
            if not (member.isdir() or member.isfile()):
                raise ValueError(f"Unsupported linked or special archive member: {member.name!r}")
            path = archive_path(member.name, seen, is_directory=member.isdir())
            if path is None or not selected(path, requests):
                continue
            if member.isdir():
                (root / path).mkdir(parents=True, exist_ok=True)
            else:
                with tar.extractfile(member) as payload:
                    write_file(root, path, payload, bool(member.mode & stat.S_IXUSR), size=member.size)


def restore_zip(root, stream, requests):
    seen = set()
    with zipfile.ZipFile(stream) as archive:
        for member in archive.infolist():
            mode = member.external_attr >> 16
            directory = member.is_dir()
            if stat.S_IFMT(mode) not in (0, stat.S_IFDIR if directory else stat.S_IFREG):
                raise ValueError(f"Unsupported linked or special archive member: {member.filename!r}")
            path = archive_path(member.orig_filename, seen, is_directory=directory)
            if path is None or not selected(path, requests):
                continue
            if directory:
                (root / path).mkdir(parents=True, exist_ok=True)
            else:
                with archive.open(member) as payload:
                    write_file(root, path, payload, bool(mode & stat.S_IXUSR))


def restore_archive(root, source, expected_sha, requests):
    if not source.is_file():
        raise ValueError("The historical archive must be a local file")
    # Verify a private snapshot before parsing it, even if the source file changes.
    with source.open("rb") as original, TemporaryFile(dir=root.parent) as snapshot:
        digest = hashlib.sha256()
        while block := original.read(CHUNK_SIZE):
            digest.update(block)
            snapshot.write(block)
        if digest.hexdigest() != expected_sha:
            raise ValueError("Historical archive SHA-256 does not match")
        snapshot.seek(0)
        is_zip = zipfile.is_zipfile(snapshot)
        snapshot.seek(0)
        restore = restore_zip if is_zip else restore_tar
        restore(root, snapshot, requests)


def publication_pin(repository, explicit_ref):
    source = repository / PUBLICATION
    if explicit_ref is not None and not source.is_file():
        return explicit_ref, {}
    data = json.loads(source.read_text(encoding="utf-8"))
    default_ref = data["original_commit"]
    ref = explicit_ref or default_ref
    hashes = {}
    if ref == default_ref:
        for entries, path_key, sha_key in (
            (data.get("images", []), "png", "png_sha256"),
            (data.get("original_documents", []), "path", "sha256"),
        ):
            for item in entries:
                value = item[sha_key]
                if not SHA256.fullmatch(value):
                    raise ValueError(f"Invalid publication SHA-256 for {item[path_key]}")
                hashes[relative_path(item[path_key])] = value
    return ref, hashes


def run_qa(*, package, dependencies, cwd, command, scratch_parent, source_git, ref, hashes, archive, archive_sha):
    parent = Path(scratch_parent or gettempdir()).resolve(strict=True)
    if any((ancestor / ".git").exists() for ancestor in (parent, *parent.parents)):
        raise ValueError("Historical QA scratch space must be outside Git working trees")
    if archive is None and parent.is_relative_to(source_git.resolve(strict=True)):
        raise ValueError("Historical QA scratch space must be outside the source Git repository")
    with TemporaryDirectory(prefix="historical-qa-", dir=parent) as temporary:
        scratch = Path(temporary).resolve(strict=True)
        probe = scratch / "CaseSensitive"
        probe.mkdir()
        if (scratch / "casesensitive").exists():
            raise ValueError("Historical QA requires a case-sensitive scratch directory. Use WSL /tmp or --scratch-parent.")
        probe.rmdir()
        root = scratch / "snapshot"
        root.mkdir()
        requests = (package, *dependencies)
        if archive is None:
            restore_git(root, source_git, ref, requests, hashes)
        else:
            restore_archive(root, archive, archive_sha, requests)
        assert_present(root, package, dependencies)
        working_directory = root / cwd
        if not working_directory.is_dir():
            raise ValueError(f"Historical working directory not restored: {cwd}")
        return subprocess.run(command, cwd=working_directory, env=git_environment(), stdin=subprocess.DEVNULL).returncode


def main(argv=None, *, repository=REPOSITORY):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Example: %(prog)s <package> --dependency tools/check.py -- python verify.py",
    )
    parser.add_argument("package", help="Repository-relative package directory to restore in full")
    parser.add_argument("--dependency", action="append", default=[], help="Additional repository-relative file or directory")
    parser.add_argument("--cwd", help="Repository-relative command directory (default: the package)")
    parser.add_argument("--ref", help="Full local Git commit ID (default: the WebP publication pin)")
    parser.add_argument("--scratch-parent", type=Path, help="Existing case-sensitive scratch parent directory")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--source-git", type=Path, help="Local Git repository or bare store (default: this repository)")
    source.add_argument("--archive", type=Path, help="Local tar or ZIP with repository-relative paths")
    parser.add_argument("--archive-sha256", help="Required exact SHA-256 for the local archive")
    options = list(sys.argv[1:] if argv is None else argv)
    command = []
    if "--" in options:
        separator = options.index("--")
        options, command = options[:separator], options[separator + 1:]
    args = parser.parse_args(options)
    if not command:
        parser.error("supply the trusted QA command after --")
    if args.archive is not None:
        if args.ref is not None:
            parser.error("--ref applies to Git sources")
        if args.archive_sha256 is None or not SHA256.fullmatch(args.archive_sha256.lower()):
            parser.error("--archive requires a 64-digit --archive-sha256")
    elif args.archive_sha256 is not None:
        parser.error("--archive-sha256 requires --archive")
    try:
        package = relative_path(args.package)
        dependencies = tuple(map(relative_path, args.dependency))
        cwd = relative_path(args.cwd, allow_root=True) if args.cwd is not None else package
        ref, hashes = (None, {}) if args.archive is not None else publication_pin(repository, args.ref)
        if ref is not None and not COMMIT_ID.fullmatch(ref):
            raise ValueError("The historical ref must be a full lowercase Git commit ID")
        exit_code = run_qa(
            package=package, dependencies=dependencies, cwd=cwd, command=command,
            scratch_parent=args.scratch_parent, source_git=args.source_git or repository,
            ref=ref, hashes=hashes, archive=args.archive,
            archive_sha=args.archive_sha256.lower() if args.archive_sha256 is not None else None,
        )
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError, zipfile.BadZipFile) as error:
        print(f"Historical QA: {error}", file=sys.stderr)
        return 1
    return exit_code if exit_code >= 0 else 128 - exit_code


if __name__ == "__main__":
    sys.exit(main())
