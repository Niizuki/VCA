#!/usr/bin/env python3
"""Documentation hygiene checks for the VCA specification repository.

Standard library only; no installation step. This script maintains *this*
repository's documentation. It is not part of VCA, does not enforce VCA on
agents, and adopters do not need it.

Usage:
    python3 tools/check_docs.py              # check the repository
    python3 tools/check_docs.py --self-test  # prove each check detects a seeded fault
    python3 tools/check_docs.py --root PATH  # check another checkout

Exit codes: 0 clean, 1 findings, 2 self-test failure.

Checks (finding codes):
    LINK          relative Markdown link target does not exist
    ANCHOR        #fragment does not match a heading slug in the target file
    VERSION       a `X.Y.Z-draft` string differs from the README's current version
    CHANGELOG     newest released CHANGELOG heading is not the current version
    ID-DUP        a requirement ID is defined more than once
    ID-UNDEF      a requirement ID is cited but never defined
    ID-UNCOVERED  a requirement ID is defined but never cited under adoption/
    ID-PARITY     an ID cited by a copy-ready template is missing from the
                  structured-adoption example modules
    NEUTRAL       language- or tool-specific term in specification/ (heuristic)
    LICENSE       LICENSE.md names a missing path, lacks the CC0 URL, or still
                  references the superseded CC BY 4.0 license

`git diff --check` is intentionally not duplicated here; run it separately.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

ID = r"(?:P[1-9]|[A-Z]{2,3}-[A-Z]{3}-\d{1,2})"
ID_TOKEN = re.compile(rf"(?<![\w-])({ID})(?![\w-])")
# A definition is a paragraph or list item that opens with **<ID> — <Title>
ID_DEFINITION = re.compile(rf"^\s*(?:[-*]|\d+\.)?\s*\*\*({ID}) — ", re.M)
VERSION_TOKEN = re.compile(r"(?<![\w.])(\d+\.\d+\.\d+-draft)(?![\w.-])")
CURRENT_VERSION = re.compile(r"^\*\*Version (\d+\.\d+\.\d+-draft)\b", re.M)
FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$", re.M)

DEFINING_DIRS = ("specification", "profiles")
TEMPLATES = ("adoption/agent-instructions.md", "adoption/software-engineering-instructions.md")
STRUCTURED_MODULES = "examples/structured-adoption/agent-instructions"
# Heuristic only: catches common slips, cannot prove domain neutrality.
NEUTRAL_TERMS = re.compile(
    r"(?<![\w.])(C#|\.NET|dotnet|Python|Java|JavaScript|TypeScript|Rust|xUnit|NUnit|"
    r"pytest|Jest|NotImplementedException|PowerShell|git)(?![\w#])"
)
CC0_URL = "https://creativecommons.org/publicdomain/zero/1.0/legalcode"
SUPERSEDED_LICENSE = re.compile(r"CC BY|creativecommons\.org/licenses/by/")


@dataclass(frozen=True)
class Finding:
    code: str
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.code:<13} {self.path}: {self.message}"


def markdown_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if ".git" not in p.relative_to(root).parts)


def strip_code(text: str) -> str:
    return INLINE_CODE.sub("", FENCE.sub("", text))


def slugify(heading: str) -> str:
    """Approximate GitHub's heading anchors."""
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # keep link text
    heading = heading.strip().lower()
    heading = re.sub(r"[^\w\- ]", "", heading)
    return heading.replace(" ", "-")


def anchors_of(text: str) -> set[str]:
    seen: dict[str, int] = {}
    result: set[str] = set()
    for match in HEADING.finditer(FENCE.sub("", text)):
        base = slugify(match.group(2))
        count = seen.get(base, 0)
        seen[base] = count + 1
        result.add(base if count == 0 else f"{base}-{count}")
    return result


def rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def check_links(root: Path, files: list[Path], texts: dict[Path, str]) -> list[Finding]:
    findings = []
    anchor_cache: dict[Path, set[str]] = {}
    for path in files:
        for match in LINK.finditer(strip_code(texts[path])):
            target = match.group(1)
            if re.match(r"[a-z][a-z0-9+.-]*:", target):  # http:, https:, mailto: ...
                continue
            file_part, _, fragment = target.partition("#")
            resolved = (path.parent / file_part).resolve() if file_part else path.resolve()
            if not resolved.exists():
                findings.append(Finding("LINK", rel(root, path), f"missing target {target}"))
                continue
            if fragment and resolved.suffix == ".md":
                if resolved not in anchor_cache:
                    anchor_cache[resolved] = anchors_of(resolved.read_text(encoding="utf-8"))
                if fragment not in anchor_cache[resolved]:
                    findings.append(Finding("ANCHOR", rel(root, path), f"no heading for {target}"))
    return findings


