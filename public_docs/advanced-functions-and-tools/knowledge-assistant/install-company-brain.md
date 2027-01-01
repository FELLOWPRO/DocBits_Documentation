# Installer Company Brain sur macOS et Windows

Vous pouvez utiliser [Company Brain](README.md) dans votre navigateur avec DocBits, sans rien installer. Pour installer l’application de bureau, suivez les instructions correspondant à votre système.

## macOS · Homebrew

Sur un Mac doté d’une puce Apple et équipé de macOS 13 Ventura ou d’une version ultérieure, ouvrez Terminal. Homebrew doit être installé. Ces commandes ajoutent le dépôt FELLOWPRO, accordent votre confiance au seul paquet Company Brain et installent l’application.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### Ouvrir l’application

```sh
open -a "Company Brain (Homebrew)"
```

Lorsque la fenêtre de Company Brain s’affiche, l’application est prête. Pour accéder à DocBits, sélectionnez l’environnement de votre équipe et connectez-vous dans le navigateur.

### Mettre à jour l’application

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### Désinstaller l’application

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew conserve vos données locales sur le Mac.

## Windows · WinGet

Dans PowerShell, vérifiez si l’une des sources WinGet configurées sur votre PC propose le paquet.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Continuez uniquement si le résultat indique l’identifiant `FELLOWPRO.CompanyBrain` et mentionne FELLOWPRO comme éditeur. Si WinGet ou le paquet est indisponible, demandez à votre service informatique la procédure d’installation approuvée. Exécutez uniquement la commande correspondant à l’action souhaitée.

### Installer l’application

```powershell
winget install FELLOWPRO.CompanyBrain
```

Pour vérifier l’installation, ouvrez Company Brain depuis le menu Démarrer.

### Mettre à jour l’application

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### Désinstaller l’application

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
