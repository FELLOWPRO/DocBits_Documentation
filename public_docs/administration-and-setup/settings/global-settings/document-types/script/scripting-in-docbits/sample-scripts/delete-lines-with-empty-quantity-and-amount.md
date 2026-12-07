# 删除空行并检查净额

## 此脚本的作用是什么？

针对带有行项目表格的发票，一个脚本完成两个步骤：

1. **删除空行。**数量和行金额均为空或为零的行会被标记为已删除。这类行通常是页脚或被误读为表格行的空白行，否则它们会被导出。
2. **检查合计。**将各行金额相加，并与文档的净额进行比较。如果两者相差超过 0.05，则将净额标记为无效，以便由人员检查。

## 使用前须知

* 表格 `INVOICE_TABLE`、列 `TOTAL_AMOUNT` 和 `QUANTITY` 以及字段 `net_amount` 只是示例；请使用您的文档类型的名称。
* 该脚本用 `is_deleted` 标记行；它不使用 `remove_rows_from_table()`。在依赖它之前，请先在示例文档上测试，并在验证界面上检查行项目。如果要按位置删除行，请参阅[表格函数](../table-functions.md#remove\_rows\_from\_table)。
* 容差 0.05 只是示例。[表格金额总和验证](table-sum-validation.md)使用 0.01；请为您的所有脚本选择同一个值。

## 触发条件

文档类型为 **INVOICE** 时触发 `AFTER_FORMATTING`。触发方式在创建脚本时选择；请参阅[示例脚本](README.md#triggers)。

## 完整脚本

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Step 1: mark lines with empty quantity and amount as deleted
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # leave lines with non-numeric values untouched

    # Step 2: compare the sum of the remaining lines with the net amount
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## 分步说明

1. **读取表格** `INVOICE_TABLE`。如果文档没有这样的表格，则什么都不会发生。
2. **标记空行**：当数量和行金额均为零或为空时，该行被标记为已删除。
3. **将其余各行相加**（已删除的行会被跳过）。
4. **将总和与净额进行比较**。如果差额超过 0.05，则净额会被标记为无效，代码为 `AMOUNTS_MISMATCH`，消息为“Invoice total mismatches lines total”。

这有助于为要求精确金额的 ERP 系统保持数据一致。

## 使用的函数

- [get\_column\_value()](../table-functions.md#get\_column\_value) — 从行中读取列值
- [get\_field\_value()](../field-functions.md#get\_field\_value) — 读取净额
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — 显示验证消息
