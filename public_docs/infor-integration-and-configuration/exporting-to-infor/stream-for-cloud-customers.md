# 云客户的 Stream 配置

#### 在 DocBits 中启用 Stream 设置 <a href="#to-enable-stream-settings-in-docbits" id="to-enable-stream-settings-in-docbits"></a>

前往**设置 → 文档处理 → 模块 → Document Integration**，打开卡片 **BOD Connection Stream**（标有 “Cloud only feature”）。

<figure><img src="../../.gitbook/assets/image (317).png" alt="BOD Connection Stream 设置处于关闭状态，并带有 Cloud only feature 提示"><figcaption></figcaption></figure>

开启 **BOD Connection Stream** 会弹出确认对话框；确认后即可创建连接。随后 DocBits 会显示 **Stream Name**。该字段为只读；使用旁边的复制图标复制名称。接下来，请前往 Infor _→ OS → ION → Data Flows._，在这里创建一个使用该 Stream Name 的新数据流。它应该类似于以下示例：

<figure><img src="../../.gitbook/assets/image (319).png" alt="ION 数据流图：从 M3 步骤经 Clean Line Numbers 到 DocBits Sandbox 步骤"><figcaption></figcaption></figure>

**相关指南** · [导出至 Infor](README.md)
