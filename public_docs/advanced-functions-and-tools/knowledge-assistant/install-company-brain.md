# Company Brain unter macOS und Windows installieren

[Company Brain](README.md) können Sie in DocBits direkt im Browser nutzen. Wenn Sie die Desktop-App verwenden möchten, folgen Sie der Anleitung für Ihr Betriebssystem.

## macOS · Homebrew

Öffnen Sie auf einem Mac mit Apple-Chip und macOS 13 Ventura oder neuer das Terminal. Sie benötigen Homebrew. Mit diesen Befehlen fügen Sie die Paketquelle von FELLOWPRO hinzu, geben gezielt das Paket für Company Brain frei und installieren die App.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### App öffnen

```sh
open -a "Company Brain (Homebrew)"
```

Sobald das Fenster von Company Brain erscheint, ist die App einsatzbereit. Um sich mit DocBits zu verbinden, wählen Sie die Umgebung Ihres Teams und melden sich im Browser an.

### App aktualisieren

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### App deinstallieren

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew lässt Ihre lokalen Daten auf dem Mac.

## Windows · WinGet

Prüfen Sie in PowerShell, ob eine der auf Ihrem PC eingerichteten WinGet-Quellen das Paket anbietet.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Fahren Sie nur fort, wenn das Ergebnis die ID `FELLOWPRO.CompanyBrain` und FELLOWPRO als Herausgeber nennt. Fehlt WinGet oder ist das Paket nicht verfügbar, fragen Sie Ihre IT nach dem freigegebenen Installationsweg. Führen Sie nur den Befehl für die gewünschte Aktion aus.

### App installieren

```powershell
winget install FELLOWPRO.CompanyBrain
```

Öffnen Sie Company Brain im Startmenü, um die Installation zu prüfen.

### App aktualisieren

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### App deinstallieren

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
