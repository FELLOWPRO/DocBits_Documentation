---
description: 在 DocBits 中设置自定义主数据模板或 API 端点。
---

# 自定义主数据

自定义主数据让您可以将 DocBits 连接到您自己的某个 API 端点，并把它返回的数据用作主数据——例如您自己的供应商表或物料表——与 DocBits 为您维护的数据一起使用。开始之前，请与您的集成管理员准备好 API URL、认证信息和示例响应。

## 激活自定义主数据

自定义主数据是一个模块。要开启它，请前往 **设置 → 文档处理 → 模块 → Document Integration**，在 **Document type configuration** 部分激活 **Custom Master Data** 开关。

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-zh.png" alt="中文文档集成模块：脚本、扫描、条码及自定义主数据等选项；Select 仍为英文。未改动任何开关。"><figcaption><p>文档集成中 Document type configuration 部分的 Custom Master Data 开关</p></figcaption></figure>

有关模块的更多信息，请参见[模块](../../administration-and-setup/settings/document-processing/module/README.md)。

## 打开 Custom Master Data 对话框

模块激活后，前往 **设置 → 文档处理 → Lookup Master Data**。在左侧的主数据组列表中，点击 **ERP API Data** 旁边的**设置**图标，打开 **Custom Master Data** 对话框。**Imported** 旁边的加号图标用于 CSV 上传，而不是 API 端点。

<figure><img src="../../.gitbook/assets/site-extra-master-data-overview-zh.png" alt="中文主数据页面；已隐藏供应商及组织数据，所示配置的英语列标题保留原文。"><figcaption><p>Lookup Master Data — ERP API Data 旁边的设置图标会打开 Custom Master Data 对话框</p></figcaption></figure>

该对话框列出您的自定义主数据表及其 **Name**、**Mode**、**Method** 和 **Body Type**，并提供两种添加新表的方式：

- **Create Template** — 定义可复用的预设，在创建端点时可以选用。
- **Create Endpoint** — 连接一张由 DocBits 从您的 API 填充的主数据表。

<figure><img src="../../.gitbook/assets/DocBits_CMD_6.png" alt="Custom Master Data 对话框，包含 Create Template 和 Create Endpoint 按钮以及现有端点列表" width="375"><figcaption><p>包含 Create Template 和 Create Endpoint 的 Custom Master Data 对话框</p></figcaption></figure>

每个现有连接有四个行操作：

* **Edit** 打开端点配置。
* **Trigger Endpoint** 立即运行 API 调用，而不是等待下一次自动查询。
* **Clear data** 删除该数据集的所有记录，包括来自其他来源（例如 CSV 上传）的记录。端点配置会保留，因此您可以再次触发；在此之前，使用该数据集的查询不会返回结果。
* **Delete** 从 DocBits 中移除该连接。您那一侧的数据源保持不变。

## 创建模板

点击 **Create Template** 定义可在多个端点中复用的预设。模板在 **Create Preset** 页面中管理（**设置 → Lookup Master Data → Create Preset**）。

第一步是 **Select Preset**：选择预设使用您组织的 **ION API** 文件还是 **OAUTH2**。使用 ION API 时，您在下一个界面上传组织的 ION API JSON 文件；使用 OAUTH2 时，您在配置预设时输入凭据。

<figure><img src="../../.gitbook/assets/DocBits_CMD_7.png" alt="Create Preset 页面，Select Preset 步骤提供 ION API 和 OAUTH2" width="375"><figcaption><p>Create Preset — Select Preset：ION API 或 OAUTH2</p></figcaption></figure>

在 **Configure Preset** 步骤中，为预设指定不含空格的名称，选择 body 类型和请求方法，并输入基础 URL 和 API 调用的 URL。其余选项卡描述调用本身：

- **Params** — 作为键/值对的查询参数。
- **Headers** — 作为键/值对的 HTTP 头字段。
- **Authorization** — 认证类型及其 JSON 数据；上传字段接受认证 JSON 文件。
- **Body** — 请求正文，对使用正文的方法发送。

按下文对端点的说明继续 **Select Tabledata Path** 和 **Create Table with Response**，最后以 **Done** 结束。保存后的预设随后会出现在端点向导的 **Select Preset** 步骤中。

## 创建端点

点击 **Create Endpoint** 连接一张主数据表。向导共有四个步骤。

### 步骤 1 — Select Preset

选择起点：**Blank** 表示自行配置所有内容，**ION API** 根据您组织的 ION API 文件预填认证，**OAUTH2** 预填 OAuth2 认证，或选择您保存的某个模板。

<figure><img src="../../.gitbook/assets/DocBits_CMD_10.png" alt="Create 页面，Select Preset 步骤提供 Blank、ION API、OAuth2 和已保存的模板" width="375"><figcaption><p>Create Endpoint — Select Preset：Blank、ION API、OAuth2 或已保存的模板</p></figcaption></figure>

### 步骤 2 — Configure API Endpoint

输入不含空格的 **Endpoint Name**；该名称将成为您主数据表的名称。

如果查询应取决于正在处理的文档，请激活 **Dynamic Lookup Population Based on Document Fields**。DocBits 随后会用取自当前文档的值填充 API 调用中的占位符——在 URL、查询参数或请求头中——使调用能够返回与该文档匹配的数据。

选择调用的 **Body Type** 和 **Method**，并输入 **Base URL**。下方的选项卡描述调用：

- **Params** — 作为键/值对的查询参数；使用动态查询填充时，值可以来自文档字段。
- **Headers** — 作为键/值对的 HTTP 头字段，通过 **Add New** 添加。
- **Authorization** — 认证类型及其 JSON 数据。可用类型取决于所选预设。
- **Body** — 发送正文的方法所用的请求正文。**Beautify** 会格式化 JSON，使其更易阅读。

<figure><img src="../../.gitbook/assets/DocBits_CMD_8.png" alt="Configure API Endpoint 步骤，包含 Endpoint Name、Dynamic Lookup Population Based on Document Fields、Body Type、Method、Base URL 以及 Params、Headers、Authorization 和 Body 选项卡" width="375"><figcaption><p>Create Endpoint — Configure API Endpoint</p></figcaption></figure>

使用 **Continue** 进入下一步；**Back** 返回上一步，且不会丢失您的输入。

### 步骤 3 — Select Tabledata Path

以点表示法输入 API 响应中保存表数据的字段的 **JSON path**。页面会将 API 响应与提取的数据并排显示，以便您检查该路径是否选中了正确的条目。有关点表示法的更多信息，请参见[编写 JSONPath 表达式](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/)。

### 步骤 4 — Create Table with Response

将响应中的值映射到您想创建的列：输入列名称和响应中对应的值，然后点击 **Add**。使用 **Test Extraction** 在保存之前验证 DocBits 读取的值是否符合您的预期。

最后点击 **Done**，即可创建并填充您新的主数据表。

有关设置之后如何查找和使用主数据，请参见[主数据查询](../../administration-and-setup/settings/document-processing/master-data-lookup.md)。
