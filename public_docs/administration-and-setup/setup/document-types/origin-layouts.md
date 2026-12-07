# 原属地布局

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits 原属地设置说明：日期和数字格式的国家标准
{% endembed %}

DocBits 擅长根据文档的地理来源调整文档布局，同时根据用户的浏览器设置统一货币格式等元素。下面介绍如何使用 Layout Builder（布局构建器）为美国和德国等不同来源自定义布局。

{% hint style="info" %}
本页介绍基于来源的构建器。它用于 **Manage Layouts** 已关闭的文档类型：文档类型卡片上的 **Layouts** 链接会打开 **Layouts & Selection Rules**，布局在此构建器中打开，左上角有一个来源选择器。如果 **Manage Layouts** 已开启，则由选择规则选择布局，来源只是众多条件之一；参见[布局选择规则](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md)。
{% endhint %}

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-zh.png" alt="带中文控件的布局构建器。"><figcaption><p>带中文控件的布局构建器。</p></figcaption></figure>

## **了解基于原属地的自定义**

* 货币和格式统一：无论原始文档使用何种货币或格式，DocBits 都会在服务器上按照用户的浏览器设置，将这些元素转换为统一的 ISO 格式。
* 地理布局自定义：系统支持根据文档的地理来源自定义文档布局。这意味着您可以为来自不同国家/地区的文档定义特定字段和格式。

## **示例：美国与德国的布局**

* 美国布局：对于美国发票，您可以添加城市税字段，以符合美国常见的税制结构。
* 德国布局：相比之下，德国发票布局可能不包含城市税字段，因为这不是德国的标准收费项目。

## **使用 Layout Builder（布局构建器）**

* 选择原属地布局：在 Layout Builder（布局构建器）中，使用左上角的选择器选择来源。这会加载该来源的布局；如果尚无布局，DocBits 会创建一个。如果存在未保存的更改，DocBits 会先询问。
* 自定义字段：通过添加或移除字段来调整布局。例如，在美国布局中添加“City Tax”（城市税）。
* 应用并测试：完成自定义后，将布局应用于文档并进行测试，确保准确无误。

<figure><img src="../../../.gitbook/assets/origin_layout_2.svg" alt=""><figcaption></figcaption></figure>

## **有效自定义的提示**

* 了解地区差异：熟悉不同地区在税务和格式方面的细微差异。
* 定期更新：定期更新布局，以反映地区法规的变化。
* 用户反馈：利用不同地区用户的反馈，进一步完善布局。

## 将默认布局应用于多个原属地

如果要将默认布局应用于多个原属地，请选择构建器页眉中的 **Apply Default layout to Origins** 图标。

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-zh.png" alt="选择来源；已配置的来源名称保持不变。"><figcaption><p>选择来源；已配置的来源名称保持不变。</p></figcaption></figure>

此时会出现一个弹出窗口，您可以选择要应用默认布局的原属地。您可以使用 **全选**（全选）或 **取消全选**（取消全选）快速管理所选项。弹出窗口会显示当前选中的原属地数量。

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-zh.png" alt="将默认布局应用到来源的窗口。"><figcaption><p>将默认布局应用到来源的窗口。</p></figcaption></figure>

完成选择后，点击 **应用于所选来源**。成功消息会确认原属地已更新。
