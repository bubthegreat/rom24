"""Wave 7, Task 2: the runtime-change detector."""

from __future__ import annotations

import ast
import subprocess

import pytest

from tools import typing_ast_diff
from tools.typing_ast_diff import runtime_changed, strip

SAME = [
    pytest.param("def f(a):\n    return a\n", "def f(a: int) -> int:\n    return a\n", id="annotations"),
    pytest.param("x = []\n", "x: list[int] = []\n", id="annassign-with-value-at-module"),
    pytest.param("class C:\n    pass\n", "class C:\n    y: int\n", id="bare-class-decl"),
    pytest.param("x = 1\n", "from __future__ import annotations\nx = 1\n", id="future-import"),
    pytest.param(
        "x = 1\n",
        "from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n    from foo import Bar\nx = 1\n",
        id="type-checking-block",
    ),
    pytest.param(
        "class C:\n    def f(self):\n        pass\n",
        "from typing import override\nclass C:\n    @override\n    def f(self):\n        pass\n",
        id="override",
    ),
    pytest.param(
        "def f(v):\n    return v\n",
        "from typing import cast\ndef f(v):\n    return cast(int, v)\n",
        id="cast",
    ),
    pytest.param(
        'def f():\n    """old"""\n    return 1\n', 'def f():\n    """new text"""\n    return 1\n', id="docstring"
    ),
]

DIFFERENT = [
    pytest.param("class C:\n    pass\n", "class C:\n    y: int = 0\n", id="class-level-value"),
    pytest.param(
        "def f(x):\n    return 1\n",
        "def f(x):\n    if x is None:\n        raise ValueError\n    return 1\n",
        id="new-guard",
    ),
    pytest.param("def f(a=1):\n    pass\n", "def f(a=2):\n    pass\n", id="default-changed"),
    pytest.param("a = 1\nb = 2\n", "a = 1\n", id="removed-statement"),
    pytest.param("x = 1\n", "import os\nx = 1\n", id="new-import"),
    pytest.param(
        "x = 1\n",
        "if TYPE_CHECKING:\n    from foo import Bar\nelse:\n    Bar = None\nx = 1\n",
        id="type-checking-with-else",
    ),
]


DIFFERENT += [
    pytest.param(
        "def f(ctx, v):\n    ctx.cast('x', v)\n", "def f(ctx, v):\n    ctx.cast('y', v)\n", id="attr-cast-is-a-call"
    ),
    pytest.param("def f(cast, v):\n    cast(1, v)\n", "def f(cast, v):\n    cast(2, v)\n", id="param-cast-changed"),
    pytest.param("def f(cast, v):\n    cast(1, v)\n", "def f(cast, v):\n    v\n", id="param-cast-removed"),
    pytest.param(
        "from typing import cast\ndef f(cast, v):\n    cast(1, v)\n",
        "from typing import cast\ndef f(cast, v):\n    v\n",
        id="rebound-after-typing-import",
    ),
    pytest.param("def f(v):\n    cast(int, v)\n", "def f(v):\n    v\n", id="cast-without-import"),
    pytest.param("def f(v):\n    typing.cast(int, v)\n", "def f(v):\n    v\n", id="typing-name-not-imported"),
    pytest.param(
        "import a\nclass C:\n    def f(self):\n        pass\n",
        "import a\nclass C:\n    @a.override\n    def f(self):\n        pass\n",
        id="attr-override",
    ),
    pytest.param(
        "class C:\n    def f(self):\n        pass\n",
        "class C:\n    @override\n    def f(self):\n        pass\n",
        id="override-without-import",
    ),
    pytest.param("if TYPE_CHECKING:\n    import a\n", "pass\n", id="type-checking-without-import"),
    pytest.param(
        "from dataclasses import dataclass\n@dataclass\nclass C:\n    a: int\n",
        "from dataclasses import dataclass\n@dataclass\nclass C:\n    a: int\n    b: int\n",
        id="dataclass-bare-field",
    ),
    pytest.param(
        "import dataclasses\n@dataclasses.dataclass(frozen=True)\nclass C:\n    a: int\n",
        "import dataclasses\n@dataclasses.dataclass(frozen=True)\nclass C:\n    a: int\n    b: int\n",
        id="dataclass-frozen-bare-field",
    ),
    pytest.param(
        "from typing import NamedTuple\nclass C(NamedTuple):\n    a: int\n",
        "from typing import NamedTuple\nclass C(NamedTuple):\n    a: int\n    b: int\n",
        id="namedtuple-bare-field",
    ),
    pytest.param(
        "from typing import TypedDict\nclass C(TypedDict):\n    a: int\n",
        "from typing import TypedDict\nclass C(TypedDict):\n    a: int\n    b: int\n",
        id="typeddict-bare-field",
    ),
]
SAME += [
    pytest.param(
        "class B:\n    pass\nclass C(B):\n    pass\n",
        "class B:\n    pass\nclass C(B):\n    b: int\n",
        id="plain-class-with-base-bare-field",
    ),
    pytest.param("import typing as t\nx = 1\n", "import typing as t\nx = t.cast(int, 1)\n", id="module-alias-cast"),
    pytest.param("x = 1\n", "from typing import cast as c\nx = c(int, 1)\n", id="renamed-cast"),
    pytest.param(
        "class C:\n    def f(self):\n        pass\n",
        "import typing\nclass C:\n    @typing.override\n    def f(self):\n        pass\n",
        id="typing-override",
    ),
    pytest.param(
        "from dataclasses import dataclass\n@dataclass\nclass C:\n    a: int\n    def f(self):\n        pass\n",
        "from dataclasses import dataclass\n@dataclass\nclass C:\n    a: str\n    def f(self):\n        y: int\n",
        id="dataclass-method-local-decl-and-retyped-field",
    ),
]


