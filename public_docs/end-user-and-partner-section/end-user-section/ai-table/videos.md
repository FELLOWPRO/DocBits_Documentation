# 视频

[AI Table](README.md) · [表格的 Structured Output](structured-output.md)

## 视频系列

面向日常使用的短视频。按顺序观看，或直接跳到您需要的那一集。《纠正物料号的列映射》《折扣、税额和数量为零的行》《AI 已经能正确读取的内容》和《助手以及谁可以更改什么》提供中文解说，其余视频为英文。

### 纠正物料号的列映射 <a href="#id-2.-xiu-yi-lie-bing-jiao-hui-docbits" id="id-2.-xiu-yi-lie-bing-jiao-hui-docbits"></a>

四项净额合计 286 元，为什么四个物料号都错了？跟着示例发票，找出买方和供应商的编号分别在哪一列，再保存并重新打开发票，核对修改结果。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.mp4" %}

[在视频库中观看（中文解说和字幕，3 分 20 秒）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/9f4833067156978c/index.html?v=ai-table-part2) · [下载中文字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.vtt) · [打开视频文件](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.mp4)

* [0:00　金额正确，物料号却填错了列](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.mp4#t=0.0)
* [0:32　测试 AI 建议，核对实际改动](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.mp4#t=32.25)
* [1:31　应用更改前，先检查采购订单匹配](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.mp4#t=91.958)
* [2:04　恢复已删除的列，重新映射并核对结果](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part2/627f6702d400/zh.mp4#t=124.333)

### 三个典型问题 <a href="#id-3.-san-ge-dian-xing-wen-ti" id="id-3.-san-ge-dian-xing-wen-ti"></a>

十台电钻折后共计 1,020 美元，为什么表里只算出 867 美元？跟着三张美国发票，核对实际发货量，找出少算的 153 美元，再把运费、托盘费和材料附加费与商品金额分开核对。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.mp4" %}

[在视频库中观看（中文解说和字幕，2 分 52 秒）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/57228b0fd5c0d226/index.html?v=ai-table-part3) · [下载中文字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.vtt) · [打开视频文件](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.mp4)

* [0:00 · 核对发货量和计价单位](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.mp4#t=0.0)
* [0:55 · 避免重复扣除折扣](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.mp4#t=55.167)
* [1:59 · 区分商品和附加费用](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.mp4#t=119.917)
* [2:42 · 选择只更改当前发票或保存为训练](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part3/e5287195f70c/zh.mp4#t=162.375)

{% hint style="warning" %}
**折扣只能扣一次。** 每台电钻的标价是 120 美元，折扣为 15%，折后单价为 102 美元。以下两种填法任选一种。

* **单独记录折扣**。在**单价**栏填 120，在**折扣百分比**栏填 15。如果发票列出的是整行的折扣金额，请改用**折扣金额**栏。
* **使用折后单价**。在**单价**栏填 102，将折扣栏留空。如果再扣除 15%，十台电钻就只算了 867 美元，比发票上的金额少了 153 美元。
{% endhint %}

点击“试用此更改”，也要检查原本无需更改的列。如果折扣百分比正确，单价却消失了，请点击“丢弃”，在提示词中说明要保留标价，然后重新测试。

### 折扣、税额和数量为零的行 <a href="#id-4.-zhe-kou-shuiehe-shu-liang-wei-ling-de-xing" id="id-4.-zhe-kou-shuiehe-shu-liang-wei-ling-de-xing"></a>

发票总额分毫不差，明细表里却少了六个数。怎么找出来？先对照原件，区分折扣百分比、税额和税率。再查看预览，确认补齐两列时没有丢失订单号和单位。最后核对实际发货数量，看看为什么修正明细后还要检查发票抬头的净额。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.mp4" %}

[在视频库中观看（中文解说和字幕，3 分 41 秒）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/9212298dfe9841b6/index.html?v=ai-table-part4) · [下载中文字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.vtt) · [直接播放](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.mp4)

* [0:00 · 加拿大 · 补齐折扣百分比和税额](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.mp4#t=0.0)
* [1:25 · 英国 · 核对增值税率、订单号和单位](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.mp4#t=85.5)
* [2:21 · 美国 · 排除未发货的商品](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.mp4#t=141.417)
* [3:10 · 保存前核对净额，区分保存文档和保存训练](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part4/52bbc7420795/zh.mp4#t=190.875)

### AI 已经能正确读取的内容 <a href="#id-5.-ai-yi-jing-neng-zheng-que-du-qu-de-nei-rong" id="id-5.-ai-yi-jing-neng-zheng-que-du-qu-de-nei-rong"></a>

[▶ 中文](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part5/7a3d9618aed7/zh.mp4) · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part5/7a3d9618aed7/zh.vtt)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part5/7a3d9618aed7/zh.mp4" %}

五种 DocBits 无需任何帮助即可正确读取的非常规发票版式，以及首先该做什么。

### 助手以及谁可以更改什么 <a href="#id-6.-zhu-shou-yi-ji-shui-ke-yi-geng-gai-shen-me" id="id-6.-zhu-shou-yi-ji-shui-ke-yi-geng-gai-shen-me"></a>

发票上明明有四个产品编号，为什么助手还提示缺少供应商 ID？跟着示例回到原件，先分清要核对的是表格中的商品，还是发票上的供应商。再试着调整提取指令，看看什么时候只需修改当前文档，什么时候需要管理员审核。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.mp4" %}

[在视频库中观看（中文解说和字幕，2 分 12 秒）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/ec1a1a25588ca5e0/index.html?v=ai-table-part6) · [下载中文字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.vtt) · [直接播放](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.mp4)

* [0:00 · 为什么有四个产品编号，供应商 ID 却是空的？](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.mp4#t=0.0)
* [0:36 · 测试指令，区分应用到本文档和另存为训练](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.mp4#t=36.792)
* [1:08 · 提交字段建议，按提示审核和记录处理结果](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.mp4#t=68.542)
* [1:51 · 检查 AI 表格提取和结构化提取设置](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/ai-table-part6/122519aa7ec6/zh.mp4#t=111.417)

## 管理员视频：更改一列

**审核版本 2 · 英语 · 3 分 11 秒。** 该管理员视频可供审核；最终批准尚未完成。

*视频语言 · 英语*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/ai-table-change-column-review-preview-admin/v1/en.mp4" %}

修正 AI 表格的列映射，保存并重新打开发票，然后在新的发票上验证已保存的版式训练。影片还说明了为什么修正映射无法解决缺失的价格基础、折扣或其他校验警告。

[带英文字幕观看](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/ai-table-change-column-review-preview-admin/v1/en.html)。
