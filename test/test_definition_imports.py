"""Definition modules are imported on their own.

The index imports every definition module and no definition module imports the index, so importing a
definition only runs the modules of the definitions it references. That works only if those imports form
no cycle, unused imports included: the reference graph does not show an import that a definition no longer
uses.
"""

import ast
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

import definit_db
from definit_db.data.field import FieldName
from definit_db.data.field.index import get_index

_PACKAGE_ROOT = Path(definit_db.__file__).parent
_INDEX_MODULES = ("definit_db.data.field.index", "definit_db.data.group")


def _module_name(path: Path) -> str:
    parts = list(path.relative_to(_PACKAGE_ROOT).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts.pop()
    return ".".join(("definit_db", *parts))


def _imports(path: Path) -> set[str]:
    """Modules a module imports by ``import x.y`` or ``from x.y import z`` (``z`` may be a module)."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module)
            imported.update(f"{node.module}.{alias.name}" for alias in node.names)
    return imported


def _definition_modules() -> dict[str, set[str]]:
    """Definition module -> the definition modules it imports."""
    modules = {type(definition).__module__ for definition in get_index().values()}
    return {module: _imports(Path(importlib.util.find_spec(module).origin)) & modules for module in modules}


def test_no_module_under_field_imports_the_index() -> None:
    importing = {
        _module_name(path): _imports(path) & set(_INDEX_MODULES)
        for path in (_PACKAGE_ROOT / "data" / "field").rglob("*.py")
        if path.name != "index.py" or path.parent != _PACKAGE_ROOT / "data" / "field"
    }

    assert {module for module, hits in importing.items() if hits} == set()


def test_definition_imports_form_no_cycle() -> None:
    imports = _definition_modules()
    remaining = set(imports)

    while loaded := {module for module in remaining if not (imports[module] & remaining)}:
        remaining -= loaded

    assert not remaining, (
        f"Definition modules that cannot be imported, circular imports among them: {sorted(remaining)}"
    )


@pytest.mark.parametrize(
    "source_field, target_field",
    [(FieldName.MATHEMATICS, FieldName.COMPUTER_SCIENCE), (FieldName.COMPUTER_SCIENCE, FieldName.MATHEMATICS)],
)
def test_cross_field_definition_is_imported_on_its_own(source_field: FieldName, target_field: FieldName) -> None:
    """In a fresh interpreter, the first import is a definition that references the other field."""
    imports = _definition_modules()
    source = next(
        (
            module
            for module, imported in sorted(imports.items())
            if f".{source_field}." in module and any(f".{target_field}." in other for other in imported)
        ),
        None,
    )
    if source is None:
        pytest.skip(f"no {source_field} definition references a {target_field} definition")

    environment = {**os.environ, "PYTHONPATH": str(_PACKAGE_ROOT.parent)}
    completed = subprocess.run(
        [sys.executable, "-c", f"import {source}"], env=environment, check=False, capture_output=True, text=True
    )

    assert completed.returncode == 0, completed.stderr
