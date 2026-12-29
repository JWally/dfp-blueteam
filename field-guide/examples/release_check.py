"""Check an allowlist against the public part of a local release manifest."""
import json
import sys
from pathlib import Path


def names(items):
    if not isinstance(items, list) or not items or any(
            not isinstance(name, str) or not name.strip() for name in items):
        raise ValueError("Expected a nonempty list of artifact names")
    if len(set(items)) != len(items):
        raise ValueError("Duplicate artifact names")
    return set(items)


def review(approved, public):
    """The build supplies one row per public output, after deployment transforms."""
    expected = names(approved)
    if not isinstance(public, list) or any(not isinstance(row, dict) for row in public):
        raise ValueError("Invalid public manifest")
    actual = names([row.get("path") for row in public])
    issues = [(name, "missing") for name in expected - actual]
    for row in public:
        name = row["path"]
        if name not in expected:
            issues.append((name, "unexpected"))
        if name.lower().endswith((".map", ".map.gz", ".map.br", ".pdb", ".dwarf")):
            issues.append((name, "debug artifact"))
        for flag in ("sourceMapLink", "inlineMap", "debugBuild"):
            value = row.get(flag)
            if not isinstance(value, bool):
                issues.append((name, "unknown " + flag))
            elif value:
                issues.append((name, flag))
    return sorted(issues)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 release_check.py approved.json public.json")
    try:
        files = [json.loads(Path(name).read_text(encoding="utf-8")) for name in sys.argv[1:]]
        findings = review(*files)
    except (ValueError, OSError) as exc:
        raise SystemExit("Cannot validate the release manifest") from exc
    print(json.dumps(findings))
    raise SystemExit(int(bool(findings)))
