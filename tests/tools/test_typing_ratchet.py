"""Wave 7, Task 21: the strict typing gate.

The strict profile is ty with every rule at "error" (three rules stay off)
plus ruff's ANN rules. Every file under ``src`` and ``tools`` passes it.
Only per-area tests are exempt from ANN, as a permanent rule.

The legacy list is retired, so:
- pyproject.toml has no ``[[tool.ty.overrides]]``;
- the ruff per-file-ignores hold no file but the permanent exemption.

Any diff that brings an override back is a review-blocking defect.

``test_every_file_is_strict`` runs the profile over every file under
``src`` and ``tools`` (untracked ones too). The ``test_pinned_*`` tests pin
the profile itself in pyproject.toml, so a loosened rule fails here.
"""

from __future__ import annotations

import io
import re
import subprocess
import tokenize
import tomllib

from tools import typing_ratchet
from tools.typing_ratchet import REPO, legacy_files, ruff_exempt_files, strict_dirty_files

_TYPE_IGNORE = re.compile(r"(?:ty|type):\s*ignore\b(?P<rest>.*)")
_NOQA = re.compile(r"(?i:noqa):\s*(?P<codes>[A-Z]+[0-9]+(?:[\s,]+[A-Z]+[0-9]+)*)(?P<rest>.*)")
_HAS_TEXT = re.compile(r"\w")


def _bad_suppressions(source: str) -> list[str]:
    """Every suppression comment in ``source`` that gives no reason.

    Only real comments count (tokenize skips strings and docstrings). A
    comment can hold several pragmas (``# ty: ignore[x] why  # noqa: ANN401
    why``), so each ``#`` segment is checked on its own.
    """
    bad = []
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type != tokenize.COMMENT:
            continue
        for segment in token.string.split("#")[1:]:
            segment = segment.strip()
            ignore = _TYPE_IGNORE.match(segment)
            if ignore is not None:
                rest = ignore.group("rest")
                # A bare ty: ignore or type: ignore is blanket: never allowed.
                if not rest.startswith("[") or "]" not in rest:
                    bad.append(segment)
                elif not _HAS_TEXT.search(rest[rest.index("]") + 1 :]):
                    bad.append(segment)
                continue
            noqa = _NOQA.match(segment)
            if noqa is None:
                continue
            codes = re.split(r"[\s,]+", noqa.group("codes"))
            if any(code.startswith("ANN") for code in codes) and not _HAS_TEXT.search(noqa.group("rest")):
                bad.append(segment)
    return bad


def test_lists_agree():
    assert legacy_files() == ruff_exempt_files()


def test_every_listed_file_exists():
    assert [path for path in legacy_files() if not (REPO / path).is_file()] == []


def test_ceiling():
    with (REPO / "pyproject.toml").open("rb") as fp:
        config = tomllib.load(fp)
    assert "overrides" not in config["tool"]["ty"]
    assert legacy_files() == []


def test_no_clean_file_on_the_legacy_list():
    listed = legacy_files()
    # tools/typing_ratchet.py was strict from its first commit, so it is
    # never on the list. Checking it too shows the check can say "clean".
    assert strict_dirty_files(listed + ["tools/typing_ratchet.py"]) == set(listed)


def test_suppression_scan_flags_bare_and_reasonless():
    source = (
        "a = 1  # ty: ignore\n"
        "b = 1  # type: ignore\n"
        "c = 1  # ty: ignore[invalid-assignment]\n"
        "d = 1  # type: ignore[assignment]  \n"
        "e = 1  # noqa: ANN401\n"
        "f = 1  # noqa: E402, ANN001\n"
        "g = 1  # ty: ignore[invalid-assignment]  # noqa: ANN401 - JSON codec boundary\n"
        "h = 1  # ty: ignore[invalid-assignment] - the JSON codec hands back object\n"
        "i = 1  # noqa: ANN401 - pfile JSON boundary\n"
        "j = 1  # noqa: E402\n"
        "k = 'a # ty: ignore'\n"
    )

    assert len(_bad_suppressions(source)) == 7


