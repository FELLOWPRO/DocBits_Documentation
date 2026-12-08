# 测试模型

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-zh-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-zh-light-20261029.png" alt="测试示意图：上传一份独立的测试文档并读取结果"></picture><figcaption><p>使用独立测试单据评估模型</p></figcaption></figure>

**Test classification** 检查 DocBits 为文档分配了哪种文档类型和来源。每次训练之后使用它，查看模型是否正确识别您的文档。

请使用**未**用于训练的文档进行测试，否则结果无法说明新文档的情况。

## 运行测试

1. 打开 **Settings → Document Processing → Document Types**，在要测试的文档类型的卡片上选择 **Model Training**。
2. 点击 **Test classification**。
3. 将一份 PDF 拖入对话框，或使用上传字段选择它。
4. 等待结果。

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-zh.png" alt="测试分类对话框，显示上传的文件 invoice-demo.pdf 以及结果：状态 Success，文档类型 INVOICE 及其得分，文档区域设置 de_DE 及其得分"><figcaption><p>成功的测试会显示状态、文档类型和来源及其得分。</p></figcaption></figure>

## 读取结果

| 结果 | 含义 |
| --- | --- |
| **Status** | 如果找到的文档类型与您所测试的文档类型相同，则为 **Success**，否则为 **Failed**。 |
| **Doc Type** 和 **Doc Type Score** | DocBits 找到的文档类型及其置信度（百分比）。仅在 **Success** 时显示。 |
| **Doc Locale** 和 **Doc Locale Score** | DocBits 找到的来源（国家或语言）及其置信度（百分比）。仅在 **Success** 时显示。 |

对于 **Failed**，DocBits 只显示徽章，不显示找到了哪种文档类型，也不显示任何分数。测试使用的是您组织当前的分类，包括其分类规则，而不仅是训练过的模型。

<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-zh.png" alt="测试分类对话框，显示上传的文件 recipe-demo.pdf，状态旁仅有红色的 Failed 徽章，没有文档类型或得分"><figcaption><p>失败的测试只显示 <strong>Failed</strong> 徽章。</p></figcaption></figure>

一次成功的测试并不能保证之后每份文档都有相同的结果。请测试多份文档，包括不同的供应商和布局，并记下哪些失败。

## 测试失败时

请导入更多、更多样的失败文档类型的示例，重新训练，并用相同的文档重复测试。请参阅[最佳实践](best-practices.md)。
