# 计算费用总额

## 此脚本的作用是什么？

将附加费用（此处为运费和包装费）相加，并将总和写入字段 `total_charges`。当您的文档将费用放在不同的字段中，而导出需要一个总额时，请使用它。

## 使用前须知

字段名 `additional_amount_2`（运费）和 `additional_amount`（包装费）以及目标字段 `total_charges` 只是示例。请将它们替换为您的文档类型的字段。

## 触发条件

文档类型为 **INVOICE** 时触发 `AFTER_FORMATTING`。触发方式在创建脚本时选择；请参阅[示例脚本](README.md#triggers)。

## 完整脚本

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignore values that are not plain numbers

# set_field_value creates the field if it does not exist
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## 分步说明

1. 用 `get_field_value()` **读取运费和包装费金额**。
2. **累加为数字的值**。空字段按 0 计算，不是纯数字的值会被跳过，而不会使脚本中断。
3. 将**总和**保留两位小数写入 `total_charges`。如果该字段不存在，会自动创建。

## 使用的函数

- [get\_field\_value()](../field-functions.md#get\_field\_value) — 读取字段值
- [set\_field\_value()](../field-functions.md#set\_field\_value) — 写入字段值，必要时创建该字段