def test_every_suppression_has_a_reason():
    bad = []
    for top in ("src", "tools"):
        for path in sorted((REPO / top).rglob("*.py")):
            for segment in _bad_suppressions(path.read_text()):
                bad.append("%s: %s" % (path.relative_to(REPO), segment))
    assert bad == []


def test_the_build_runs_the_checks():
    """`make check` is the one gate: CI, the image, the package and the
    pre-commit hook all run it."""
    makefile = (REPO / "Makefile").read_text()
    gate = makefile.split("\ncheck:\n")[1].split("\n\n")[0]
    # A warning fails the build too, as it fails test_every_file_is_strict here.
    assert gate.split("\n\t") == [
        "\tuv run ruff format --check .",
        "uv run ruff check .",
        "uv run ty check src tools --error-on-warning",
    ]
    assert "\nbuild: check\n" in makefile
    workflows = REPO / ".github" / "workflows"
    assert "run: make check" in (workflows / "check.yml").read_text()
    publish = (workflows / "python-publish.yml").read_text()
    assert 0 < publish.index("make check") < publish.index("uv build")
    assert "entry: make check" in (REPO / ".pre-commit-config.yaml").read_text()


def test_ruff_is_clean():
    """Lint, sorted imports, annotations and docstrings, in every file."""
    ruff = subprocess.run(
        [typing_ratchet._executable("ruff"), "check", "--output-format", "concise", "."],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ruff.returncode == 0, ruff.stdout[-3000:]


def _pyproject() -> dict:
    with (REPO / "pyproject.toml").open("rb") as fp:
        return tomllib.load(fp)


def test_every_file_is_strict():
    # ty (strict rules, no overrides) and ruff ANN over src and tools,
    # tracked and untracked files alike. Empty means every file is clean.
    assert typing_ratchet.check() == []


def test_candidates_include_untracked_files(tmp_path, monkeypatch):
    for path in (
        "src/kept.py",
        "src/new.py",
        "tools/new_tool.py",
        "src/areas/a/tests/test_x.py",
        "src/packs/p/tests/test_x.py",
        "src/ignored.py",
    ):
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text("")
    (tmp_path / ".gitignore").write_text("src/ignored.py\n")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "src/kept.py"], cwd=tmp_path, check=True)
    monkeypatch.setattr(typing_ratchet, "REPO", tmp_path)

    # A git-ignored file and the tests of areas and packs stay out.
    assert typing_ratchet._candidates() == ["src/kept.py", "src/new.py", "tools/new_tool.py"]


def test_pinned_ty_rules():
    # The ruling of 2026-11-24: every rule is an error but these three.
    assert _pyproject()["tool"]["ty"]["rules"] == {
        "all": "error",
        "missing-direct-dependency": "ignore",
        "redundant-condition-strict": "ignore",
        "truthiness-test-of-none-union": "ignore",
    }


def test_pinned_ty_src_exclude():
    assert _pyproject()["tool"]["ty"]["src"]["exclude"] == ["src/areas/*/tests/", "src/packs/*/tests/"]


def test_every_file_is_formatted():
    """`make format` writes a file as the gate wants it."""
    ruff = subprocess.run(
        [typing_ratchet._executable("ruff"), "format", "--check", "."],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ruff.returncode == 0, ruff.stdout[-3000:]


def test_pinned_ruff_rules():
    lint = _pyproject()["tool"]["ruff"]["lint"]
    assert lint["select"] == ["E", "F", "I", "N", "W", "ANN", "D1"]
    assert [code for code in lint["ignore"] if code.startswith(("ANN", "D", "F"))] == ["D105", "D107"]
    # Only tests go without annotations and docstrings. A core command's or
    # spell's file holds one function, whose docstring is enough.
    tests = ["ANN", "D1", "F811"]
    assert lint["per-file-ignores"] == {
        "tests/**": tests,
        "src/areas/*/tests/**": tests,
        "src/packs/*/tests/**": tests,
        "**/conftest.py": ["ANN", "D1"],
        "src/packs/core/commands/*.py": ["D100"],
        "src/packs/core/spells/*.py": ["D100"],
    }
