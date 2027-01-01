# Installare Company Brain su macOS e Windows

Puoi utilizzare [Company Brain](README.md) nell’applicazione web di DocBits senza installare nulla. Per installare l’app desktop, segui le istruzioni per il tuo sistema operativo.

## macOS · Homebrew

Su un Mac con chip Apple e macOS 13 Ventura o versioni successive, apri Terminale. È necessario Homebrew. Questi comandi aggiungono il repository di FELLOWPRO, autorizzano solo il pacchetto di Company Brain e installano l’app.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### Aprire l’app

```sh
open -a "Company Brain (Homebrew)"
```

Quando compare la finestra di Company Brain, l’app è pronta. Per connetterti a DocBits, seleziona l’ambiente usato dal tuo team e accedi tramite il browser.

### Aggiornare l’app

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### Disinstallare l’app

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew conserva i dati locali sul Mac.

## Windows · WinGet

In PowerShell, verifica se una delle origini di WinGet configurate sul PC offre il pacchetto.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Continua solo se il risultato indica `FELLOWPRO.CompanyBrain` come ID e FELLOWPRO come autore. Se WinGet o il pacchetto non sono disponibili, chiedi al reparto IT la procedura di installazione approvata. Esegui solo il comando per l’operazione desiderata.

### Installare l’app

```powershell
winget install FELLOWPRO.CompanyBrain
```

Per verificare l’installazione, apri Company Brain dal menu Start.

### Aggiornare l’app

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### Disinstallare l’app

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
