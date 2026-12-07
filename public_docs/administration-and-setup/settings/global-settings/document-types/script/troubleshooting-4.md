# 故障排除

脚本未按预期工作的常见原因，以及需要检查的内容。编辑器显示脚本；脚本列表显示其触发方式、执行顺序、版本和状态（请参阅[启用和管理脚本](script-activation-and-management.md)）。

## 脚本根本没有运行

| 检查项 | 说明 |
| --- | --- |
| 脚本是否为 **Active**？ | 停用的脚本在文档处理期间不会运行。请检查脚本卡片上的开关。 |
| 活动的是否为正确的版本？ | 保存草稿并不会使其生效。在 **Version History** 中，标记为 **ACTIVE** 的版本才是运行的版本。 |
| 是否分配给了正确的文档类型？ | 脚本只对脚本中所选文档类型的文档运行。 |
| 触发方式是否正确？ | 触发方式为 `AFTER_FORMATTING` 的脚本每次处理运行一次，不会对用户之后的编辑作出反应；为此应使用 `ON_FIELD_CHANGE` 触发方式。请参阅[示例脚本](scripting-in-docbits/sample-scripts/README.md#triggers)。 |
| 是否有另一个脚本覆盖了结果？ | 触发方式相同的脚本按执行顺序运行，数字较大的脚本可能再次更改某个值。触发方式不同的脚本按处理步骤的顺序运行（例如 **After Extraction** 先于 **Before Validation**），与其数字无关；**All** 最后运行。请检查卡片上的触发方式和 **Execution order** 标签。 |

## 脚本运行了，但结果错误或缺失

| 现象 | 可能原因 | 处理方法 |
| --- | --- | --- |
| 字段保持为空或未更改 | 脚本中的字段名与您的文档类型的字段名不同 | 将名称与文档类型的字段列表进行比对。 |
| 计算时出现 `ValueError` | 值为空或不是纯数字，例如 `1.234,56` 或空字符串 | 如[示例](scripting-in-docbits/sample-scripts/README.md)所示，使用 `try` / `except ValueError` 转换并使用默认值。 |
| 找不到表格 | `tables_dict.get("...")` 中的表格名不是您的表格的名称 | 检查文档类型的表格名称。处理 `INVOICE_TABLE` 的脚本在其他表格中什么也找不到。 |
| 日期或金额的显示与预期不同 | 值会按文档的日期和金额格式进行格式化 | 使用会应用格式的 `set_date_value()` 和 `set_amount_value()`，请参阅[字段函数](scripting-in-docbits/field-functions.md)。 |
| 搜索函数引发 `Fulltext search license is missing` | 您的组织未启用全文搜索 | 请参阅[全文搜索与向量搜索函数](scripting-in-docbits/fulltext-search-functions.md)，或咨询您的 DocBits 联系人。 |

## 如何找出原因

1. 在测试组织中，用单个测试文档重现问题。
2. 让中间值可见：使用 `set_field_as_invalid()` 或 `set_field_as_valid()`，并附带包含该值的消息，例如 `f"net={net}"`。`print()` 的输出会进入服务器日志，而不是编辑器。之后请移除这类测试消息。
3. 暂时关闭该文档类型的其他脚本，或比较它们的执行顺序，以找出是哪个脚本更改了该值。
4. 在草稿中每次只更改一处，测试后，再将该草稿设为活动版本。
5. 如果您使用[脚本编辑器中的 AI 助手](script-ai-assistant.md)，请向它提供现象和一个示例值；在启用它的建议之前，请对照本页进行核对。

如果原因仍不清楚，请联系支持团队，并提供脚本名称、版本、文档类型、触发方式和一份示例文档。
