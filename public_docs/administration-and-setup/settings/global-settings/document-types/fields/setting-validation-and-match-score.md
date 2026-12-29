# 设置验证和匹配分数

**Force Validation**、**OCR** 和 **Match Score** 决定字段值何时需要人工关注。它们是相互独立的设置，可以针对文档类型的每个字段分别设置。

打开 **Settings → Document Processing → Document Types**，在文档类型的卡片上选择 **Fields**，并使用 **Search by Name** 查找字段，例如 `invoice_id`（显示为 **Invoice number**）。每次更改后请点击 **Save Settings**。

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-zh.png" alt="invoice_id 字段行，包含强制验证、光学字符识别和匹配得分的独立列"><figcaption><p>Force Validation、OCR 和 Match Score 是字段行中的独立列。</p></figcaption></figure>

## Force Validation

开启 **Force Validation** 时，用户必须在验证界面中确认该字段的值。在此之前，该字段会被报告为“requires validation”，文档尚未就绪。请将它用于出错代价高的值，例如金额或银行信息。

* 它与 **Required** 是分开的。**Required** 只检查字段是否有值；将字段标记为必填并不会开启 Force Validation。
* 对于 **Hidden** 字段，该复选框被锁定；开启 **Hidden** 也会关闭 Force Validation。
* 它不会创建比较规则或正则表达式。自定义检查需单独配置，请参阅[自定义验证规则](../custom-validation-rules.md)。

## OCR 阈值

**OCR** 值是值所需的最低识别置信度（0 到 100）。如果提取值的置信度低于该值，并且还没有人确认过该字段，DocBits 会用“低置信度”消息标记该字段，以便用户检查。

## Match Score 阈值

**Match Score** 值是值所需的最低匹配分数（0 到 100）。如果提取值的分数低于该值，并且还没有人确认过该字段，DocBits 会用“低匹配分数”消息标记该字段。

## 默认值与按字段设置的值

* 每个字段行都带有自己的 **OCR** 和 **MATCH SCORE** 值，除非更改，否则设为 50。顶部的滑块会一次性将其值写入所有行，并替换按字段设置的值。
* 字段行中的值仅适用于该字段；不存在从滑块继承的情况。
* 阈值越高，警告和人工检查越多；阈值越低，则越少。请先使用默认值，只对经常导致错误值或不必要警告的字段更改阈值。
* **Restore defaults** 会立即重置文档类型的所有字段设置（而不仅仅是阈值），没有确认提示。只有在您想放弃自己的全部设置时才使用它。

字段的检查顺序为：**Required**（值缺失），然后是 **Force Validation**，再然后是 OCR 和 Match Score 阈值。

有关其他列，请参阅[字段](README.md)和[配置字段属性](configuring-field-properties-1.md)。

**何时可以认为匹配结果可靠？** · [排查故障](../../../../../practice/50-cases.md#set-6)
