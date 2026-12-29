# Contributing

Thanks for helping improve PBX Doctor.

## Before starting

- Search existing issues to avoid duplicate work.
- For substantial changes, open an issue describing the problem and proposed approach.
- Keep the tool read-only by default. Any new network request or system inspection must be documented clearly.
- Do not include customer data, credentials, real public IP addresses, or private PBX hostnames in issues, tests, fixtures, or screenshots.

## Development setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quality checks

```bash
python -m pytest
python -m ruff check .
```

Add or update tests for bug fixes and new behavior. Tests should not require a live PBX, a public STUN server, or production credentials. Prefer local fixtures and deterministic unit tests.

## Pull requests

Use the pull request template. Explain the problem, implementation, tests run, and any network or privacy implications. Update the README or relevant documentation when command behavior, limitations, or supported platforms change.

## Code style

- Support Python 3.10+.
- Prefer the standard library unless a dependency materially improves correctness or maintainability.
- Use type hints for public functions.
- Keep network timeouts bounded.
- Catch expected network errors and return actionable messages; do not silently discard unexpected programming errors.
