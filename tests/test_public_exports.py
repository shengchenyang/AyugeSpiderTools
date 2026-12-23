import ast
from collections import Counter
from importlib import import_module

import pytest

from ayugespidertools.config import NormalConfig

_PIPELINE_BASES = {
    "AyuESPipeline",
    "AyuMysqlPipeline",
    "AyuOraclePipeline",
    "AyuPostgresPipeline",
    "AyuPostgresLegacyPipeline",
}


def _discover_classes(directories, suffix):
    # Discover implementations independently of both the lazy registry and the stub.
    package = NormalConfig.CONFIG_DIR
    for directory in directories:
        for path in (package / "scraper" / directory).rglob("*.py"):
            source = ast.parse(path.read_bytes(), filename=str(path))
            module = path.relative_to(package.parent).with_suffix("")
            if module.name == "__init__":
                module = module.parent
            for node in source.body:
                if (
                    isinstance(node, ast.ClassDef)
                    and node.name.endswith(suffix)
                    and node.name not in _PIPELINE_BASES
                ):
                    yield node.name, ".".join(module.parts)


@pytest.mark.parametrize(
    ("module_name", "directories", "suffix"),
    [
        ("pipelines", ["pipelines"], "Pipeline"),
        ("middlewares", ["downloadermiddlewares", "spidermiddlewares"], "Middleware"),
    ],
    ids=["pipelines", "middlewares"],
)
def test_public_exports_match_implementations(module_name, directories, suffix):
    expected = list(_discover_classes(directories, suffix))
    assert expected, f"No {suffix} implementations found"
    names = Counter(name for name, _ in expected)

    stub = NormalConfig.CONFIG_DIR / f"{module_name}.pyi"
    tree = ast.parse(stub.read_bytes(), filename=str(stub))
    imports = []
    exports = []
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            for alias in node.names:
                assert alias.asname in (None, alias.name)
                imports.append((alias.name, "." * node.level + (node.module or "")))
        elif isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "__all__"
            for target in node.targets
        ):
            exports = ast.literal_eval(node.value)

    assert Counter(imports) == Counter(expected)
    assert Counter(exports) == names

    module = import_module(f"ayugespidertools.{module_name}")
    assert Counter(module.__all__) == names
    for name, source in expected:
        assert getattr(module, name) is getattr(import_module(source), name)
