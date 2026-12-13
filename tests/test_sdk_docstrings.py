"""
Every public name the package exports is documented where documentation tools look: a class or
function by its docstring, and a class's own public attributes, methods and properties each by
theirs, an attribute by the string right after it or by its class docstring's Attributes section.
The platform's docs site writes its Python reference from these and refuses a public name without
one, so an undocumented attribute would break its build when the platform moves its pin.
"""

import ast
import inspect

import pytest

import gridoverture

EXPORTED = [getattr(gridoverture, name) for name in gridoverture.__all__]
CLASSES = [obj for obj in EXPORTED if inspect.isclass(obj)]


def described_attributes(docstring: str | None) -> set[str]:
    """The names an `Attributes:` section of a Google-style docstring lists."""
    names, inside = set(), False
    for line in (docstring or "").splitlines():
        stripped = line.strip()
        if stripped == "Attributes:":
            inside = True
        elif inside and stripped and not line.startswith(" " * 8) and ":" in stripped:
            names.add(stripped.split(":", 1)[0].split(" ", 1)[0])
        elif inside and stripped.endswith(":") and not line.startswith(" "):
            inside = False
    return names


def class_node(cls: type) -> ast.ClassDef:
    tree = ast.parse(inspect.getsource(inspect.getmodule(cls)))
    return next(
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.ClassDef) and node.name == cls.__name__
    )


def undocumented(cls: type) -> list[str]:
    node = class_node(cls)
    described = described_attributes(ast.get_docstring(node))
    missing = []
    for index, statement in enumerate(node.body):
        if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not statement.name.startswith("_") and not ast.get_docstring(statement):
                missing.append(statement.name)
            continue
        if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
            names = [statement.target.id]
        elif isinstance(statement, ast.Assign):
            names = [target.id for target in statement.targets if isinstance(target, ast.Name)]
        else:
            continue
        following = node.body[index + 1] if index + 1 < len(node.body) else None
        documented = (
            isinstance(following, ast.Expr)
            and isinstance(following.value, ast.Constant)
            and isinstance(following.value.value, str)
        )
        missing += [
            name
            for name in names
            if not name.startswith("_") and not documented and name not in described
        ]
    return missing


@pytest.mark.parametrize("obj", EXPORTED, ids=lambda obj: getattr(obj, "__name__", repr(obj)))
def test_every_exported_class_and_function_has_a_docstring(obj):
    if inspect.isclass(obj) or inspect.isfunction(obj):
        assert inspect.getdoc(obj), obj


@pytest.mark.parametrize("cls", CLASSES, ids=lambda cls: cls.__name__)
def test_every_public_attribute_and_method_of_an_exported_class_is_documented(cls):
    assert undocumented(cls) == [], cls.__name__


class _Sample:
    """A class this test reads: one attribute documented, one by its Attributes section, one not.

    Attributes:
        listed: Described here.
    """

    documented: int = 0
    """Documented by the string after it."""
    listed: int = 0
    bare: int = 0

    def method(self) -> None:
        pass


def test_an_undocumented_attribute_or_method_is_found():
    assert undocumented(_Sample) == ["bare", "method"]
