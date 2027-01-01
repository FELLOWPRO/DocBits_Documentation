# 在 macOS 和 Windows 上安装 Company Brain

您可以直接在浏览器中使用 DocBits 的 [Company Brain](README.md) 功能，无需安装软件。如需使用桌面应用，请按照对应操作系统的说明进行安装。

## macOS · Homebrew

如果您的 Mac 搭载 Apple 芯片，且运行 macOS 13 Ventura 或更高版本，请打开“终端”。请先确保已安装 Homebrew。以下命令会添加 FELLOWPRO 软件源，仅将 Company Brain 软件包设为受信任的项目，然后安装应用。

```sh
brew tap fellowpro/company-brain
brew trust --cask fellowpro/company-brain/company-brain
brew install --cask fellowpro/company-brain/company-brain
```

### 打开应用

```sh
open -a "Company Brain (Homebrew)"
```

看到 Company Brain 窗口后即可开始使用。如需连接到 DocBits，请选择团队使用的环境，然后在浏览器中登录。

### 更新应用

```sh
brew update
brew upgrade --cask fellowpro/company-brain/company-brain
```

### 卸载应用

```sh
brew uninstall --cask fellowpro/company-brain/company-brain
```

Homebrew 会保留 Mac 上的本地数据。

## Windows · WinGet

在 PowerShell 中运行以下命令，检查电脑上配置的 WinGet 软件源是否提供该软件包。

```powershell
winget show --id FELLOWPRO.CompanyBrain --exact
```

请确认软件包 ID 为 `FELLOWPRO.CompanyBrain`，且发布者为 FELLOWPRO。确认无误后再继续。如果没有安装 WinGet 或找不到该软件包，请向 IT 部门咨询获准使用的安装方式。只需执行与所选操作对应的命令。

### 安装应用

```powershell
winget install FELLOWPRO.CompanyBrain
```

安装完成后，从“开始”菜单打开 Company Brain，确认应用可以正常启动。

### 更新应用

```powershell
winget upgrade FELLOWPRO.CompanyBrain
```

### 卸载应用

```powershell
winget uninstall FELLOWPRO.CompanyBrain
```