@pytest.mark.parametrize(("old", "new"), SAME)
def test_typing_only_edits_are_not_runtime_changes(old: str, new: str) -> None:
    assert runtime_changed(old, new) is False


@pytest.mark.parametrize(("old", "new"), DIFFERENT)
def test_runtime_edits_are_reported(old: str, new: str) -> None:
    assert runtime_changed(old, new) is True


def test_absent_versus_present_is_a_change() -> None:
    assert runtime_changed(None, "x = 1\n") is True
    assert runtime_changed("x = 1\n", None) is True
    assert runtime_changed(None, None) is False


def test_strip_does_not_mutate_its_input() -> None:
    tree = ast.parse("def f(a: int) -> int:\n    '''doc'''\n    return a\n")
    before = ast.dump(tree)
    strip(tree)
    assert ast.dump(tree) == before


def test_other_typing_constructs_are_dropped() -> None:
    old = "x = 1\n"
    new = (
        "import typing\nfrom collections.abc import Sequence\nfrom typing_extensions import ParamSpec\nfrom typing import NewType\n"
        "T = typing.TypeVar('T')\nP = ParamSpec('P')\nN = NewType('N', int)\n"
        "type Alias = list[int]\n"
        "if typing.TYPE_CHECKING:\n    import foo\n"
        "x = typing.cast(int, 1)\n"
    )
    assert runtime_changed(old, new) is False


def test_working_tree_mode_reports_an_untracked_file(tmp_path, monkeypatch, capsys) -> None:
    def git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "kept.py").write_text("x = 1\n")
    git("init", "-q")
    git("add", "src/kept.py")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
    (tmp_path / "src" / "new.py").write_text("y = 2\n")
    (tmp_path / "src" / "ignored.py").write_text("z = 3\n")
    (tmp_path / ".gitignore").write_text("src/ignored.py\n")
    monkeypatch.setattr(typing_ast_diff, "REPO", tmp_path)

    assert typing_ast_diff.changed_files("HEAD", None) == ["src/new.py"]
    assert typing_ast_diff.changed_files("HEAD", "HEAD") == []
    assert typing_ast_diff.main(["HEAD"]) == 0
    assert capsys.readouterr().out == "src/new.py: added\n"
