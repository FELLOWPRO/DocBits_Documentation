# 导出

导出会将已批准的文档及其提取的数据发送到目标系统：您的 ERP、诸如 Infor IDM 之类的存档、文件服务器，或任何接受 Webhook 的系统。您在此为每种文档类型定义一个或多个导出配置。某份文档运行哪个配置，取决于其文档类型，以及（可选的）子组织。

## 在哪里找到它

**设置 → 文档处理 → 导出**（侧边栏分组 **文档处理**）。

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access-zh.png" alt="设置侧边栏中文档处理分组内的导出条目"><figcaption><p>从设置中的文档处理分组打开导出配置。</p></figcaption></figure>

## 导出列表

导出页面显示所有已配置的导出以及它们是否处于启用状态。每一行显示：

* **状态指示器**：绿色表示导出已启用，红色表示已停用。
* **名称**：导出配置的名称。
* **文档类型**：该导出所配置的文档类型。
* **子组织**：如果导出仅限于某个子组织，则在此设置。
* **导出方式**：文档发送到哪里（例如 Infor、IDM、SFTP）。
* **操作**：编辑、删除，或启用/停用配置。

### 已启用导出的规则

对于组织或子组织内的每种文档类型：

* 您**只能有一个已启用的 Infor 导出**。
* 您**只能有一个已启用的非 Infor 导出**（例如 Webhook 或 SFTP）。

同一文档类型可以同时拥有一个已启用的 Infor 导出和一个已启用的非 Infor 导出。您也可以为不同的子组织配置不同的导出，例如子组织 A 使用一个 Infor 导出，子组织 B 使用另一个 Infor 导出。

## 创建新的导出

1. 选择 **New**。
2. 选择**导出类型**（见下表）。
3. 填写通用字段以及该导出类型特有的字段。
4. 保存配置。

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button-zh.png" alt="新建导出配置表单及其基本信息"><figcaption><p>新建导出配置的表单。</p></figcaption></figure>

## 我需要哪种导出类型？

| 导出类型 | 适用情形 |
| --- | --- |
| **Webhook** | 您的某个系统通过 HTTP URL 接受文档。 |
| **SFTP** | 您将文件传送到 SFTP 服务器，可选择使用 XSLT 文件进行转换。 |
| **SMB** | 您将文件传送到 Windows 网络共享，可选择使用 JPL 映射文件进行转换。 |
| **Infor Export to SFTP** | 您将 Infor 映射输出（IDM 和 BOD）发送到 SFTP 文件夹。 |
| **Infor IDM** | 您在 Infor IDM 中归档文档。 |
| **Infor ION** | 您通过 ION 以 BOD 的形式将文档发送到 Infor。 |
| **Infor IDM + ION BOD** | 您在一个配置中同时在 IDM 中归档并通过 ION 发送 BOD。 |
| **Infor IDM + LN** | 您在 IDM 中归档，并在适用于 CloudSuite 的 Infor ERP（LN）中记账。 |
| **Infor IDM + M3** | 您在 IDM 中归档，并在适用于 CloudSuite 的 Infor M3 中记账。 |
| **Infor IDM + M3 (toml)** | 同上，但 M3 映射是 TOML 文件（例如使用规则管理器创建）。 |

## 通用字段

以下字段存在于每种导出类型中：

| 字段 | 说明 |
| --- | --- |
| **Title** | 导出配置的名称，显示在导出列表中。 |
| **Sub-Organization**（可选） | 如果为空，导出适用于主组织。如果已选择，则仅适用于该子组织。 |
| **Document Type** | 此导出适用的文档类型。 |

## 各导出类型的字段

### Webhook

<figure><img src="../../../../.gitbook/assets/prior-t006-zh.png" alt="Webhook 导出配置"><figcaption><p>Webhook 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **Export URL** | 文档发送到的目标 URL。 |

### SFTP

<figure><img src="../../../../.gitbook/assets/prior-t007-zh.png" alt="SFTP 导出配置"><figcaption><p>SFTP 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **Username** | SFTP 服务器的用户名。 |
| **Password** | SFTP 账户的密码。该账户需要对该文件夹有写入权限。 |
| **Server URL** | SFTP 服务器的主机名或 IP 地址。 |
| **Port** | SFTP 服务器的端口。 |
| **Folder** | 服务器上上传文档的路径（例如 `/incoming/invoices/`）。该文件夹必须存在且可写。 |
| **XSLT File（可选）** | 转换 DocBits 的默认导出格式。仅当接收系统需要不同的结构时才使用。如果默认格式已足够，请留空。 |

**高级设置**

| 设置 | 说明 |
| --- | --- |
| **Filename Export Mode** | 导出的文件是保留其原始文件名，还是重命名为 DocBits 文档 ID。 |
| **Include Document History** | 如果启用，导出的文件会包含文档历史，基于仪表板上可用的日志。 |

<figure><img src="../../../../.gitbook/assets/prior-u016-zh.png" alt="SFTP 导出的高级选项"><figcaption><p>SFTP 导出的高级选项。</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/prior-u017-zh.png" alt="Infor Export to SFTP 配置"><figcaption><p>Infor Export to SFTP 配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **IDM Mapping File** | 从文件管理器中选择映射文件。请参阅 [IDM 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md)。 |
| **BOD Mapping File** | 从文件管理器中选择映射文件。请参阅 [BOD 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)。 |
| **Folder** | 服务器上上传文档的路径（例如 `/incoming/invoices/`）。该文件夹必须存在且可写。 |

### SMB

