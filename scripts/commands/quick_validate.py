

#!/usr/bin/env python3
"""Quick local validator for a portable court skill directory."""

from __future__ import annotations

# A+B layering: real module lives in scripts/commands/; keep scripts root importable.
import sys
from pathlib import Path
_SCRIPTS_ROOT = str(Path(__file__).resolve().parents[1])
if _SCRIPTS_ROOT not in sys.path:
    sys.path.insert(0, _SCRIPTS_ROOT)


import argparse
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True

try:
    import yaml
except ImportError:  # pragma: no cover - exercised only on minimal hosts.
    yaml = None


if yaml is not None:
    class _DuplicateFrontmatterKeyError(yaml.YAMLError):
        pass

    class _UniqueKeySafeLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            # SafeLoader flattens merges and checks key hashability first.
            mapping = super().construct_mapping(node, deep=deep)
            if len(mapping) != len(node.value):
                seen = set()
                for key_node, _ in node.value:
                    key = self.construct_object(key_node, deep=deep)
                    if key in seen:
                        raise _DuplicateFrontmatterKeyError(key)
                    seen.add(key)
            return mapping


MAX_SKILL_NAME_LENGTH = 64
ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "allowed-tools",
    "metadata",
}


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, str | None]:
    if not text.startswith("---"):
        return None, "No YAML frontmatter found"

    match = re.match(r"^---\r?\n(.*?)^---(?:\r?\n|\Z)", text, re.DOTALL | re.MULTILINE)
    if not match:
        return None, "Invalid frontmatter format"

    frontmatter_text = match.group(1)
    if yaml is not None:
        try:
            frontmatter = yaml.load(frontmatter_text, Loader=_UniqueKeySafeLoader)
        except _DuplicateFrontmatterKeyError as exc:
            return None, f"Duplicate frontmatter key: {exc}"
        except (yaml.YAMLError, ValueError) as exc:
            return None, f"Invalid YAML in frontmatter: {exc}"
        if not isinstance(frontmatter, dict):
            return None, "Frontmatter must be a YAML dictionary"
        return frontmatter, None

    return _parse_simple_frontmatter(frontmatter_text)


# Reject implicit non-string scalars instead of converting them on minimal hosts.
_NON_STRING_SCALAR = re.compile(
    r"null|~|true|false|yes|no|on|off|<<|=|[+-]?\.inf|\.nan"
    r"|[+-]?(?:0x[\da-f_]+|0b[01_]+|[1-9][\d_]*(?::[0-5]?\d)+(?:\.[\d_]*)?)"
    r"|[+-]?(?:\d[\d_]*(?:\.[\d_]*)?|\.\d[\d_]*)(?:e[+-]?\d+)?"
    r"|\d{4}-\d\d-\d\d"
    r"|\d{4}-\d\d?-\d\d?(?:t|[ \t]+)\d\d?:\d\d:\d\d(?:\.\d*)?"
    r"(?:[ \t]*(?:z|[+-]\d\d?(?::\d\d)?))?",
    re.IGNORECASE,
)