def check_versions(root: Path, files: list[Path], texts: dict[Path, str]) -> list[Finding]:
    readme = root / "README.md"
    match = CURRENT_VERSION.search(texts.get(readme, ""))
    if not match:
        return [Finding("VERSION", "README.md", "no '**Version X.Y.Z-draft' line found")]
    current = match.group(1)
    findings = []
    for path in files:
        if path.name == "CHANGELOG.md" and path.parent == root:
            continue  # history legitimately names older versions
        for line_no, line in enumerate(texts[path].splitlines(), 1):
            for token in VERSION_TOKEN.findall(line):
                if token != current:
                    findings.append(Finding("VERSION", f"{rel(root, path)}:{line_no}",
                                            f"{token} != current {current}"))
    changelog = root / "CHANGELOG.md"
    if changelog in texts:
        released = [h for h in re.findall(r"^## (.+)$", texts[changelog], re.M)
                    if not h.strip().lower().startswith("unreleased")]
        if not released or not released[0].startswith(current):
            findings.append(Finding("CHANGELOG", "CHANGELOG.md",
                                    f"newest released heading is not {current}"))
    return findings


def check_ids(root: Path, files: list[Path], texts: dict[Path, str]) -> list[Finding]:
    findings = []
    definitions: dict[str, str] = {}
    for path in files:
        if path.relative_to(root).parts[0] not in DEFINING_DIRS:
            continue
        for match in ID_DEFINITION.finditer(texts[path]):
            rid = match.group(1)
            if rid in definitions:
                findings.append(Finding("ID-DUP", rel(root, path),
                                        f"{rid} already defined in {definitions[rid]}"))
            else:
                definitions[rid] = rel(root, path)

    cited_in: dict[str, set[str]] = {}
    for path in files:
        for rid in ID_TOKEN.findall(strip_code(texts[path])):
            cited_in.setdefault(rid, set()).add(rel(root, path))

    for rid, where in sorted(cited_in.items()):
        if rid not in definitions:
            findings.append(Finding("ID-UNDEF", ", ".join(sorted(where)), f"{rid} is not defined"))

    for rid, where in sorted(definitions.items()):
        if not any(p.startswith("adoption/") for p in cited_in.get(rid, ())):
            findings.append(Finding("ID-UNCOVERED", where, f"{rid} is not cited under adoption/"))

    def cited(paths: list[Path]) -> set[str]:
        return {rid for p in paths if p in texts for rid in ID_TOKEN.findall(strip_code(texts[p]))}

    template_ids = cited([root / t for t in TEMPLATES])
    module_ids = cited([p for p in files if rel(root, p).startswith(STRUCTURED_MODULES + "/")])
    for rid in sorted(template_ids - module_ids):
        findings.append(Finding("ID-PARITY", STRUCTURED_MODULES,
                                f"{rid} is cited by a template but not by the example modules"))
    return findings


def check_neutral(root: Path, files: list[Path], texts: dict[Path, str]) -> list[Finding]:
    findings = []
    for path in files:
        if path.relative_to(root).parts[0] != "specification":
            continue
        for line_no, line in enumerate(texts[path].splitlines(), 1):
            for term in NEUTRAL_TERMS.findall(line):
                findings.append(Finding("NEUTRAL", f"{rel(root, path)}:{line_no}",
                                        f"tool/language-specific term '{term}'"))
    return findings


def check_license(root: Path, texts: dict[Path, str]) -> list[Finding]:
    path = root / "LICENSE.md"
    if path not in texts:
        return [Finding("LICENSE", "LICENSE.md", "file missing")]
    text = texts[path]
    findings = []
    if CC0_URL not in text:
        findings.append(Finding("LICENSE", "LICENSE.md", f"missing license URL {CC0_URL}"))
    if SUPERSEDED_LICENSE.search(text):
        findings.append(Finding("LICENSE", "LICENSE.md", "references superseded CC BY 4.0 terms"))
    for named in re.findall(r"`([^`]+)`", text):
        if not (root / named.rstrip("/")).exists():
            findings.append(Finding("LICENSE", "LICENSE.md", f"names missing path {named}"))
    return findings


