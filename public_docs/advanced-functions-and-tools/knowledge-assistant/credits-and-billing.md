# 积分与计费

将文档导入知识库时，Company Brain 会使用积分。本页说明积分如何计算。

## 计算什么

每个导入的文档按页数使用积分：

* **1 页 = 1.00 积分。**
* 一个文档至少使用 1 积分，即使它的页数更少，或 DocBits 无法读取页数。
* DocBits 从文档中获取页数。如果文档没有页数信息，则使用经过文字识别的页数，否则按 1 页计算。
* 每个导入的文档只计算一次。对同一次导入的重复上报会被忽略。

如果文档需要文字识别（扫描件或照片），该次导入会记入单独的使用方式 **RAG import with OCR**。目前两种方式的计算相同，每页 1.00 积分。

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## 这里不计算什么

本页涵盖文档的导入。在聊天中提问、运行智能体或自动化不属于此处的计算。 <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## 子组织

导入会记在组织名下；如果知识库属于某个子组织，也会记在该子组织名下。

## 示例

一个知识库收到一份 12 页的合同（数字版 PDF）、一封 3 页的扫描信件和一张 1 页的送货单照片。

| 文档 | 页数 | 方式 | 积分 |
| --- | --- | --- | --- |
| 合同 | 12 | Import | 12.00 |
| 扫描信件 | 3 | Import with OCR | 3.00 |
| 照片 | 1 | Import with OCR | 1.00 |

这三次导入共使用 16.00 积分。

## 降低消耗

* 只上传属于该知识库的文档。如果知识库描述中写明了哪些内容不属于这里，会对同事有帮助。
* 重复上传的文档会被拒绝，不会再次使用积分。
* 知识图谱和其他可选功能在读取文档时会额外调用模型。请参阅[知识图谱](knowledge-graph.md)。

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
