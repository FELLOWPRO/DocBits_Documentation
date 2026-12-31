# WatchDog

**办公室里的扫描件如何进入 ERP 系统？**

WatchDog 作为 Windows 服务在公司网络中运行。它监控指定文件夹，将新文件上传到 DocBits。处理完成后，WatchDog 获取本地导出任务，将结果保存到目标文件夹或发送到 ERP 系统。

**1. WatchDog 监控哪些文件夹？**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part1/20dd16cea702/zh.mp4" %}

[观看带中文字幕的视频 · 2:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=short-watchdog-overview-part1)

**2. 什么时候需要 WatchDog，什么时候只用云端就够了？**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part2/385aac4fcc4e/zh.mp4" %}

[观看带中文字幕的视频 · 1:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=short-watchdog-overview-part2)

**3. 从扫描文件夹经 DocBits 到 ERP 系统**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part3/7542efae1b86/zh.mp4" %}

[观看带中文字幕的视频 · 2:39](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=short-watchdog-overview-part3)

<figure><img src="../../../.gitbook/assets/watchdog-overview-zh.svg" alt="WatchDog 的文件夹监控、DocBits 处理流程及导出目标。"><figcaption><p>WatchDog 的文件夹监控、DocBits 处理流程及导出目标。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-chart-zh-6cae03ca41.png" alt="WatchDog 将文件上传至 DocBits，并获取要导出到本地的处理结果。"><figcaption><p>WatchDog 将文件上传至 DocBits，并获取要导出到本地的处理结果。</p></figcaption></figure>

## 主要功能

* **自动监控文件夹** — 监控本地路径和 UNC 网络路径中的新 PDF 文件
* **支持多种配置** — 每个实例支持多个导入和导出配置
* **6 种导出方式** — 本地文件夹、Infor IDM、Infor BOD、ION API、GLS840MI、REST API
* **自动更新** — 自动更新版本，失败时回滚
* **远程管理** — 通过 DocBits 界面重启、更新和配置

## 快速入门

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-general-safe-zh.png" alt="WatchDog 的“一般的”选项卡显示服务状态和安装入口。图中为测试环境的离线状态，命令和安装路径已隐藏。"><figcaption><p>WatchDog 的“一般的”选项卡显示服务状态和安装入口。图中为测试环境的离线状态，命令和安装路径已隐藏。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-tabs-zh-9b098dfa9b.png" alt="在设置中打开 WatchDog，选择“一般的”选项卡。"><figcaption><p>在设置中打开 WatchDog，选择“一般的”选项卡。</p></figcaption></figure>

### 1. 下载 WatchDog

<figure><img src="../../../.gitbook/assets/watchdog-download-zh-228ebeacfd.png" alt="点击“立即下载”获取 Windows 安装程序。"><figcaption><p>点击“立即下载”获取 Windows 安装程序。</p></figcaption></figure>

### 2. 使用 API 密钥进行配置

以管理员身份打开**命令提示符**，将 `YOUR_API_KEY` 替换为您的 API 密钥，然后运行以下命令。

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> 您可以在 WatchDog 的“一般的”选项卡中找到组织的 API 密钥。请妥善保管密钥。

### 3. 安装为 Windows 服务

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. 在 DocBits 中创建配置

所有导入和导出配置都直接在 **DocBits 应用** 中创建：

在设置中打开 WatchDog，选择“配置”选项卡。

* **导入配置** — 定义监控文件夹和文档类型
* **导出配置** — 定义导出目标、XSLT 模板和导出方式

> **重要：** 导出配置必须指定**文档类型**（`doc_type`）。未指定文档类型的配置将被拒绝。

### 5. 自动启动（可选）

如需在启动时自动启动 WatchDog：

1. 打开 **服务**（`Win + R` → `services.msc`）
2. 在列表中找到 **WatchDog**
3. 将**启动类型**设为**自动（延迟启动）**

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
