"""Any engine module may be the first that a program imports."""
import os
import pathlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"


def _import_alone(module):
    done = subprocess.run([sys.executable, "-c", "import " + module], capture_output=True, text=True, timeout=60, check=False,
                          env={**os.environ, "PYTHONPATH": str(SRC)}, stdin=subprocess.DEVNULL)
    return "" if done.returncode == 0 else "%s: %s" % (module, done.stderr.strip().splitlines()[-1])


def test_each_engine_module_can_be_imported_first():
    """The engine's modules import each other in a ring. rom24/__init__.py
    enters it the one way that finds each base class made, so the order of the
    imports in a file (ruff sorts them) never matters."""
    modules = []
    for path in sorted((SRC / "rom24").rglob("*.py")):
        parts = path.relative_to(SRC).with_suffix("").parts
        if path.name not in ("shell.py", "__main__.py"):  # shell.py is a program: a prompt in a booted game
            modules.append(".".join(parts[:-1] if parts[-1] == "__init__" else parts))
    assert len(modules) > 60
    with ThreadPoolExecutor(8) as pool:
        assert [bad for bad in pool.map(_import_alone, modules) if bad] == []
