# 验证设置和已接受的版本

本页介绍设置向导、已接受的 XRechnung 版本，以及 [电子发票验证](./) 页面中已接受的规范配置。只有组织管理员可以更改这些设置。

## 验证设置

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-zh-20261104.png" alt="接受的 XRechnung 版本"><figcaption><p>接受的 XRechnung 版本。</p></figcaption></figure>

**Validation Setup**卡片显示当前的验证规范配置：即设置向导的结果，例如 _B2G — 公共部门接收方_（供应商向公共机构开具的发票）。点击 **Edit answers** 可再次运行向导。向导会询问您的情况，例如您是作为公共部门客户还是企业客户接收发票，并根据答案设定您的发票所依据的验证标准。

## 已接受的 XRechnung 版本

**Accepted XRechnung versions** 列表显示所有 XRechnung 版本。勾选您接受的版本。版本未被勾选的发票会在执行任何其他检查之前被拒绝，结果代码为 `VAL-VERSION-NOT-ALLOWED`。如果未勾选任何版本，该筛选处于关闭状态，所有版本都会被接受。每个版本都会标记为 **current**、**deprecated** 或 **EOL**，并显示其发布日期。

## 已接受的规范配置

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-zh-20261104.png" alt="接受的 ZUGFeRD 和 Factur-X 规范配置"><figcaption><p>接受的 ZUGFeRD 和 Factur-X 规范配置。</p></figcaption></figure>

选择要接受的**Profile**（BASIC WL、BASIC、EN 16931 / COMFORT、EXTENDED、XRECHNUNG (CIUS)），使用 **Accept all** / **Clear**，然后点击 **Save**。

规范配置描述电子发票包含多少数据，从最少（BASIC WL）到扩展（EXTENDED）。请接受您的供应商实际发送且您的流程能够处理的规范配置，并清除其他配置。

## 严重级别 <a id="accepted-profiles-and-severity-model"></a>

每条验证规则都有一个**Severity**，用于决定规则触发后的处理方式：

| 严重级别 | 效果 |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **FATAL** | 错误严重到无法继续检查，因此 DocBits 会停止当前验证阶段。是否阻止文档处理，还取决于文档类型的 **Blocking** 设置。 |
| **ERROR** | 验证错误。开启 **Blocking** 时，文档状态变为 **Error**。这与手动选择 **Reject document** 是不同的操作。 |
| **WARNING** | 显示在验证报告中，但文档会照常通过工作流处理。                                     |
| **INFO** | 验证报告中的信息提示。不会阻止文档处理。 |

### 向导会更改什么

**Validation Setup** 卡片通过 **Edit answers** 打开同一个向导。该向导会**替换您组织的整套规则严重级别更改**，包括您在[规则表](validation-rule-severities.md)中所做的每一项覆盖。保存前，DocBits 会向您发出警告。请仔细检查 **Review and apply** 步骤；如果希望之后恢复这些覆盖，请先记下它们。

下一步：[规则严重级别](validation-rule-severities.md)和[按文档类型验证](validation-per-document-type.md)。
