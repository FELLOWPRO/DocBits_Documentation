# XRechnung 配置

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits 电子发票教程：处理 XRechnung / ZUGFeRD (Factur-X)、验证数据并自动化工作流
{% endembed %}

XRechnung 的配置方式与其他电子文档格式相同。仅当您为组织维护电子文档格式时才更改这些文件；需要管理员权限。

## 在哪里找到

**Settings → Document Processing → Document Types**，在文档类型（通常为 Invoice）上打开 **E-Doc**，然后展开 XRechnung 格式。该格式会列出其配置文件，并显示状态（Default 或 Custom）、类型、版本和最后修改日期。打开、编辑和测试这些文件的方式与 EDI 相同；请参阅 [EDI 设置](../edi/README.md)。

## 三个文件

| 文件 | 类型 | 作用 |
| :--- | :--- | :--- |
| Transformation | XSLT | 将收到的 XRechnung 的 XML 转换为 DocBits 所用的结构化 XML。它通过诸如 `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />` 的表达式读取值。请参阅 [Transformation 指南](../edi/edi-transformation-file-guide.md)。 |
| Extraction Paths | JSON | 将该 XML 的值映射到 DocBits 字段和表格列的 XPath 表达式，例如 `"invoice_id": "//INVOICE/INVOICE_ID/text()"`。要添加字段，请为其添加路径。请参阅 [Extraction Paths 指南](../edi/edi-extraction-paths-file-guide.md)。 |
| Preview | XSLT | 控制文档的可读显示。请参阅 [Preview 指南](../edi/edi-preview-file-guide.md)和[标准预览](standard-preview.md)。 |

值必须先由 Transformation 提供，Extraction Path 才能获取它：要提取客户参考号等额外的值，请先在 Transformation 中添加，再在 Extraction Paths 中添加其路径。

## 更改与测试

处于活动状态的版本不能直接编辑。请使用铅笔图标创建草稿并进行更改，使用上传的 XRechnung 通过 **Sample document** 和 **Run all steps** 进行测试，然后用对勾激活。激活某个版本会替换之前处于活动状态的版本，较早的版本仍保留在版本列表中。

## 文档类型与贷项通知单

组织专用（Custom）文件优先于检测到的格式的 Default 文件。请检查转换后 XML 的哪个节点提供文档类型（`invoice_type`）。对于显示为发票的贷项通知单（代码 381/261），请参阅[电子贷项通知单被识别为发票](../credit-note-recognized-as-invoice.md)。字段映射请参阅 [CII 字段映射](xrechnung-3-0.md)页面。
