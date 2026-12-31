# 智能搜索排序

智能搜索排序会把您真正要找的文档排在仪表板搜索结果的最前面。关键词搜索会找到所有包含该词的文档；智能搜索排序多做一步：AI 阅读最佳匹配结果，把真正与您的搜索相关的文档移到最前。精确匹配——发票号、订单号、供应商名称——始终排在最前面。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/features/smart-search-ranking/preview/zh.mp4" %}
仪表板中的智能搜索排序（中文解说）. [带字幕的播放器](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/features/smart-search-ranking/preview/zh.html) · [文字稿](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/features/smart-search-ranking/preview/zh.txt)
{% endembed %}

## 有什么变化

| | 关键词顺序 | 启用智能搜索排序 |
| --- | --- | --- |
| 找到哪些文档 | 相同 | 相同 |
| 结果的顺序 | 按关键词匹配 | 与您的搜索相关的文档排在最前 |
| 精确匹配（发票号、订单号、供应商） | 最前 | 最前 |
| 按列排序、`ocr:` 和字段搜索 | 不变 | 不变——它们保持各自的顺序 |

## 示例

十一张测试发票都包含 *screw* 这个词：螺丝、一套螺丝刀、一台螺丝压缩机的检修服务、螺旋盖瓶、罗汉松盆栽、螺旋装订夹、一款“screwdriver”鸡尾酒、一个玩具工具箱。

* 搜索 **screw**。按关键词顺序，螺丝刀套装是第一条结果，而不锈钢螺丝的发票排第五。启用智能搜索排序后，螺丝排在最前，螺丝组合套装上移；螺丝刀套装降到第七。
* 搜索 **screwdriver**。螺丝刀套装在关键词顺序中排第一，启用智能搜索排序后仍排第一——这一次它正是您想要的东西。专业螺丝刀上移；鸡尾酒和玩具下移。

## 适用范围

* 仪表板的[快速搜索](quick-search.md)中的普通文本搜索（不包括 `field:` 字段芯片）。
* 只重新排列结果列表的前部；更靠后时，较长的结果列表保持关键词顺序。
* 如果排序服务未在时限内响应，搜索会显示正常的关键词顺序。不会隐藏任何内容，也不会删除任何结果。

## 如何开启

智能搜索排序由 DocBits 按组织开启。请联系您的 DocBits 联系人开启。开启后一分钟内对组织内所有用户生效，搜索方式不会有任何变化。
