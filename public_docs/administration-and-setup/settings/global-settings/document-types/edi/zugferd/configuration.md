# ZUGFeRD 配置

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits 电子发票教程：处理 XRechnung / ZUGFeRD (Factur-X)、验证数据并自动化工作流
{% endembed %}

ZUGFeRD 发票开箱即用：标准配置始终处于活动状态。仅当您的供应商文件把值放在默认配置未读取的位置，或者您需要在验证界面中增加一个字段时，才需要更改它。本页说明在哪里更改 ZUGFeRD 格式的三个配置步骤，以及如何安全地使更改生效。有关 DocBits 默认读取的字段列表，请参阅 [ZUGFeRD 概览](README.md)。

## 支持的版本

DocBits 支持 ZUGFeRD 1.0、2.0、2.1、2.2、2.3、2.3.2、2.4 和 2.5（CII 和 UBL）版本，每个版本都有各自的 E-Doc 条目。详情请参阅[版本表](README.md#支持的-zugferd-版本)和[德国指南](../supported-electronic-documents/germany.md)。

## 打开配置

1. 前往 **Settings → Document Processing → Document Types → Invoice**。
2. 点击 **E-Doc**。列表按国家显示所有可用的电子文档格式。
3. 打开您要更改的 ZUGFeRD 版本。每个版本都有三个步骤：**Transformation**、**Preview** 和 **Extraction Paths**。

## 我应该更改哪个步骤？

| 步骤 | 作用 | 何时更改 |
| --- | --- | --- |
| **Transformation** | 读取 PDF 内的 XML，并将值保存到新的、更简单的 XML 结构中。 | 某个值位于默认配置未读取的位置，或者您想派生一个值。 |
| **Preview** | 生成文档的可读视图。 | 仅适用于 **Factur-X**。ZUGFeRD 文档使用原始 PDF 作为预览。 |
| **Extraction Paths** | 填充验证界面中的 DocBits 字段，例如发票表格。 | 您希望另一个 XML 值进入现有的 DocBits 字段，或希望填充一个新字段。 |

## 安全地更改某个步骤

三个步骤的流程相同。在您激活草稿之前，它不会影响正在使用的文档。

1. 打开该步骤（**Transformation**、**Preview** 或 **Extraction Paths**）。
2. 使用**铅笔图标**创建新草稿并选择该草稿。
3. 创建新字段或修改现有字段（参见下方各步骤的说明）。
4. 点击 **Save**。保存只会存储草稿。
5. 使用 **Preview** 测试面板和一份有代表性的已上传文档来测试草稿。
6. 用**对勾**激活草稿。

{% hint style="warning" %}
激活后，新版本将用于您组织中此格式今后所有的 ZUGFeRD 文档。请先使用有代表性的发票和贷项通知单进行测试。
{% endhint %}

### Transformation

在 Transformation 中，您定义用于在 XML 文件中定位某个值的路径，并将其保存到新的结构中，以便日后更容易访问这些数据。

如果您在此处添加或重命名值，则必须在 **Preview** 和 **Extraction Paths** 中使用**新创建的 XML 路径**，而不是原始路径。

### Preview

预览仅用于 **Factur-X**，不用于 ZUGFeRD；ZUGFeRD 使用原始 PDF。对于 Factur-X，它会生成用户可读的文档版本，您可以使用 HTML 对其进行自定义。如果您更改了 Transformation，请在预览布局中引用新的 XML 路径。

### Extraction Paths

Extraction Paths 用于填充验证界面，例如发票表格或发票布局中配置的字段。

* 左侧是 **DocBits 字段 ID**。您可以在 **Settings → Document Processing → Document Types → Invoice → Fields** 下找到这些 ID。
* 右侧是 Transformation 中创建的**值的路径**。

## 实际生效的规则与激活

对于检测出的 eDoc 格式，组织专属规则优先于默认规则。请检查活动的 Transformation，并确认转换后 XML 中哪个节点提供 `invoice_type`；路径取决于格式。渲染后的 Preview 不能证明已保存的文档类型正确。有关代码 381/261、后续脚本和重新处理的注意事项，请参阅[分类故障排查指南](../credit-note-recognized-as-invoice.md)。
