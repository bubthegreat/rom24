"""Wave 7, Task 21: the strict typing gate.

The strict profile is ty with every rule at "error" (three rules stay off)
plus ruff's ANN rules. Every file under ``src`` and ``tools`` passes it.
Only per-area tests are exempt from ANN, as a permanent rule.

The legacy list is retired, so:
- pyproject.toml has no ``[[tool.ty.overrides]]``;
- the ruff per-file-ignores hold no file but the permanent exemption.

Any diff that brings an override back is a review-blocking defect.
"""

from __future__ import annotations

import io
import re
import tokenize
import tomllib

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


def test_ci_runs_strict_checks():
    workflow = (REPO / ".github" / "workflows" / "mypy.yml").read_text()
    assert "uv run ty check src tools" in workflow
    assert "uv run ruff check src tools --select ANN" in workflow
