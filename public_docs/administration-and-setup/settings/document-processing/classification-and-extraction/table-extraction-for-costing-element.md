# 成本要素表格提取

成本要素是以发票表格行表示的费用或其他金额。如果启用了此功能且文档包含已提取的行，DocBits 可以根据组织配置的成本要素对这些行进行分类。审核人员可以在文档表格中更正某一行的分类。

## 启用该设置

1. 打开 **Settings → Document Types**，并选择 **Document Types** 条目下方的 **Classification and Extraction**。
2. 停留在 **General**，并展开 **Extraction**。
3. 在表格提取所需字段下方找到 **Table extraction for costing element**。管理员可以为组织启用此开关。

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p><strong>Table extraction for costing element</strong> 开关位于 <strong>Use Structured Extraction (AI)</strong> 和 <strong>Auto extract tax code</strong> 之间。在编写本指南所用的组织中，该开关处于关闭状态。</p></figcaption></figure>

{% hint style="info" %}
仅启用该开关不会创建成本要素或发票行。请先配置这些要素并导入所需数据。链接的[成本要素设置指南](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md)介绍了 M3 示例。其他提取控制项请参阅 [Classification and Extraction](README.md)。
{% endhint %}

## 审核或更正某一行

打开一个发票表格中包含已提取行的文档，并查看相关行旁的成本要素图标。选择该图标可打开可用的分类。选择正确的已配置成本要素；如果该行是普通项目，则选择 **Uncategorize**。然后在保存文档前审核生成的行和总计。

如果图标或某个分类缺失，请先确认文档包含已提取的行、该功能已启用，并且已为组织配置成本要素。
