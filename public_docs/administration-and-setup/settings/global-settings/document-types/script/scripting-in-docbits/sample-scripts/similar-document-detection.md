# 相似文档检测（向量搜索）

{% hint style="info" %}
**前提条件：**必须为您的组织启用全文搜索（偏好设置 `OPENSEARCH_ENABLED`）；请参阅[全文搜索与向量搜索函数](../fulltext-search-functions.md)。
{% endhint %}

## 此脚本的作用

查找内容与当前文档几乎相同的文档，并在发票编号上显示**提示**。该提示帮助人员判断该文档是否是已处理过的发票的重发副本。

{% hint style="warning" %}
**为什么这只是提示：**同一供应商的发票通常使用相同的版式和相近的措辞，因此即使是不同的发票也可能非常相似。因此，仅凭高相似度并不能证明存在重复或欺诈。请使用较高的阈值（例如 98% 或以上），并在审核步骤中由人员决定。如需精确的重复检查，请使用[重复发票检测](duplicate-invoice-detection.md)。
{% endhint %}

## 触发器

文档类型 **INVOICE** 上的 `AFTER_FORMATTING`。触发方式在创建脚本时选择；请参阅[示例脚本](README.md#triggers)。

## 完整脚本

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## 分步说明

1. 从 `document_json` **获取当前文档 ID**。
2. 用 `vector_search()` **查找相似文档**，它返回最接近的 5 份文档。
3. **应用较高的阈值**：只有相似度达到 98% 或以上的文档才会触发提示。
4. 在发票编号上**显示提示**，并附上相似文档的名称，以便审核人员打开并比较。

## 向量搜索的工作原理

文档被编入索引时，其文本会被转换为一个数字指纹。`vector_search()` 返回指纹最接近的文档，也就是内容相似的文档，即使具体用词不同。相似度以百分比显示。

## 使用的函数

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — 查找语义相似的文档
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — 显示验证消息
