# WatchDog

**1. WatchDog 是什么以及在哪里运行**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part1/v1/en.mp4" %}

**2. 工作原理以及与云端的区别**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part2/v1/en.mp4" %}

**3. 文档在系统中的流转路径**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part3/v1/en.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-overview-zh.svg" alt="WatchDog 的文件夹监控、DocBits 处理流程及导出目标。"><figcaption><p>WatchDog 的文件夹监控、DocBits 处理流程及导出目标。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-infographic-en.png" alt="WatchDog 信息图"><figcaption></figcaption></figure>

**WatchDog** 是一项基于 Windows 的本地部署服务，可监控本地文件夹中的新文档，将其上传到 DocBits Cloud 进行处理，并将处理完成的文档导出到本地文件夹或 ERP 系统。

## 主要功能

* **自动监控文件夹** — 监控本地路径和 UNC 网络路径中的新 PDF 文件
* **支持多种配置** — 每个实例支持多个导入和导出配置
* **6 种导出方式** — 本地文件夹、Infor IDM、Infor BOD、ION API、GLS840MI、REST API
* **自动更新** — 自动更新版本，失败时回滚
* **远程管理** — 通过 DocBits 界面重启、更新和配置

## 快速入门

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-general-safe-zh.png" alt="当前中文 WatchDog General Tab 页面，同时展示服务状态和安装入口。图中的离线状态只是测试环境的当前值；命令和安装路径已隐藏，未重启或配置服务。"><figcaption><p>当前中文 WatchDog General Tab 页面，同时展示服务状态和安装入口。图中的离线状态只是测试环境的当前值；命令和安装路径已隐藏，未重启或配置服务。</p></figcaption></figure>

### 1. 下载 WatchDog

在 DocBits 应用的 **Settings → System & Administration → Watchdog → General Tab** 中下载 `WatchDog.exe`。

### 2. 使用 API 密钥进行配置

以管理员身份打开 **Command Prompt as Administrator** 并运行：

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> **注意：** API 密钥可在 DocBits 的 WatchDog General Tab 设置中找到。此密钥用于将 WatchDog 连接到您的 DocBits 组织。

### 3. 安装为 Windows 服务

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. 在 DocBits 中创建配置

所有导入和导出配置都直接在 **DocBits 应用** 中创建：

**Settings → System & Administration → Watchdog → Configurations Tab**

* **Import Configurations** — 定义监控文件夹和文档类型
* **Export Configurations** — 定义导出目标、XSLT 模板和导出方式

> **重要：** 导出配置必须指定**文档类型**（`doc_type`）。未指定文档类型的配置将被拒绝。

### 5. 自动启动（可选）

如需在启动时自动启动 WatchDog：

1. 打开 **Services**（`Win + R` → `services.msc`）
2. 在列表中找到 **WatchDog**
3. 将**Startup Type**设为**Automatic (Delayed Start)**

## 命令参考

| 命令 | 描述 |
| :--- | :--- |
| `WatchDog.exe -api KEY` | 配置 API 密钥并连接到 DocBits |
| `WatchDog.exe install` | 安装为 Windows 服务 |
| `WatchDog.exe start` | 启动服务 |
| `WatchDog.exe stop` | 停止服务 |
| `WatchDog.exe debug` | 以控制台模式运行以进行故障排查 |
| `WatchDog.exe --version` | 显示当前版本 |
| `WatchDog.exe --list-folders` | 列出已配置的监控文件夹 |
| `WatchDog.exe remove` | 卸载服务 |

## 更多资源

* [WatchDog 安装](watchdog-installation.md)
* [WatchDog 配置](watchdog-v2-configuration.md)
* [WatchDog 管理员常见问题](watchdog-admin-faq.md)
