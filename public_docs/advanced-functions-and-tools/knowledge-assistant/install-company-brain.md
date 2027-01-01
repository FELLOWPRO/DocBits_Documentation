# Install Company Brain on macOS and Windows

You can use [Company Brain](README.md) in the DocBits web app without installing anything. For the desktop app, follow the instructions for your operating system.

## macOS · Homebrew

On a Mac with Apple silicon and macOS 13 Ventura or later, open Terminal. You need Homebrew. These commands add the FELLOWPRO repository, trust only the Company Brain cask and install the app.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### Open the app

```sh
open -a "Company Brain (Homebrew)"
```

When the Company Brain window appears, the app is ready. To connect to DocBits, select the environment your team uses and sign in through the browser.

### Update the app

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### Uninstall the app

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew leaves your local data on the Mac.

## Windows · WinGet

In PowerShell, check whether a WinGet source configured on your PC provides the package.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Continue only if the result shows the ID `FELLOWPRO.CompanyBrain` and FELLOWPRO as the publisher. If WinGet is missing or the package is unavailable, ask your IT team for the approved installation method. Run only the command for the action you want.

### Install the app

```powershell
winget install FELLOWPRO.CompanyBrain
```

To check the installation, open Company Brain from the Start menu.

### Update the app

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### Uninstall the app

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
