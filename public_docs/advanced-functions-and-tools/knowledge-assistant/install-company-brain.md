# Instalar o Company Brain no macOS e no Windows

Você pode usar o [Company Brain](README.md) no DocBits pelo navegador sem instalar nada. Para instalar o aplicativo de desktop, siga as instruções do seu sistema operacional.

## macOS · Homebrew

Em um Mac com chip da Apple e macOS 13 Ventura ou posterior, abra o Terminal. É necessário ter o Homebrew instalado. Estes comandos adicionam o repositório da FELLOWPRO, marcam apenas o pacote do Company Brain como confiável e instalam o aplicativo.

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### Abrir o aplicativo

```sh
open -a "Company Brain (Homebrew)"
```

Quando a janela do Company Brain aparecer, o aplicativo estará pronto para uso. Para se conectar ao DocBits, escolha o ambiente da sua equipe e entre pelo navegador.

### Atualizar o aplicativo

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### Desinstalar o aplicativo

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

O Homebrew mantém os dados locais no Mac.

## Windows · WinGet

No PowerShell, verifique se alguma das fontes do WinGet configuradas no seu computador oferece o pacote.

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

Continue apenas se o resultado mostrar o ID `FELLOWPRO.CompanyBrain` e a FELLOWPRO como fornecedora do pacote. Se o WinGet ou o pacote não estiver disponível, peça à equipe de TI o procedimento de instalação aprovado. Execute apenas o comando da ação desejada.

### Instalar o aplicativo

```powershell
winget install FELLOWPRO.CompanyBrain
```

Para verificar a instalação, abra o Company Brain pelo menu Iniciar.

### Atualizar o aplicativo

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### Desinstalar o aplicativo

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
