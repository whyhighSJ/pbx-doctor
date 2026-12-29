# Release checklist

Use this checklist before tagging a public release.

- [ ] Run `python -m pytest` on Windows, Linux, and macOS.
- [ ] Run `python -m ruff check .`.
- [ ] Verify `python -m pip install .` and `pbx-doctor --help` in a clean virtual environment.
- [ ] Confirm every outbound network request is documented in the README.
- [ ] Review generated reports for accidental disclosure of real hostnames or IP addresses.
- [ ] Update `CHANGELOG.md` and `pyproject.toml` version.
- [ ] Create a signed or annotated Git tag using the same version.
- [ ] Publish release notes with known limitations.
