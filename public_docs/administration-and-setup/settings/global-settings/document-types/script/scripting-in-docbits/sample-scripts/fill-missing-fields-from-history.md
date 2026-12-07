# 从文档历史记录填充缺失字段

{% hint style="info" %}
**前提条件：**必须为您的组织启用全文搜索（偏好设置 `OPENSEARCH_ENABLED`）；请参阅[全文搜索与向量搜索函数](../fulltext-search-functions.md)。
{% endhint %}

## 此脚本的作用

当文档有采购订单编号但没有供应商名称时，脚本会在归档中搜索提到相同采购订单编号的更早的发票，并填入在那里找到的供应商名称。这可以省去手动输入，但该值来自另一份文档，因此必须经过检查。

{% hint style="warning" %}
**只填充不重要的字段，并且绝不填充金额。**归档搜索会找到任何包含该采购订单编号的文档，不一定是同一供应商或同一次交货的文档。只复制供应商名称或付款条件等描述性的值，并由人员确认。不要从另一份文档复制金额（例如 `total_amount`）：错误的金额会被带入导出。
{% endhint %}

## 触发条件

文档类型 **INVOICE** 上的 `AFTER_FORMATTING`。触发方式在创建脚本时选择；请参阅[示例脚本](README.md#triggers)。

## 完整脚本

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Search archive for documents with this PO number
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## 分步说明

1. 从当前文档中**读取采购订单编号和供应商**。
2. **检查条件**：仅当存在采购订单编号但缺少供应商时继续。
3. **搜索归档**，查找包含该采购订单编号的其他发票，并排除当前文档。
4. 从第一个带有供应商名称的匹配项中**复制供应商名称**，并标记该字段，让审核人员确认这一建议。

## 使用的函数

- [get\_field\_value()](../field-functions.md#get\_field\_value) — 读取字段值
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — 搜索所有文档中的 OCR 文本
- [set\_field\_value()](../field-functions.md#set\_field\_value) — 写入字段值
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — 显示验证消息
