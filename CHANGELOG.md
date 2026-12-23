# Changelog

All notable changes to Contract Governor will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.3.3] - 2026-12-23

### 🔧 Changed

- **New home**: the project now lives at `github.com/kanjani-ai-research/contract-governor`. The PyPI project links and
  the links in `SECURITY.md`, `CONTRIBUTING.md` and `docs/USAGE.md` point there. No code change.
- **Development extras**: the docs tools (`sphinx-rtd-theme`, `myst-parser`) install only on Python 3.13+, where a
  `docutils` without CVE-2026-144963 and CVE-2026-144966 is available. Runtime dependencies are unchanged.

## [2.3.2] - 2026-12-16

### 🐛 Fixed

- **The real cause of the missing `contract_governor/config` package.** `[tool.hatch.build.targets.sdist] exclude` listed
  `"config/"`, a gitignore-style pattern that matches a `config/` directory at any depth, so the sdist dropped
  `contract_governor/config`. A wheel built straight from the source tree is complete, but `python -m build` (CI) and
  `uv build` build the wheel from the sdist, so 2.3.0 and 2.3.1 both shipped without it. The pattern is now
  `"/config/"` (the repo-root folder only). 2.3.1's description below was wrong about the cause.
- `tests/test_import_smoke.py`: a test that no sdist exclude pattern names a package directory without a leading `/`.

## [2.3.1] - 2026-12-15

### 🐛 Fixed

- **The published 2.3.0 wheel was missing the `contract_governor/config` package** (59 files instead of 68), so
  `from contract_governor import ContractGovernor` failed with `No module named 'contract_governor.config'`. Every
  consumer that imports it treated the governor as absent and rejected all contracts (fail-closed): ai-identity's Merlin
  showed "0 domains validated" on 2026-12-15 although its 8 ingredient files were published. The source at `8b21f11`
  builds a complete wheel; 2.3.1 is that build, republished. No code change.
- `tests/test_import_smoke.py`: the top-level import and `contract_governor.config` must load.

## [2.3.0] - 2026-06-05

### ✨ Added

- **Python 3.13 Support**: Added Python 3.13 to the CI test matrix and declared the `Programming Language :: Python :: 3.13` trove classifier so PyPI advertises 3.13 compatibility. The full test suite passes on 3.11, 3.12, and 3.13.

## [2.2.1] - 2026-06-05

### 📚 Documentation

- **README / PyPI Description**: Removed the hardcoded version from the README title (which displayed a stale `v2.0.1` on the PyPI project page) and added PyPI version, Python versions, and license badges that update automatically. The PyPI description now stays in sync with each release.

## [2.2.0] - 2026-06-05

### 🔧 Changed

- **CI Publishing**: Switched the GitHub Actions publish job from OIDC trusted publishing to token-based authentication (`PYPI_API_TOKEN` secret) with `attestations: false`. Added `skip-existing: true` so re-runs and re-tags don't fail when a version already exists on PyPI.
- **CI Dependencies**: Test job now installs the `[all]` extras so optional integrations (e.g. FastAPI) are importable during test collection.
- **Code Formatting**: Applied `black` formatting across the codebase to satisfy the formatting check.

### 🐛 Bug Fixes

- Resolved `mypy` `no-any-return` errors in `fastapi_error_handlers.py` and `fastapi_extension.py`, and an `arg-type` mismatch in `openapi_validator.py` (Python 3.11 `openapi-core` stubs).
- `pip-audit` now ignores `PYSEC-2022-42969` (a known vulnerability in the transitive dev-only `py` package).

### 📚 Documentation

- **Version Alignment**: The user guide Sphinx config (`docs/sphinx-user/conf.py`) now reads the version dynamically from `contract_governor.__version__` instead of a hardcoded, stale value — keeping both documentation sets in sync with the package version.
- Corrected the `2.0.1` changelog entry date (was a future/out-of-order date) and updated its CI description to reflect token-based publishing.

## [2.1.0] - 2026-05-26

### Added
- `owner` parameter on `ingest_backend_contract()` — optional filter that checks `info.x-owner` in the OpenAPI contract. When provided, contracts whose `x-owner` doesn't match are skipped (returns `None`). Enables multi-app environments where a shared contract store contains contracts for multiple apps.

## [2.0.1] - 2026-05-13

### 🚀 PyPI Readiness

Prepares `contract-governor` for extraction from the `aws-sso-admin` monorepo into a standalone repository (`github.com/evanerwee/contract-governor`) and publication to PyPI.

### ✨ Features

