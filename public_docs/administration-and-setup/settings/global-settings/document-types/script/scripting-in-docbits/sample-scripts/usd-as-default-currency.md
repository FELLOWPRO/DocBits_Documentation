---
description: 将 USD 设为默认币种，并检查该币种是否为可接受代码之一的脚本
---

# 将 USD 设为默认币种

## 此脚本的作用是什么？

将空的币种字段填为 `USD`，将美元的两种常见长写法转换为代码 `USD`，并且如果最终的值不是可接受的币种代码之一，则将该字段标记为无效。它只更改文档的 `currency` 字段；不会转换任何金额。

## 使用前须知

列表中的可接受代码（`USD`、`EUR`、`GBP`、`CAD`、`AUD`、`CHF`）只是示例。请将它们替换为您实际处理的币种。

## 触发条件

文档类型为 **INVOICE** 时触发 `AFTER_FORMATTING`。触发方式在创建脚本时选择；请参阅[示例脚本](README.md#triggers)。

## 完整脚本

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalize
if not currency:
    currency = "USD"                       # default for an empty field
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Check against the accepted codes
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## 分步说明

1. **读取**文档的**币种**。
2. **规范化**：空值变为 `USD`，写法“USD US Dollar”和“U.S. Dollars”变为 `USD`。
3. **写回该值**，并将其保存在变量 `currency` 中，这样下面的检查看到的是最终的值。
4. **对照**可接受币种列表**检查代码**，如果不在列表中，则显示验证消息。

## 使用的函数

- [get\_field\_value()](../field-functions.md#get\_field\_value) — 读取字段值
- [set\_field\_value()](../field-functions.md#set\_field\_value) — 写入字段值
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — 显示验证消息
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — 清除验证消息
