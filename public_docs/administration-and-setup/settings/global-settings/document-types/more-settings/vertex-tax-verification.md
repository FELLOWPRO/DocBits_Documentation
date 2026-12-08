# Vertex 税务验证

Vertex 税务验证会将供应商在发票上收取的税额与 Vertex 对相同行项目计算出的税额进行比较。DocBits 会向 Vertex 请求计算结果，并向用户显示这两个金额；如果供应商税额过高，则会停止处理文档。

## 工作原理

1. 文档到达触发点。你可以在 Vertex Tax 设置中选择触发点：**导出前**（默认）或**审批前**。
2. DocBits 将发票行项目发送给 Vertex，并接收计算出的税额。
3. DocBits 将结果写回文档：每个行项目的 **Vertex 税额**和 **Vertex 税率**，以及页眉汇总金额：**供应商税额**（发票上收取的税额）、**Vertex 税额**、小计和**差额**。
4. DocBits 将供应商税额与 Vertex 税额进行比较：

| 情况 | 结果 |
| --------- | ------ |
| 供应商税额高于 Vertex 税额，且差额**超过差额阈值** | 文档被拒绝。其状态变为**Vertex 税务已拒绝**。 |
| 供应商税额较高，但差额**在阈值范围内** | 文档被接受。 |
| 供应商税额等于 Vertex 税额 | 文档被接受。 |
| 供应商税额**较低**于 Vertex 税额 | 文档被接受，并计提差额。 |

结果消息会列出相关金额，例如：*已拒绝：供应商税额 $380.00 高于 Vertex 计算的税额 $140.00，差额为 $240.00（171.4%），超过已配置的 $25.00 阈值。*

用户可以在文档仪表板行中的 Vertex 图标处打开结果。**Vertex 税务验证**屏幕会显示横幅（包含消息的**验证失败**，或**验证成功**）、你设计的布局字段，以及按行显示税额的 Vertex 表格。

屏幕上还有两个用于继续或退回文档的布局按钮：

* **Approve** 按钮启动正常放行：如果该文档类型启用了审批，文档会进入审批，否则会被导出。
* **Restart workflow** 按钮将文档退回验证。该文档未完成的审批任务会被拒绝，并打开字段验证界面，以便用户在文档再次被检查之前更正发票。

用户看到这两个按钮中的哪一个，取决于您为该文档类型设计的布局。

{% hint style="info" %}
此验证仅针对导出配置类型为 **Vertex** 的文档类型运行。如果没有此类配置，文档将继续处理，不进行验证。
{% endhint %}

## 设置集成

打开**设置** → **第三方集成** → **Vertex 税**（侧边栏分组**系统与管理**）。您也可以点击**设置** → **模块** → **订单与财务** 下 **Vertex税务整合** 卡片上的 **开放顶点税**；该卡片只显示此链接提示，本身不包含任何设置。

1. 打开 **Vertex税务整合** 开关。此功能需要 Vertex 税务订阅。
2. 输入 Vertex 令牌端点的 **Base URL**、**Client ID** 和 **Client Secret**。
3. 点击 **Test connection**，然后点击 **Save**。
4. 设置容差和触发点：
   * **Variance Type：****Fixed Amount** 或 **Percent**。
   * **Variance Threshold：**仍可接受的偏差。默认值为固定金额 25。使用百分比模式时，请输入小数值，例如 0.05 表示 5 %。
   * **Variance Mode：**决定哪些偏差可能被拒绝。默认只拒绝**高于** Vertex 税额的供应商税额（多收）；较低的供应商税额会被接受，并计提差额。另一选项 **Reject over- and under-charges** 在两个方向上都应用阈值，因此过低的供应商税额也会被拒绝。仅当您的税务团队也希望发现少收情况时才选择它。
   * **Verification trigger：****Before Export** 或 **Before Approval**。选择 **Before Approval** 时，系统会在文档处理期间、进入审批流程前运行检查。如果检查本身失败，文档状态将变为 **Export Error**。

然后，为该文档类型添加类型为 **Vertex** 的导出配置（**设置** → **导出**）。该配置使用 TOML 映射文件。

<figure><img src="../../../../../.gitbook/assets/vertex-third-party-integration-20261207-zh.png" alt="第三方集成页面：Vertex 税卡片显示状态和主机名，旁边是“添加集成”卡片。主机名为占位符。"><figcaption><p>与 Vertex 的连接保存在<strong>设置 → 第三方集成</strong>下（主机名为占位符）。</p></figcaption></figure>

## 设计验证表单

验证屏幕上向用户显示的字段是按文档类型设计的。

1. 打开**设置** → **文档处理** → **文档类型**，选择文档类型，然后点击齿轮图标（**更多设置**）。
2. 打开 **Vertex 税务验证**卡片，然后点击**设计 Vertex 税务验证**。

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification.png" alt="文档类型设置中的 Vertex 税务验证卡片"><figcaption><p>Vertex 税务验证卡片。</p></figcaption></figure>

布局构建器会打开，布局类型为 **Vertex 税务验证**。将分组和字段拖入表单，例如包含发票号码、日期和交货日期的**发票详情**。**Vertex 表格面板**会显示税额比较结果，以及逐行显示 Vertex 税额的行项目。该面板是布局的一部分。

<figure><img src="../../../../../.gitbook/assets/vertex-layout-builder.png" alt="Vertex 税务验证布局的布局构建器，包含一个分组和 Vertex 表格面板"><figcaption><p>一个 Vertex 税务验证布局，包含“发票详情”分组和 Vertex 表格面板。</p></figcaption></figure>

有关布局构建器的工作方式，请参阅[布局管理器](../layout-manager/README.md)。
