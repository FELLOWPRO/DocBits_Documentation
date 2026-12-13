# EDI 映射

EDI 映射页面是参考表。每一行列出一个 DocBits 字段、通常提供其值的 EDI 元素（段和位置，例如 `BIG02`）以及简短说明。标记为“尚未映射”的行在参考中没有来源元素。在准备或审查 EDI 文档类型的转换和提取路径时，请使用这些表；有关如何配置 EDI，请参阅 [EDI 设置](../README.md)。

要在当前应用中找到映射层级：

1. 打开 **设置 → 文档类型**，找到您用于该电子文档的文档类型，例如 **发票**。
2. 在该文档类型的卡片中选择 **电子文档**。下一个视图按电子文档格式对可用的映射部分进行分组。
3. 在格式列表中找到 **EDI** 并展开该分组。图中所示的层级包含 **结构描述**、**转换**、**预览** 和 **提取路径**。各列显示每个部分的名称、状态、类型、版本和最后修改日期。

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="发票文档类型卡片，页脚中带有电子文档链接"><figcaption><em>图示语言 · 英语</em> — 在相应的文档类型卡片上选择电子文档。此示例使用发票。</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/site-all-edi-list-zh.png" alt="展开的 EDI 映射分组，包含结构描述、转换、预览和提取路径，显示 JSON 和 XSLT 类型"><figcaption>展开的 EDI 分组。状态列显示文件是默认版本还是贵组织的自定义版本。</figcaption></figure>

请打开与您使用的消息类型相对应的页面：

* [EDI 810（发票）映射](edi-810-invoice-mapping.md)
* [EDI 850（采购订单）映射](edi-850-purchase-order-mapping.md)
* [EDI 855（采购订单确认）映射](edi-855-purchase-order-acknowledgement-mapping.md)
* [EDI 856（提前发货通知）映射](edi-856-advance-shipment-notice-mapping.md)

这些表仅作说明。在依赖某个映射之前，请对照合作伙伴的实施指南进行检查，并使用有代表性的文件进行测试。
