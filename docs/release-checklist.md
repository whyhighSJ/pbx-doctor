# Release checklist

Use this checklist before tagging a public release.

- [ ] Confirm the version in `pyproject.toml` matches the intended release tag.
- [ ] Review `CHANGELOG.md` and the release notes.
- [ ] Run `python -m pytest` and verify all tests pass.
- [ ] Run `python -m ruff check .` and verify lint is clean.
- [ ] Verify `python -m pip install -e ".[dev]"` on supported CI platforms.
- [ ] Confirm CI has a successful run for the exact `main` commit being released.
- [ ] Confirm network behavior and report privacy statements match the implementation.
- [ ] Confirm limitations are stated, especially that STUN does not prove SIP/RTP forwarding.
- [ ] Run **Actions → Publish Release → Run workflow** on `main`.
- [ ] Confirm that the `v0.1.0` tag and GitHub Release page were created.
- [ ] Verify the automatically generated source ZIP/TAR.GZ links on the release page.

## Version 0.1.0 platform note

CI verified Python 3.10 and 3.14 on Windows and Ubuntu. macOS is a supported project target, but macOS GitHub-hosted CI has not been verified for this release because runner capacity was unavailable.
