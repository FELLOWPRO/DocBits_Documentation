# 导入用于模型训练的示例文档

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-zh-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-zh-light-20261029.png" alt="导入步骤示意图：准备 PDF 文档、选择格式、导入到训练列表"></picture><figcaption><p>准备、导入并检查样本单据</p></figcaption></figure>

导入会将示例文档添加到文档类型的训练列表中。**Train model** 会同时使用已导入的示例和 DocBits 从您已处理文档中自动收集的训练示例。

## 准备文档

* 使用 PDF 文件。其他文件类型会被拒绝，并提示只能上传 PDF 文件。
* 选择能代表您所处理的布局、语言和供应商的文档。几种不同的示例比同一布局的许多副本更好。
* 删除重复项。已在列表中的文档会因“already uploaded”被拒绝。
* 将用于测试的文档与训练文档分开。请参阅[测试模型](testing-the-model.md)。

## 导入文档

1. 打开 **Settings → Document Processing → Document Types**，在文档类型的卡片上选择 **Model Training**。
2. 点击 **Import**。**Document Uploader** 对话框随即打开。
3. 选择与文件相符的 **Amount & Date Format**。它会作为示例的来源被保存，DocBits 据此学习您文档的来源。例如，`1.234,56` 和 `1,234.56` 使用不同的分隔符，而 `05/06/2026` 会按所选格式解读。
4. 将 PDF 文件拖入对话框，或使用上传字段选择它们。

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-zh.png" alt="从训练模型打开的文档上传器对话框，金额和日期格式字段中选择了 United States，以及将文件拖放到此处区域和上传字段；未选择文件"><figcaption><p>已选择格式的<strong>文档上传器</strong>对话框：先选择金额和日期格式，再选择文件。</p></figcaption></figure>

上传之后，文档会出现在训练列表中。如果上传被拒绝，消息会指明原因（文件类型错误或已上传）。

## 下一步

当列表中包含足够多样的文档时，请在[模型训练](README.md)页面上点击 **Train model**。对文档数量没有固定的最低要求。训练适用于整个组织，而不仅是该文档类型。
