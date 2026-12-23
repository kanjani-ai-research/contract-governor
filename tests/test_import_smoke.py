"""The package imports with every sub-package it needs (the 2.3.0 wheel shipped without ``config``)."""


def test_top_level_import_and_config_package_load():
    import contract_governor
    from contract_governor import ContractGovernor
    from contract_governor.config import field_validator

    assert ContractGovernor and field_validator and contract_governor.__version__


def test_sdist_excludes_do_not_drop_a_package_directory():
    """An unanchored exclude such as "config/" matches contract_governor/config too (2.3.0 and 2.3.1 lost it)."""
    import tomllib
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    excludes = tomllib.loads((root / "pyproject.toml").read_text())["tool"]["hatch"]["build"]["targets"]["sdist"][
        "exclude"
    ]
    packages = {p.name for p in (root / "contract_governor").iterdir() if p.is_dir() and (p / "__init__.py").exists()}
    for pattern in excludes:
        name = pattern.strip("/")
        assert (
            pattern.startswith("/") or name not in packages
        ), f"sdist exclude {pattern!r} also drops contract_governor/{name}"
