# 故障排除

字段的常见问题以及如何找到背后的设置。所有设置都在 **Field Settings** 页面上：**Settings → Document Processing → Document Types**，然后点击文档类型卡片上的 **Fields**。

| 症状 | 检查什么 |
| --- | --- |
| 提取后某个字段仍为空 | 在字段行中检查 **Use AI**。**No** 表示 AI 提取不会填充该字段；**Default** 保持字段的内置行为。 |
| 文档无法通过验证，并且某个字段被标记为必填 | 该字段为 **Required** 且没有值。请填写该字段；如果该值并非总是存在，请在该文档类型中关闭 **Required**。 |
| 某个字段显示“requires validation” | 该字段的 **Force Validation** 已开启。用户必须在验证界面中确认该值。只有当该值不需要人工检查时才将其关闭。 |
| 某个字段显示低置信度或低匹配分数消息 | 识别置信度低于 **OCR** 阈值，或匹配分数低于该字段（或顶部默认滑块）的 **Match Score** 阈值。请检查该值；仅当这些警告没有帮助时才降低阈值。 |
| 某个字段无法编辑 | 该字段的 **Read Only** 已开启。 |
| 某个字段未显示 | 该字段的 **Hidden** 已开启。开启 Hidden 也会关闭 Required 和 Force Validation。 |
| 更改没有效果 | 未点击 **Save Settings**，或者您更改的是另一个文档类型。设置按文档类型保存。 |
| 许多字段同时发生了变化 | 列标题中的复选框会一次性为文档类型的每个字段开启或关闭该列。请在保存前检查各行；或者请注意 **Restore defaults** 会立即重置文档类型的所有字段设置，没有确认提示。OCR 和 Match Score 滑块会覆盖每一行的值。 |

各列的含义请参阅[字段](README.md)和[设置验证和匹配分数](setting-validation-and-match-score.md)。
