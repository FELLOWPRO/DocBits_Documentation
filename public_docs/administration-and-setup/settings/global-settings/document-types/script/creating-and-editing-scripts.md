# 创建和编辑脚本

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits 文档脚本说明：自动化文档工作流中的自定义逻辑
{% endembed %}

当您希望 DocBits 对某个文档类型的每份文档应用您自己的规则时，请创建脚本。脚本使用 Python 编写；编辑器没有语言选择。您需要 **Document Script** 模块（否则缺少 **Scripts** 链接）和管理员账户（否则编辑器会显示 **No access** 卡片）。本页说明编辑器，并给出第一个可运行的示例。脚本的启用与停用、版本和执行顺序请参阅[启用和管理脚本](script-activation-and-management.md)。

## 创建脚本

1. 打开 **设置 → 文档处理 → 文档类型**，在文档类型的卡片上选择 **Scripts**。
2. 点击 **New**。脚本编辑器随即打开。

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-37-zh.png" alt="新建脚本编辑器及其初始模板；所示版本将脚本名称标签误译为“姓名”。模板中的英文注释及虚构人物名保留原文，这与下方的独立 Python 示例不同。"><figcaption><p>新建脚本编辑器及其初始模板；所示版本将脚本名称标签误译为“姓名”。模板中的英文注释及虚构人物名保留原文。</p></figcaption></figure>

3. 填写编辑器顶部的字段：

| 字段 | 含义 |
| --- | --- |
| **Name** | 描述脚本用途的有意义名称。 |
| **Document Type** | 脚本适用的文档类型。 |
| **Sub Document Type** | 可选。将脚本限定于某个子文档类型。 |
| **Trigger On** | 脚本何时运行，例如 **After Extraction** 或 **Before Validation**。请参阅[脚本](README.md)中的列表。 |
| **Execution order** | 从 0 起的整数。在触发方式**相同**的脚本中，数字小的先运行；触发方式不同的脚本按处理步骤的顺序运行，**All** 最后运行。 |

4. 编写代码。每个脚本都会以 `document_data` 的形式接收文档；可用的函数请参阅 [DocBits 中的脚本编写](scripting-in-docbits/README.md)。新脚本以一个模板开始。编辑器的工具栏提供 **Format**、**Undo Unsaved Changes**、**Save**、AI 聊天（[脚本编辑器中的 AI 助手](script-ai-assistant.md)）和 **Show Version History**。
5. 点击 **Save**。

## 第一个示例

此脚本将货币符号和词语映射为 ISO 代码。将 **Trigger On** 设为 **After Extraction**，文档类型设为 **Invoice**。

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

更多示例请参阅[示例脚本](scripting-in-docbits/sample-scripts/README.md)。

## 依赖脚本之前

处于启用状态的脚本会在该文档类型的每份新文档上运行。保存后，请检查 **Active/Inactive** 状态，通过处理具有代表性的文档来测试脚本（编辑器没有 **Test** 按钮），并在结果正确之前保持其为停用状态。请参阅[测试脚本](testing-scripts.md)。

要更改已发布的脚本，请从其版本历史创建草稿；请参阅[启用和管理脚本](script-activation-and-management.md)。
