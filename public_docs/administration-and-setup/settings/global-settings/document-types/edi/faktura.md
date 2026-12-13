# FatturaPA：在发票行上显示属性

FatturaPA 是意大利电子发票格式（有关支持的格式，请参阅[意大利指南](supported-electronic-documents/italy.md)）。本页介绍如何在更改映射或发票预览之前检查行属性，例如采购订单编号。当 XML 中的某个值在验证屏幕的发票表格中缺失，或已被提取但未显示在发票预览中时，请使用本页。**检查当前生效的映射之前，请勿添加第二个 `PURCHASE_ORDER` 列：标准映射中已经包含一个。**

## 查找三个 FatturaPA 文件

打开 **设置 → 文档处理 → 文档类型 → Invoice → 电子文档**，然后展开 **FATTURAPA**。当前列表中有三个不同的文件：

* **TRANSFORMATION (XSLT)** 读取源 FatturaPA XML，并生成规范化的发票数据。
* **PREVIEW (XSLT)** 根据这些数据生成可视化的 HTML/PDF 风格发票预览。
* **EXTRACTION PATHS (JSON)** 将规范化后的值映射到 DocBits 字段和表格列。

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-list-en.png" alt="电子文档设置，显示 FATTURAPA 及其转换、预览和提取路径"><figcaption><p><em>图示语言 · 英语</em> — 电子文档设置中的 FATTURAPA 文件列表。</p></figcaption></figure>

## 检查提取的行值

打开 **EXTRACTION PATHS (JSON)**。在生效版本中，找到 `tables` 数组及其中的 `columns`。标准版本已包含 `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`。编辑前，请在真实测试发票中检查该值。如果需要添加其他属性，请先在规范化数据中确认其值，然后在草稿版本中添加一个不同的列名及对应路径。

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-json-en.png" alt="FATTURAPA Extraction Paths JSON with active version and an existing PURCHASE_ORDER table column"><figcaption><p><em>图示语言 · 英语</em> — 生效的 JSON 提取映射中已包含采购订单列。</p></figcaption></figure>

## 仅在需要时更改转换或预览

如果缺少规范化后的值，请检查 **TRANSFORMATION (XSLT)** 以及应生成该值的源 XML 路径。此处的更改会影响后续映射和预览步骤所使用的数据。如果提取的值正确，但未显示在可视化发票中，请检查 **PREVIEW (XSLT)** 以及该模板中的相关表格行。这两个 XSLT 文件的用途不同。

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-transformation-en.png" alt="FATTURAPA active Transformation XSLT producing normalized INVOICE data"><figcaption><p><em>图示语言 · 英语</em> — 转换会读取源 XML 并生成规范化的发票字段。</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-preview-en.png" alt="FATTURAPA active Preview XSLT with HTML output and invoice table styles"><figcaption><p><em>图示语言 · 英语</em> — 预览控制发票的可视化输出。</p></figcaption></figure>

使用版本卡片上的铅笔图标准备更改。检查草稿，并使用一张有代表性的 FatturaPA 发票通过 **Preview** 进行预览。激活草稿会改变贵组织今后所有 FatturaPA 发票的输出，因此请先测试。

请勿假定所有电子文档都有固定的原产国。请根据源文档和组织配置，检查发票的国家/地区、货币和编号格式。
