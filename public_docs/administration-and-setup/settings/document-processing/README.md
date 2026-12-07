# 文档处理

**文档处理**设置决定 DocBits 如何读取、分类、补充、验证和导出文档，以及将文档保留多长时间。您可以在**设置**的**文档处理**组下找到它们。

大多数区域的更改会影响组织中**每一份新文档**的行为。请先用测试文档检查更改，并且每次只更改一个区域，这样您就能分辨哪项更改产生了哪种效果。

| 区域 | 用途 | 何时更改 |
| --- | --- | --- |
| [文档类型](../global-settings/document-types/README.md) | 每种文档类型的字段、表格和选项。 | 当某种文档类型需要其他字段或行为时。 |
| [导入](import/README.md) | 通过 FTP/SFTP 和电子邮件自动导入。 | 当文档应自动到达时。 |
| [OCR 设置](ocr-settings.md) | 如何从文档中读取文本。 | 当文本缺失或读取错误时。 |
| [分类与提取](classification-and-extraction/README.md) | 如何识别文档类型并提取值。 | 当文档被分配到错误的类型或值缺失时。 |
| [主数据查询](master-data-lookup.md) | 将提取的值与您的主数据比对。 | 当值应根据参考数据补全或检查时。 |
| [值列表](list-of-values.md) | 字段允许值的列表。 | 当某个字段只应接受已定义的值时。 |
| [规则管理](rule-manager/README.md) | 解决发票与采购订单数据之间差异的规则。 | 当采购订单匹配或导出需要您自己的解决规则时。 |
| [决策树](decision-trees/README.md) | 基于规则的路由和决策。 | 当文档应按条件路由或定价时。 |
| [电子文档](e-documents/README.md) | 电子发票的验证（例如 XRechnung、ZUGFeRD）。 | 当收到的电子发票应按标准检查时。 |
| [到期日计算](due-date-calculation.md) | 如何根据付款条件得出到期日和折扣日。 | 当到期日与您的付款条件不符时。 |
| [导出](export/README.md) | 处理后的文档导出到哪里以及如何导出。 | 当文档应以其他方式离开 DocBits 时。 |
| [模块](module/README.md) | 可选模块的开关，例如订单和财务。 | 当某个模块应启用或停用时。 |
| [文档到期](documents-expiry.md) | 文档在被删除前保留多长时间。 | 当保留规则发生变化时。 |

## 出现问题时从哪里开始

| 您想检查的内容 | 指南 |
| --- | --- |
| 文本缺失或读取错误 | [OCR 设置](ocr-settings.md) |
| 某个值应与参考数据比较 | [主数据查询](master-data-lookup.md)或[值列表](list-of-values.md) |
| 到期日出乎意料 | [到期日计算](due-date-calculation.md) |
| 文档应离开 DocBits | [导出](export/README.md) |
| 某条规则应路由或更改文档 | [决策树](decision-trees/README.md) |
