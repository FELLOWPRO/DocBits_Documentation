# 格式化与合并字段

两个简短示例，用于处理必须遵循固定格式的字段值。两者都使用触发方式 `AFTER_FORMATTING`；该触发方式在何处选择，请参阅[示例脚本](README.md#triggers)。字段名只是示例；请替换为您的文档类型的字段。

## 用前导零补齐参考编号

**用途：**一些外部系统或机构要求参考编号具有固定长度，例如 10 个字符。该脚本会在较短的编号左侧补零，例如 `12345` 变为 `0000012345`。它适用于带有 `reference_number` 字段的文档类型，例如出口证书。

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Pad to a minimum length of 10 characters
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

空字段保持不变。使用该脚本之前，请与接收系统确认所需的长度。

## 构建扩展发票编号

**用途：**将发票号码和采购订单号合并为一个标识符，例如 `INV-1001-PO-77`，以便更容易追溯文档。结果写入字段 `invoice_extended_number`，如果该字段不存在则创建它。

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Join the parts that are present, separated by a hyphen
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

如果缺少某一部分，则只使用可用的部分。如果两者都缺少，则不更改该字段。

## 使用的函数

- [get\_field\_value()](../field-functions.md#get\_field\_value) — 读取字段值
- [set\_field\_value()](../field-functions.md#set\_field\_value) — 写入字段值，必要时创建该字段