<figure><img src="../../../../.gitbook/assets/prior-u018-zh.png" alt="SMB 导出配置"><figcaption><p>SMB 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **Username** | SMB 共享的用户名。 |
| **Password** | SMB 身份验证的密码。 |
| **Server URL** | SMB 服务器的地址。 |
| **Port** | SMB 共享的端口。 |
| **Folder** | 共享内保存文档的文件夹路径（例如 `/incoming/invoices/`）。该文件夹必须存在且可写。 |
| **JPL Mapping File（可选）** | 在写入共享之前转换导出的数据。仅当数据必须符合外部格式要求或系统期望时才使用。如果不需要转换，请留空。 |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/prior-u019-zh.png" alt="Infor IDM 导出配置"><figcaption><p>Infor IDM 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **ION Mapping File** | 从文件管理器中选择映射文件。 |
| **IDM Mapping File** | 从文件管理器中选择映射文件。请参阅 [IDM 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md)。 |
| **Cloud / On-Prem toggle** | Cloud：适用于 Infor CloudSuite 时选择。On-Prem：Infor 为自行托管时选择。 |

### Infor ION

<figure><img src="../../../../.gitbook/assets/prior-u020-zh.png" alt="Infor ION 导出配置"><figcaption><p>Infor ION 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **ION Mapping File** | 从文件管理器中选择映射文件。 |
| **BOD Mapping File** | 从文件管理器中选择映射文件。请参阅 [BOD 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)。 |
| **Cloud / On-Prem toggle** | Cloud：适用于 Infor CloudSuite 时选择。On-Prem：Infor 为自行托管时选择。 |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/prior-u021-zh.png" alt="Infor IDM + ION BOD 导出配置"><figcaption><p>Infor IDM + ION BOD 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **ION Mapping File** | 从文件管理器中选择映射文件。 |
| **IDM Mapping File** | 从文件管理器中选择映射文件。请参阅 [IDM 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md)。 |
| **BOD Mapping File** | 从文件管理器中选择映射文件。请参阅 [BOD 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)。 |
| **Cloud / On-Prem toggle** | Cloud：适用于 Infor CloudSuite 时选择。On-Prem：Infor 为自行托管时选择。 |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u022-zh.png" alt="Infor IDM + LN 导出配置"><figcaption><p>Infor IDM + LN 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **ION Mapping File** | 从文件管理器中选择映射文件。 |
| **IDM Mapping File** | 从文件管理器中选择映射文件。请参阅 [IDM 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md)。 |
| **LN Mapping File** | 从文件管理器中选择映射文件。请参阅 [LN 映射示例](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/)。 |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u023-zh.png" alt="Infor IDM + M3 导出配置"><figcaption><p>Infor IDM + M3 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **ION Mapping File** | 从文件管理器中选择映射文件。 |
| **IDM Mapping File** | 从文件管理器中选择映射文件。请参阅 [IDM 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md)。 |
| **M3 Mapping File** | 从文件管理器中选择映射文件。请参阅 [M3 映射示例](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md)。 |

### Infor IDM + M3 (toml) (CloudSuite)

[使用 TOML 映射导出到 M3](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../../.gitbook/assets/prior-u024-zh.png" alt="使用 TOML 的 Infor IDM + M3 导出配置"><figcaption><p>使用 TOML 的 Infor IDM + M3 导出配置</p></figcaption></figure>

| 字段 | 说明 |
| --- | --- |
| **ION Mapping File** | 从文件管理器中选择映射文件。 |
| **IDM Mapping File** | 从文件管理器中选择映射文件。请参阅 [IDM 映射指南](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md)。 |
| **M3 toml Mapping File** | 从文件管理器中选择映射文件，或使用 **Select TOML** 选项，使用通过规则管理器创建的 TOML 文件。请参阅[规则管理器指南](../rule-manager/)。 |

## 视频教程：配置并测试 ERP 导出

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/zh.mp4" %}
配置并测试 ERP 导出
{% endembed %}

[查看带字幕和章节的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/zh.html)

视频使用专门的测试配置、虚构的发票以及不在生产 ERP 中记账的测试接收端。部分产品原生标签可能仍为其他语言；技术字段标识符保持不变。

### 视频中展示的步骤

1. 在导出配置中，检查文档类型、组织和导出类型。本例在云端使用通用 API 导出。凭证（JSON）和 TOML 字段映射是独立的文件。
2. 上传修正后的 TOML 映射文件并保存配置。重新打开它，确认修改已保存。
3. 返回导出失败的发票，只重新启动一次导出。等待处理完成；仅仅接受请求并不能证明传输成功。
4. 检查 DocBits 是否显示该发票已完成，并且接收端的回执与发票一致（发票号码、供应商、金额、货币）。

<figure><img src="../../../../.gitbook/assets/admin-configuration-zh-recovery-export-v1.png" alt="限定于培训文档类型的导出配置"><figcaption><p>限定于培训文档类型的导出配置。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-zh-recovery-export-v1.png" alt="测试接收端的回执；没有 ERP 记账"><figcaption><p>测试接收端的回执。回执确认的是传输，而不是 ERP 记账。</p></figcaption></figure>

{% hint style="info" %}
在视频中，发送给接收端的发票号码来自 DocBits 字段 `invoice_id`。测试只涵盖抬头数据。发票行项目和 ERP 记账需要在各自项目中另做业务核验。在实际项目中，目标系统、权限和子组织必须与预期流程相匹配。
{% endhint %}

## 向 Infor LN 和 CSD 发送发票

请参阅 [Infor LN](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md)、[Infor CSD](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) 和[集成检查清单](../../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)。使用针对目标 ERP 约定的接口和映射。
