# Instalacja Company Brain w systemach macOS i Windows

Z [Company Brain](README.md) możesz korzystać w przeglądarce w ramach DocBits bez instalowania dodatkowego oprogramowania. Aby zainstalować aplikację komputerową, postępuj zgodnie z instrukcjami dla swojego systemu.

## macOS · Homebrew

Na komputerze Mac z układem Apple i systemem macOS 13 Ventura lub nowszym otwórz Terminal. Potrzebujesz narzędzia Homebrew. Poniższe polecenia dodają repozytorium FELLOWPRO, oznaczają jako zaufany tylko pakiet Company Brain i instalują aplikację.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### Uruchamianie aplikacji

```sh
open -a "Company Brain (Homebrew)"
```

Gdy pojawi się okno Company Brain, aplikacja jest gotowa do użycia. Aby połączyć się z DocBits, wybierz środowisko swojego zespołu i zaloguj się w przeglądarce.

### Aktualizacja aplikacji

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### Odinstalowanie aplikacji

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew pozostawia dane lokalne na komputerze Mac.

## Windows · WinGet

W programie PowerShell sprawdź, czy pakiet jest dostępny w jednym ze źródeł WinGet skonfigurowanych na komputerze.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Przejdź dalej tylko wtedy, gdy identyfikator pakietu to `FELLOWPRO.CompanyBrain`, a wydawcą jest FELLOWPRO. Jeśli brakuje narzędzia WinGet lub pakietu, zapytaj dział IT o zatwierdzoną metodę instalacji. Wykonaj tylko polecenie odpowiadające wybranej czynności.

### Instalacja aplikacji

```powershell
winget install FELLOWPRO.CompanyBrain
```

Aby sprawdzić, czy instalacja się powiodła, otwórz Company Brain z menu Start.

### Aktualizacja aplikacji

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### Odinstalowanie aplikacji

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