def run_checks(root: Path) -> list[Finding]:
    root = root.resolve()
    files = markdown_files(root)
    texts = {p: p.read_text(encoding="utf-8") for p in files}
    return (check_links(root, files, texts) + check_versions(root, files, texts)
            + check_ids(root, files, texts) + check_neutral(root, files, texts)
            + check_license(root, texts))


# --- self-test: negative controls in an isolated temporary copy -------------

def _append(rel_path: str, text: str):
    def mutate(root: Path) -> None:
        target = root / rel_path
        target.write_text(target.read_text(encoding="utf-8") + "\n" + text + "\n", encoding="utf-8")
    return mutate


def _replace_version(root: Path) -> None:
    target = root / "adoption/agent-instructions.md"
    text = target.read_text(encoding="utf-8")
    assert VERSION_TOKEN.search(text), "fixture precondition: template names a version"
    target.write_text(VERSION_TOKEN.sub("9.9.9-draft", text, count=1), encoding="utf-8")


def _bump_changelog(root: Path) -> None:
    target = root / "CHANGELOG.md"
    target.write_text(re.sub(r"^## (\d)", r"## 9.\1", target.read_text(encoding="utf-8"),
                             count=1, flags=re.M), encoding="utf-8")


def _edit_license(old: str, new: str):
    def mutate(root: Path) -> None:
        target = root / "LICENSE.md"
        text = target.read_text(encoding="utf-8")
        assert old in text, f"fixture precondition: LICENSE.md contains {old!r}"
        target.write_text(text.replace(old, new, 1), encoding="utf-8")
    return mutate


def _parity(root: Path) -> None:
    _append("specification/verification.md", "- **VER-ZZZ-2 — Synthetic.** Agents MUST test.")(root)
    _append("adoption/agent-instructions.md", "- Synthetic rule [VER-ZZZ-2].")(root)


NEGATIVE_CONTROLS = [
    ("LINK", _append("README.md", "[broken](no-such-file.md)")),
    ("ANCHOR", _append("README.md", "[broken](specification/principles.md#no-such-heading)")),
    ("VERSION", _replace_version),
    ("CHANGELOG", _bump_changelog),
    ("ID-DUP", _append("specification/exceptions.md", "**P1 — Duplicate.** Agents MUST NOT.")),
    ("ID-UNDEF", _append("adoption/README.md", "See [SE-XYZ-99].")),
    ("ID-UNCOVERED", _append("specification/verification.md", "- **VER-ZZZ-1 — Synthetic.** Agents MUST test.")),
    ("ID-PARITY", _parity),
    ("NEUTRAL", _append("specification/execution.md", "Run dotnet test before completion.")),
    ("LICENSE", _edit_license("`tools/`", "`no-such-tools/`")),
    ("LICENSE", _edit_license(CC0_URL, "https://example.invalid/license")),
    ("LICENSE", _append("LICENSE.md", "Also licensed under CC BY 4.0.")),
]


def _copy_docs(source: Path, dest: Path) -> None:
    """Copy every file except .git, so link targets such as scripts resolve in the copy."""
    shutil.copytree(source, dest, ignore=lambda d, names: [n for n in names if n == ".git"])


def self_test(source: Path) -> int:
    source = source.resolve()
    failures = 0
    # TemporaryDirectory removes the copy on success, failure or interruption;
    # the source checkout is only ever read.
    with tempfile.TemporaryDirectory(prefix="vca-check-docs-") as tmp:
        clean = Path(tmp) / "clean"
        _copy_docs(source, clean)
        baseline = run_checks(clean)
        if baseline:
            print("POSITIVE CONTROL FAILED: unmodified copy has findings:")
            for finding in baseline:
                print("  ", finding)
            return 2
        print("positive control: unmodified copy -> 0 findings")
        for expected, mutate in NEGATIVE_CONTROLS:
            case = Path(tmp) / f"case-{expected.lower()}"
            shutil.copytree(clean, case)
            mutate(case)
            codes = {f.code for f in run_checks(case)}
            detected = expected in codes
            failures += not detected
            print(f"negative control {expected:<13} {'detected' if detected else 'NOT DETECTED'}"
                  f"  (codes: {', '.join(sorted(codes)) or 'none'})")
            shutil.rmtree(case)
    total = len(NEGATIVE_CONTROLS)
    print(f"self-test: {total - failures}/{total} seeded faults detected")
    return 2 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.root)
    findings = run_checks(args.root)
    for finding in findings:
        print(finding)
    files = markdown_files(args.root.resolve())
    print(f"checked {len(files)} Markdown files: {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
