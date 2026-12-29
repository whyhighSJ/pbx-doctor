# Release checklist

Use this checklist before and after publishing a release.

- [ ] Confirm the version in `pyproject.toml` matches the intended release tag.
- [ ] Review `CHANGELOG.md` and the release notes.
- [ ] Confirm all automated tests pass.
- [ ] Confirm Ruff lint is clean.
- [ ] Verify package installation on the supported CI platforms.
- [ ] Confirm CI has a successful run for the exact `main` commit being released.
- [ ] Confirm outbound network behavior and privacy statements match the implementation.
- [ ] Confirm limitations are stated, especially that STUN does not prove SIP/RTP forwarding.
- [ ] Open **Actions → Publish Release** and confirm it completed successfully.
- [ ] Confirm the `v0.1.0` tag and GitHub Release page were created.
- [ ] Verify the automatically generated source ZIP/TAR.GZ links on the release page.

## Version 0.1.0 platform note

CI verifies Python 3.10 and 3.14 on Windows and Ubuntu. macOS is a supported project target, but macOS GitHub-hosted CI has not been verified for this release because runner capacity was unavailable.
