# 自动提取税码

启用此设置后，DocBits 会在验证界面上自动填写税码字段，因此审核人员无需为每张发票手动选择。税码根据文档类型（Cost invoice 或 Order invoice）、发票上是否显示税额、税率，以及供应商所在国家/地区与贵公司所在国家/地区的比较得出。

## 前提条件

* 已为该文档类型设置了 **tax code 字段**。没有该字段，就没有可填写的内容。
* 您在 ERP 中的税码与下表中的税码一致。下表列出了自动逻辑所使用的税码；在依赖结果之前，请对照您自己的设置进行核对。

## 在哪里启用

1. 转到 **Settings → Document Processing → Classification and Extraction**（侧边栏分组 **Document Processing**）。
2. 在 **General** 选项卡上展开 **Extraction**，然后启用 **Auto extract tax code**。

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="分类与提取设置的 Extraction 区域，带有 Auto extract tax code 开关"><figcaption><p>Extraction 设置中的 <strong>Auto extract tax code</strong> 开关。</p></figcaption></figure>

## 税码如何确定

* **Cost invoice** 指没有 PO 编号的发票。**Order invoice** 指带有 PO 编号的发票。
* 供应商所在国家/地区取自税号的前两个字符，或取自供应商地址所在的国家/地区。
* “公司所在国家/地区”是贵公司自身所在的国家/地区；“欧盟国家/地区”和“非欧盟国家/地区”依据 ERP 国家/地区表判定。
* 文本值（“LD”、“ED”、“ID”、“IG”）与税率组合，税率按发票上最高的绝对金额取整。

| 发票类型 | 发票上有税额 | 供应商所在国家/地区 | 税码 | 文本值 |
| --- | --- | --- | --- | --- |
| Cost invoice | 是 | 公司所在国家/地区 | NAGDH | LD + % |
| Cost invoice | 否 | 公司所在国家/地区 | NAGD0 | LD + % |
| Cost invoice | 否 | 其他欧盟国家/地区 | EUDH | ED 0 % |
| Cost invoice | 否 | 非欧盟国家/地区 | IMGD | ID 0 % |
| Order invoice | 是 | 公司所在国家/地区 | NAHGH | IG + % |
| Order invoice | 否 | 公司所在国家/地区 | NAHG0 | IG + % |
| Order invoice | 是 | 其他欧盟国家/地区 | EUGH | ED 0 % |
| Order invoice | 是 | 非欧盟国家/地区 | IMHG | IG 0 % |

{% hint style="info" %}
以上是自动逻辑所使用的税码。是否可以按组织更改这些税码，此处不作说明；如果您的 ERP 使用不同的税码，请联系支持团队。
{% endhint %}

审核人员在批准文档之前，仍可在验证界面上更改税码。

**相关指南** · [分类与提取](README.md)
