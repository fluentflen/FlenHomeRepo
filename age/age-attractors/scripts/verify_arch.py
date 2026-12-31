"""Check an explicitly selected architecture skill, or audit a complete release."""

import argparse
import hashlib
import json
from pathlib import Path
import sys


# Locate this package's lock here. Never use the verifier's cache to select a skill.
PACKAGE = Path(__file__).absolute().parents[1]
NAMES = ("age-arch-modeling", "age-arch-evolve")
SHARED = ("references/diagrams.md",)


def read_text(path):
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verify_text(path, expected):
    text = read_text(path)
    if digest(text) != expected:
        raise ValueError(f"{path}: SHA-256 mismatch")
    return text


def verify_skill_lock(text, name, lock, entry):
    skill_lock = json.loads(text)
    if not isinstance(skill_lock, dict):
        raise ValueError("references/skill.lock.json: must be a JSON object")
    expected_meta = {
        "name": name,
        "version": lock["version"],
        "repository": lock["repository"],
        "revision": lock["revision"],
        "upstreamPath": entry["upstreamPath"],
        "upstreamSha256": entry["upstreamSha256"],
        "license": lock["license"],
        "hashMode": lock["hashMode"],
    }
    for key, expected in expected_meta.items():
        if skill_lock.get(key) != expected:
            raise ValueError(f"references/skill.lock.json: unexpected {key}")
    expected_files = {
        "SKILL.md": entry["sha256"],
        "LICENSE": entry["licenseSha256"],
        **{
            rel: sha
            for rel, sha in entry["resources"].items()
            if rel != "references/skill.lock.json"
        },
    }
    if skill_lock.get("files") != expected_files:
        raise ValueError("references/skill.lock.json: files map does not match verified package")


def read_lock(package):
    manifest = package / "references" / "arch-model.lock.json"
    lock = json.loads(read_text(manifest))
    if lock["hashMode"] != "sha256-utf8-lf":
        raise ValueError("Unsupported hash mode")
    return lock


def check_companions(root, name, discovered, lock):
    # A different alias for the same package must not hide the host's root lock.
    roots = [root]
    if discovered is not None and discovered.parent.name == name:
        roots.append(discovered.parent.parent)
    paired = False
    for folder in dict.fromkeys(roots):
        companion = folder / "arch-skills.lock.json"
        try:
            companion.lstat()
        except FileNotFoundError:
            continue
        if json.loads(read_text(companion)) != lock:
            raise ValueError(f"{companion}: does not match the embedded lock")
        paired = True
    return paired


def check(name, root, upstream=False, discovered=None):
    if discovered is not None:
        discovered = discovered.absolute()
        if discovered.name != "SKILL.md":
            raise ValueError("--entry must name the discovered SKILL.md")
        if root is None:
            if discovered.parent.name != name:
                raise ValueError("For a nonstandard entry path, also supply the host --root")
            root = discovered.parent.parent
    if root is None:
        raise ValueError("Supply --entry from host discovery or --root for the selected skills directory. "
                         "The verifier's own directory cannot identify the loaded skill.")
    root = root.absolute()
    lock = read_lock(PACKAGE)
    entry = lock["skills"][name]
    relative = entry["upstreamPath" if upstream else "path"]
    if not upstream and relative != f"{name}/SKILL.md":
        raise ValueError(f"Unexpected locked entry for {name}: {relative}")
    path = root / relative
    if discovered is not None:
        # Resources are addressed relative to the entry. A hard-linked SKILL.md
        # alone does not establish that two package directories are the same.
        if not (path.samefile(discovered) and path.parent.samefile(discovered.parent)):
            raise ValueError(f"{path}: not the discovered package at {discovered}")
    paired = not upstream and check_companions(root, name, discovered, lock)
    resolved = path.resolve(strict=True)
    text = read_text(path)
    actual = digest(text)
    # Source files keep their upstream names. A content-only check can identify
    # a raw copy, but it cannot satisfy discovery of a renamed AGE skill.
    original = upstream or (discovered is None and not paired and actual == entry["upstreamSha256"])
    if actual != entry["upstreamSha256" if original else "sha256"]:
        raise ValueError(f"{path}: SHA-256 mismatch")
    header = text.split("\n---\n", 1)[0].splitlines()
    declared_name = Path(entry["upstreamPath"]).parent.name if original else name
    if not header or header[0] != "---" or f"name: {declared_name}" not in header:
        raise ValueError(f"{path}: unexpected skill name or header")
    checked = 1
    if not original:
        for field, expected in (
            ("version", lock["version"]),
            ("source", f"{lock['repository']}@{lock['revision']}"),
            ("upstream-path", entry["upstreamPath"]),
            ("upstream-sha256", entry["upstreamSha256"]),
        ):
            if f"  {field}: {expected}" not in header:
                raise ValueError(f"{path}: unexpected {field}")
        verify_text(path.parent / "LICENSE", entry["licenseSha256"])
        checked += 1
        for relative, expected in entry["resources"].items():
            resource_text = verify_text(path.parent / relative, expected)
            if relative == "references/skill.lock.json":
                verify_skill_lock(resource_text, name, lock, entry)
            checked += 1
    if path.resolve(strict=True) != resolved or (
        discovered is not None and discovered.resolve(strict=True) != resolved
    ):
        raise ValueError(f"{path}: entry changed during verification")
    return {
        "name": name,
        "declaredName": declared_name,
        "origin": "upstream" if original else "adapted",
        "version": lock["upstreamVersion" if original else "version"],
        "scope": "upstream" if upstream else "entry" if discovered is not None else "root",
        "path": str(path),
        "resolvedPath": str(resolved),
        "entry": str(discovered) if discovered is not None else None,
        "sha256": actual,
        "filesVerified": checked,
        "locks": "embedded+root" if paired else "embedded",
    }


def check_release(root):
    """Release-only checks. A single installed skill need not have its sibling."""
    root = root.absolute()
    lock = read_lock(root / "age-attractors")
    if lock != read_lock(PACKAGE) or not (root / "arch-skills.lock.json").is_file():
        raise ValueError("Release requires matching embedded and root locks")
    results = [check(name, root) for name in NAMES]
    for relative in SHARED:
        if any(relative not in lock["skills"][name]["resources"] for name in NAMES):
            raise ValueError(f"{relative}: missing from release lock")
        if len({(root / name / relative).read_bytes() for name in NAMES}) != 1:
            raise ValueError(f"{relative}: shared copies differ")
    return {"scope": "release", "skills": results, "shared": SHARED}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=NAMES, nargs="?")
    parser.add_argument("--entry", type=Path, help="SKILL.md path reported by the host")
    location = parser.add_mutually_exclusive_group()
    location.add_argument("--root", type=Path, help="Skills root, never inferred from this script")
    location.add_argument("--upstream", type=Path, help="Pinned upstream source root")
    location.add_argument("--release", type=Path, help="Audit both skills, both locks and shared files")
    args = parser.parse_args()
    if args.release and (args.entry or args.name):
        parser.error("use --release ROOT on its own")
    if not args.release and not args.name:
        parser.error("specify a skill name or --release ROOT")
    if args.upstream and args.entry:
        parser.error("--upstream checks source only and cannot be used with --entry")
    try:
        if args.release:
            result = check_release(args.release)
        else:
            result = check(args.name, args.upstream or args.root,
                           upstream=args.upstream is not None, discovered=args.entry)
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, AttributeError) as exc:
        print("NOT VERIFIED: " + json.dumps(str(exc), ensure_ascii=True), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
