# Publishing and maintenance

PBX Doctor is published as a public repository at https://github.com/whyhighSJ/pbx-doctor.

## Clone the repository

```bash
git clone https://github.com/whyhighSJ/pbx-doctor.git
cd pbx-doctor
```

## Install Git

If Git is not installed, get it from https://git-scm.com/downloads.

## Install and test

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

## Verify GitHub Actions

Open the repository's **Actions** tab and confirm the CI workflow completes on the operating-system/Python matrix. Do not claim the matrix is fully verified until its run succeeds.

## Release checklist

1. Review the changelog and update the version in `pyproject.toml`.
2. Run the full test and lint commands.
3. Confirm the README, requirements and limitations match the behavior.
4. Create a version tag and GitHub release with clear notes.
5. Attach platform-specific binaries only after reproducible build and security checks exist.

## Suggested repository topics

`voip` `pbx` `network-diagnostics` `stun` `windows` `python` `telephony`


## Create the first release

The repository includes a manual GitHub Actions workflow named **Publish Release**.

1. Confirm the latest **CI** run on `main` is green.
2. Open the repository's **Actions** tab.
3. Select **Publish Release** in the left sidebar.
4. Click **Run workflow**, keep branch `main`, then click the green **Run workflow** button.
5. The workflow verifies that the exact selected commit has a successful CI run before publishing `v0.1.0`.
6. Open **Releases** and confirm the Alpha release page is present.

The workflow creates the Git tag and GitHub Release using GitHub's built-in workflow token. It does not upload a custom executable; GitHub provides source ZIP and TAR.GZ snapshots for the release tag.