def _parse_simple_frontmatter(text: str) -> tuple[dict[str, object] | None, str | None]:
    """Parse the portable scalar/metadata subset, never flatten nested YAML.

    Flow collections, block scalars, anchors, aliases and sequences need PyYAML.
    Quote ambiguous strings such as dates, numbers, booleans and nulls.
    """
    result: dict[str, object] = {}
    metadata: dict[str, object] | None = None
    metadata_indent: int | None = None
    for line in text.splitlines():
        content = line.lstrip(" ")
        if not content or content.startswith("#"):
            continue
        if content.startswith("\t"):
            return None, "Tabs are not valid YAML indentation"
        indent = len(line) - len(content)
        key, separator, raw = content.partition(":")
        if (not separator or (raw and raw[0] not in " \t")
                or not re.fullmatch(r"[A-Za-z0-9_-]+", key) or _NON_STRING_SCALAR.fullmatch(key)):
            return None, "Unsupported YAML frontmatter; install PyYAML for rich YAML"
        value = raw.strip(" ")
        target = result
        if indent:
            if metadata is None or (metadata_indent is not None and indent != metadata_indent):
                return None, "Invalid frontmatter indentation"
            if metadata_indent is None:
                metadata_indent = indent
                result["metadata"] = metadata
            target = metadata
        else:
            metadata = None
            metadata_indent = None
        if key in target:
            return None, f"Duplicate frontmatter key: {key}"
        if not indent and key == "metadata" and (not value or value.startswith("#")):
            metadata = {}
            result[key] = None  # Empty blocks are null until the first child.
            continue
        if value.startswith('"'):
            try:
                scalar, consumed = json.JSONDecoder().raw_decode(value)
            except ValueError:
                return None, "Invalid quoted frontmatter scalar"
            if not isinstance(scalar, str) or not re.fullmatch(r" *(?:#.*)?", value[consumed:]):
                return None, "Invalid quoted frontmatter scalar"
        elif value.startswith("'"):
            match = re.fullmatch(r"'((?:[^']|'')*)' *(?:#.*)?", value)
            if not match:
                return None, "Invalid quoted frontmatter scalar"
            scalar = match.group(1).replace("''", "'")
        else:
            scalar = value.partition(" #")[0].rstrip(" ")
            if (not scalar or "\t" in scalar or scalar[0] in "#[]{},&*!>|@`%"
                    or re.search(r"^[-?](?:\s|$)|:(?:\s|$)", scalar)
                    or _NON_STRING_SCALAR.fullmatch(scalar)):
                return None, "Unsupported YAML scalar; quote strings or install PyYAML"
        target[key] = scalar
    if not result:
        return None, "Frontmatter must be a YAML dictionary"
    return result, None


def validate_skill(skill_path: Path) -> tuple[bool, str]:
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"

    frontmatter, error = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    if error:
        return False, error
    assert frontmatter is not None

    unexpected_keys = set(frontmatter) - ALLOWED_FRONTMATTER_KEYS
    if unexpected_keys:
        allowed = ", ".join(sorted(ALLOWED_FRONTMATTER_KEYS))
        unexpected = ", ".join(sorted(map(str, unexpected_keys)))
        return (
            False,
            f"Unexpected key(s) in SKILL.md frontmatter: {unexpected}. "
            f"Allowed properties are: {allowed}",
        )

    if "name" not in frontmatter:
        return False, "Missing 'name' in frontmatter"
    if "description" not in frontmatter:
        return False, "Missing 'description' in frontmatter"

    name = frontmatter.get("name", "")
    if not isinstance(name, str):
        return False, f"Name must be a string, got {type(name).__name__}"
    name = name.strip()
    if not re.match(r"^[a-z0-9-]+$", name):
        return (
            False,
            f"Name '{name}' should be hyphen-case "
            "(lowercase letters, digits, and hyphens only)",
        )
    if name.startswith("-") or name.endswith("-") or "--" in name:
        return False, f"Name '{name}' cannot start/end with hyphen or contain consecutive hyphens"
    if len(name) > MAX_SKILL_NAME_LENGTH:
        return (
            False,
            f"Name is too long ({len(name)} characters). "
            f"Maximum is {MAX_SKILL_NAME_LENGTH} characters.",
        )

    description = frontmatter.get("description", "")
    if not isinstance(description, str):
        return False, f"Description must be a string, got {type(description).__name__}"
    description = description.strip()
    if not description:
        return False, "Description must not be empty"
    if "<" in description or ">" in description:
        return False, "Description cannot contain angle brackets (< or >)"
    if len(description) > 1024:
        return (
            False,
            f"Description is too long ({len(description)} characters). Maximum is 1024 characters.",
        )

    for field in ("license", "allowed-tools"):
        if field in frontmatter:
            value = frontmatter[field]
            if not isinstance(value, str) or not value.strip():
                return False, f"{field} must be a non-empty string"
    if "metadata" in frontmatter:
        metadata = frontmatter["metadata"]
        if not isinstance(metadata, dict) or any(
            not isinstance(key, str) or not isinstance(value, str)
            for key, value in metadata.items()
        ):
            return False, "Metadata must be a string-to-string mapping"
    if "compatibility" in frontmatter:
        compatibility = frontmatter["compatibility"]
        if not isinstance(compatibility, str) or not 1 <= len(compatibility.strip()) <= 500:
            return False, "Compatibility must be a non-empty string of at most 500 characters"
    return True, "Skill is valid!"