- **CI/CD Automation**: Added GitHub Actions workflow with matrix testing (Python 3.11, 3.12), linting, type checking, security scanning, build verification, and automated PyPI publishing on version tags
- **Security Scanning**: Integrated `pip-audit` for dependency vulnerability scanning on every PR
- **Docstring Coverage**: Integrated `interrogate` with ≥95% threshold enforcement on public APIs

### 🔧 Changed

- **Version Alignment**: Switched to dynamic versioning via `hatch` reading from `contract_governor/__init__.py` — eliminates version drift between `pyproject.toml` and source code
- **Metadata Correction**: Updated all project URLs from `contract-stipulations` to `contract-governor` pointing to `github.com/evanerwee/contract-governor`
- **Build Exclusions**: Configured hatchling to exclude `_archived/`, `Example/`, `scripts/`, `tools/`, `.hypothesis/`, and other non-distribution files from wheel and sdist artifacts

### 🗑️ Removed

- **Dead Code Removal (`_archived/`)**: Removed the `_archived/` directory containing legacy/unused modules. Rationale: these files were not imported by any module in the package, added confusion for contributors, inflated the distribution size, and had no public API surface. Historical context is preserved in git history.

### 📚 Documentation

- Added `CONTRIBUTING.md` with development setup and quality check instructions
- Updated `README.md` with PyPI installation instructions and standalone repo references
- Configured Sphinx to read version dynamically from `contract_governor.__version__`
- Added usage examples for contract validation and contract transformation workflows

---

## [1.3.0] - 2026-02-24

### ✨ Features

- **Deployment Targeting**: Control which contracts mount on which pods using `mount_on` and `exclude_from` fields in stipulation config
  - Set `DEPLOYMENT_ROLE` env var on your pod (e.g., `control-plane-api`, `control-plane-controller`)
  - Add `mount_on: ["control-plane-controller"]` to only mount on specific roles
  - Add `exclude_from: ["control-plane-api"]` to mount everywhere except specific roles
  - Zero runtime cost - filtering happens only at startup
  - Backward compatible - contracts without these fields mount everywhere

### 📚 Documentation

- Added `should_mount_for_role()` method to `StipulationConfig` for deployment role checking

---

## [1.1.0] - 2026-02-22

### 🐛 Bug Fixes

- **Automatic Route Sorting for FastAPI**: Fixed route collision bug where parameterized routes (e.g., `/files/{id}`) could shadow static routes (e.g., `/files/search`) when OpenAPI specs had incorrect path ordering
  - Added `sort_routes_for_fastapi()` function that automatically sorts paths before mounting
  - Static routes now always registered before parameterized routes at each path level
  - Backwards compatible - existing specs with correct order are unaffected
  - Applied to both `_generate_router_via_registry()` and `_generate_router_via_discovery()` methods

### 📚 Documentation

- Added `tests/test_route_sorting.py` with comprehensive test coverage for route sorting

---

## [1.0.2] - Initial Release

### ✨ Features

- **Contract Governance Framework**: Complete OpenAPI contract governance with validation, transformation, and controlled exposure
- **Security Enforcement**: Strip dangerous HTTP methods, enforce authentication requirements
- **URL Rewriting**: Replace internal URLs with safe proxy URLs, environment-specific URL support
- **Multi-Tenant Isolation**: Tenant-scoped URLs with parameter validation
- **Audit Compliance**: Governance metadata injection, stipulation hashes, transformation audit trail
- **API Versioning**: Multiple contract versions, version alignment validation
- **FastAPI Extension**: Generate FastAPI routers from OpenAPI contracts with implementation registry
- **Stipulation System**: YAML/JSON configuration for governance policies
- **Multiple Config Sources**: LocalFile, S3, DynamoDB stipulation storage
- **Scalar Documentation**: Interactive API documentation rendering

### 🏗️ Architecture

- SOLID principles throughout
- Dependency injection support
- Extensible validators, transformers, and renderers
- Clean separation between raw (internal) and exposed (public) contracts

---

## Known Issues

### Route Ordering (Fixed in 1.1.0)

FastAPI matches routes in registration order. If your OpenAPI spec defines `/files/{id}` before `/files/search`, requests to `/files/search` will incorrectly match the parameterized route. 

**Resolution**: Upgrade to 1.1.0+ which automatically sorts routes via `sort_routes_for_fastapi()`. No manual route ordering is required. For specs targeting older versions, ensure static routes (e.g., `/files/search`) are defined before parameterized routes (e.g., `/files/{id}`) in your OpenAPI paths.
