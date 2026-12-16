"""The package imports with every sub-package it needs (the 2.3.0 wheel shipped without ``config``)."""


def test_top_level_import_and_config_package_load():
    import contract_governor
    from contract_governor import ContractGovernor
    from contract_governor.config import field_validator

    assert ContractGovernor and field_validator and contract_governor.__version__
