# Instalar Company Brain en macOS y Windows

Puedes utilizar [Company Brain](README.md) en la aplicación web de DocBits sin instalar nada. Para instalar la aplicación de escritorio, sigue las instrucciones de tu sistema operativo.

## macOS · Homebrew

En un Mac con chip de Apple y macOS 13 Ventura o posterior, abre Terminal. Necesitas Homebrew. Estos comandos añaden el repositorio de FELLOWPRO, marcan como fiable solo el paquete de Company Brain e instalan la aplicación.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### Abrir la aplicación

```sh
open -a "Company Brain (Homebrew)"
```

Cuando aparezca la ventana de Company Brain, la aplicación estará lista. Para conectarte a DocBits, selecciona el entorno de tu equipo e inicia sesión en el navegador.

### Actualizar la aplicación

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### Desinstalar la aplicación

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew conserva tus datos locales en el Mac.

## Windows · WinGet

Comprueba en PowerShell si alguna de las fuentes de WinGet configuradas en tu PC ofrece el paquete.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Continúa solo si el resultado muestra el identificador `FELLOWPRO.CompanyBrain` y FELLOWPRO como editor. Si WinGet o el paquete no están disponibles, pide al departamento de TI el método de instalación autorizado. Ejecuta solo el comando correspondiente a la acción que quieres realizar.

### Instalar la aplicación

```powershell
winget install FELLOWPRO.CompanyBrain
```

Para comprobar la instalación, abre Company Brain desde el menú Inicio.

### Actualizar la aplicación

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### Desinstalar la aplicación

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
