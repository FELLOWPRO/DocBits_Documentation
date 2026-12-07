# 管理训练数据

[模型训练](README.md)页面上的训练列表按文件名显示为该文档类型导入的示例文档。DocBits 从已处理文档中自动收集的训练示例不在此处列出；它们只会计入 **Exported** 和 **Company Σ**。您可以添加文档，也可以再次将其移除。

## 添加文档

使用 **Import** 添加 PDF 文档，请参阅[导入用于模型训练的示例文档](import-data-model-training.md)。已在列表中的文档不能重复添加。

## 移除文档

1. 打开 **Settings → Document Processing → Document Types**，在文档类型的卡片上选择 **Model Training**。
2. 在该文档所在行中，打开 **Actions** 下的三点菜单并选择 **Delete**。

请移除不具代表性、属于其他文档类型或误导入的文档。**Delete** 立即生效，不要求确认，也无法撤销。

无法编辑训练文档、其标签或元数据。若要更正某个样本，请删除它并导入更正后的文件。

## 更改之后

请再次点击 **Train model**，使模型使用更改后的列表，然后用 [Test classification](testing-the-model.md) 检查结果。
