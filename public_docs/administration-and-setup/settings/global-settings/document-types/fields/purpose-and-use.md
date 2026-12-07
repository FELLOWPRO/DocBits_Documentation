# 用途与使用

**Field Settings** 按文档类型控制每个字段在处理和验证期间的处理方式：是否必须填写、用户能否看到或编辑、是否需要人工确认，以及识别需要达到多高的置信度，值才会在没有警告的情况下被接受。

请在 **Settings → Document Processing → Document Types** 下打开该页面，并在文档类型的卡片上选择 **Fields**。

<figure><img src="../../../../../.gitbook/assets/field-settings-page-en-20261031.png" alt="发票文档类型的 Field Settings 页面，顶部为识别滑块，下方为 Invoice details 字段组"><figcaption><p>发票文档类型的 Field Settings：顶部为识别滑块，下方每个字段一行。</p></figcaption></figure>

## 何时更改字段设置

* 某个值经常缺失或错误，并且用户不得在没有该值的情况下完成文档：将字段标记为 **Required**。
* 某个值必须始终由人工检查，例如要支付的金额：使用 **Force Validation**。
* 某个值仅供参考显示，或由脚本填充：使用 **Read Only** 或 **Hidden**。
* 被标记为低置信度或低匹配警告的字段过多或过少：调整 **OCR** 和 **Match Score** 阈值。

## 需要注意的事项

* 更改仅适用于所选的文档类型。其他文档类型保留各自的设置。
* 字段行中的更改在您点击 **Save Settings** 时生效。**Restore defaults**、**Create field** 和 **Create new group** 会立即执行。
* **Required** 和 **Force Validation** 等设置会改变用户在文档通过验证之前必须做的事情。每次更改后，请检查几份真实文档，最好先在测试组织中进行。

每一列的详细说明见[字段](README.md)和[配置字段属性](configuring-field-properties-1.md)。
