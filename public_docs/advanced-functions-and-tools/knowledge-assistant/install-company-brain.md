# Company Brain installeren op macOS en Windows

Je kunt [Company Brain](README.md) in de webapp van DocBits gebruiken zonder iets te installeren. Volg voor de desktopapp de instructies voor je besturingssysteem.

## macOS · Homebrew

Open Terminal op een Mac met een Apple chip en macOS 13 Ventura of hoger. Je hebt Homebrew nodig. Met deze opdrachten voeg je de pakketbron van FELLOWPRO toe, markeer je alleen het pakket voor Company Brain als vertrouwd en installeer je de app.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### De app openen

```sh
open -a "Company Brain (Homebrew)"
```

Zodra het venster van Company Brain verschijnt, is de app klaar voor gebruik. Kies de omgeving van je team en meld je aan via de browser om verbinding te maken met DocBits.

### De app bijwerken

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### De app verwijderen

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew laat je lokale gegevens op de Mac staan.

## Windows · WinGet

Controleer in PowerShell of een van de WinGet-bronnen op je pc het pakket aanbiedt.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Ga alleen verder als je de ID `FELLOWPRO.CompanyBrain` ziet en FELLOWPRO als uitgever staat vermeld. Is WinGet of het pakket niet beschikbaar? Vraag je IT-afdeling dan hoe je de app mag installeren. Voer alleen de opdracht uit voor de gewenste actie.

### De app installeren

```powershell
winget install FELLOWPRO.CompanyBrain
```

Open Company Brain vanuit het startmenu om de installatie te controleren.

### De app bijwerken

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### De app verwijderen

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
