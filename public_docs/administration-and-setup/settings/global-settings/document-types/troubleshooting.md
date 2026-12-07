# 故障排查

配置文档类型时的常见情况。表中提到的设置页面对各个区域有详细说明。

| 现象 | 检查内容 |
| --- | --- |
| 文档类型不处理文档。 | 打开 **Settings → Document Processing → Document Types**，检查其卡片上的 **Activate**（激活）开关是否已打开。新建的自定义类型在您打开开关之前处于未激活状态。**Extraction** 开关只用于选择提取模式（Flex 或 Fix），不会启用或停用该类型。参见[激活或停用文档类型](activation.md)。 |
| 卡片上缺少 Validation Rules、Transformation Rules、Scripts 或 E-Doc 等链接。 | **Layouts**、**Fields**、**Tables**、**Model Training** 和 **Document Sub Types** 始终显示。Validation Rules、Transformation Rules、Scripts、E-Doc 和 Logs 仅在该类型或组织启用了相应功能时才会出现。自定义验证规则按文档类型在设置齿轮下启用。参见[文档类型](README.md)。 |
| 字段未被提取或提取错误。 | 在 **Fields** 中检查该字段（分组、技术名称、OCR 和 Match Score 阈值）。如果该字段在示例文档上被错误捕获，原因在于字段设置或已训练的模型，而不是布局。参见[字段](fields/README.md)和[模型训练](model-training/README.md)。 |
| 验证界面上缺少某个字段或列。 | 检查该字段是否已放置在布局中（Layout Builder，**Fields** 选项卡，筛选 **Unused**），并且未被设置为 Hidden。参见[布局管理器故障排查](layout-manager/troubleshooting.md)。 |
| 新增或更改的表格列未出现在已有文档上。 | 列的更改仅适用于更改之后上传或重新启动的文档。请重新启动该文档。参见[表格列](table-columns/README.md)。 |
| 文档被验证拦截，或内置的金额检查消失。 | 只要某个类型启用了自定义验证规则，内置的金额检查就会被您的规则取代。请重新创建您所依赖的检查，或查看规则日志。参见[自定义验证规则](custom-validation-rules.md)。 |
| 提取后的值有误。 | 转换规则在提取之后、验证之前修正值。请检查规则顺序和规则日志。参见[转换规则](transformation-rules/README.md)。 |
| 列表中出现了测试类型。 | 创建对话框中的 **Next** 会立即保存新类型。请避免在生产组织中使用测试名称；自定义类型可通过其卡片上的垃圾桶图标删除（其字段、分组、表格和规则会一并删除，已有文档不受影响），默认类型无法删除。参见[添加/编辑文档类型](adding-editing-document-types.md)。 |
