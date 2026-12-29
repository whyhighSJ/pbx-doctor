# Windows installation

PBX Doctor for Windows is distributed as three files on the GitHub Releases page:

- **PBXDoctor-Setup-0.1.0-Windows-x64.exe** - recommended installer. Installs the command-line app and documentation and adds Start Menu shortcuts.
- **PBXDoctor.exe** - portable executable. Save it anywhere and run it from Command Prompt or PowerShell.
- **PBXDoctor-Windows-x64.zip** - portable bundle with the executable, README, license, changelog, and documentation.

## Install with Setup

1. Download `PBXDoctor-Setup-0.1.0-Windows-x64.exe` from the v0.1.0 release.
2. Double-click the downloaded installer.
3. Approve the Windows administrator prompt. The installer places the application under Program Files.
4. Open Start Menu and select **PBX Doctor Command Prompt** to run commands, or select **PBX Doctor Help** to see the usage instructions.

The installer does not change firewall rules, router settings, SIP configuration, or Windows network settings.

## Run the portable executable

1. Download `PBXDoctor.exe`.
2. Save it to a folder such as `C:\Tools\PBXDoctor`.
3. Open that folder in File Explorer.
4. Click the address bar, type `cmd`, and press Enter.
5. Run:

```powershell
.\PBXDoctor.exe --help
```

Example diagnostic:

```powershell
.\PBXDoctor.exe --host pbx.example.com --tcp-port 5061
```

To save a Markdown report:

```powershell
.\PBXDoctor.exe --host pbx.example.com --tcp-port 5061 --output network-report.md
```

Replace `pbx.example.com` with the PBX hostname you are authorized to test.

## Windows security notice

The first release's Windows binaries are not code-signed. Windows SmartScreen or antivirus software may show a warning for a newly downloaded, unsigned executable. Download only from this project's official GitHub Releases page and verify the file with the published SHA-256 checksums. Do not disable antivirus or Windows security protections to run it.

## Remove PBX Doctor

Open **Settings → Apps → Installed apps**, find **PBX Doctor**, and select **Uninstall**. The installer adds Start Menu shortcuts and does not create a background service.