def validate_court_shards(skill_path: Path) -> tuple[bool, str]:
    required = [
        "SKILL.md",
        "references/court-core-contract.md",
        "references/court-startup-authority.md",
        "references/court-offices-dispatch.md",
        "references/court-state-runtime-agents.md",
        "references/benchmarks/cft0808-edict.yaml",
        "references/sections/court-office-name-profile-skill-binding.md",
        "references/manifests/install-projection.v1.json",
        "scripts/sync_active_copies.py",
    ]
    missing = [item for item in required if not (skill_path / item).exists()]
    if missing:
        return False, "Missing required installed file(s): " + ", ".join(missing)

    manifest_path = skill_path / "references/manifests/install-projection.v1.json"
    projected = list(required)
    frozen_references: set[str] = set()
    violations: list[str] = []
    forbidden_legacy_probe = "office_ok" + "_probe"
    try:
        import json

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        projections = manifest.get("projections")
        raw_projected = (
            projections.get("shared_agents")
            if isinstance(projections, dict)
            else None
        )
        if not isinstance(raw_projected, list) or any(
            not isinstance(item, str) for item in raw_projected
        ):
            violations.append("install projection has invalid shared_agents list")
        else:
            projected = list(raw_projected)
        declared_frozen = manifest.get("frozen_install_references", [])
        if not isinstance(declared_frozen, list) or not all(isinstance(item, str) for item in declared_frozen):
            violations.append("install projection has invalid frozen_install_references")
        for item in declared_frozen if isinstance(declared_frozen, list) else []:
            relative = Path(item)
            normalized = relative.as_posix()
            if (
                relative.is_absolute()
                or ".." in relative.parts
                or not normalized.startswith("references/benchmarks/")
                or normalized not in projected
            ):
                violations.append(f"invalid frozen reference: {item}")
                continue
            reference_path = skill_path / relative
            if not reference_path.is_file():
                violations.append(f"missing frozen reference: {normalized}")
                continue
            reference_text = reference_path.read_text(encoding="utf-8", errors="replace")
            for marker in ("state: frozen_reference", "runtime_loading: false"):
                if marker not in reference_text:
                    violations.append(f"frozen reference missing {marker}: {normalized}")
            frozen_references.add(normalized)
    except (OSError, ValueError, TypeError) as exc:
        violations.append(
            f"install projection unavailable:{type(exc).__name__}:{exc}"
        )

    for item in projected:
        relative = Path(str(item))
        normalized = relative.as_posix()
        if relative.is_absolute() or ".." in relative.parts or relative == Path("."):
            violations.append(f"invalid projected path: {item}")
            continue
        path = skill_path / relative
        if not path.exists():
            violations.append(f"missing projected path: {normalized}")
            continue
        files = (
            [child for child in path.rglob("*") if child.is_file()]
            if path.is_dir()
            else [path]
        )
        for file_path in files:
            relative_file = file_path.relative_to(skill_path).as_posix()
            if relative_file in frozen_references:
                continue
            try:
                text = file_path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            except OSError as exc:
                violations.append(f"{relative_file}: unreadable:{exc}")
                continue
            if forbidden_legacy_probe in text:
                violations.append(
                    f"{relative_file}: forbidden legacy office probe marker"
                )
    if violations:
        return False, "Install projection invalid: " + ", ".join(violations[:20])
    return True, "Court installed projection structure and frozen references are valid!"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "skill_directory",
        nargs="?",
        default=Path(__file__).resolve().parents[2],
        type=Path,
        help="Skill directory to validate. Defaults to this script's parent skill.",
    )
    args = parser.parse_args(argv)

    skill_path = args.skill_directory.resolve()
    valid, message = validate_skill(skill_path)
    if valid:
        valid, shard_message = validate_court_shards(skill_path)
        if valid:
            message = f"{message} {shard_message}"
        else:
            message = shard_message
    print(message)
    return 0 if valid else 1


if __name__ == "__main__":
    raise SystemExit(main())

