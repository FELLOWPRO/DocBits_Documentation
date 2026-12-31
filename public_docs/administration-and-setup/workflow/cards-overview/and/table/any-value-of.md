# 任意值

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_table_column_regex_any_v1-zh-cn.png" alt="任意值, 版本 1" width="634"><figcaption><p>版本 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_table_column_regex_any_v2-zh-cn.png" alt="任意值, 版本 2" width="428"><figcaption><p>版本 2</p></figcaption></figure>

## **用途：**

此 DocBits 卡片用于验证表格中特定列的任意值是否与给定的正则表达式模式匹配。只要该列中有一个条目匹配此模式，工作流就会继续执行，因此非常适合通过单个匹配项触发流程后续步骤的场景。

## **功能：**

* **正则表达式模式验证：**此卡片会检查表格指定列中的任意值是否与给定的正则表达式模式匹配。如果该列中至少有一个条目满足条件，卡片就会触发并允许工作流继续执行。
* **运算符：**用户可以定义列并指定正则表达式模式。可用条件为：
  * **匹配正则表达式模式：**验证指定列中至少有一个值与正则表达式模式匹配。
* **表格和列选择：**用户可以指定要检查正则表达式模式匹配情况的表格和列。

## **用法：**

当表格中的数据需要进行特定匹配时，此卡片尤其有用，例如验证电子邮件地址、发票编号或产品 ID。它能确保只要有任意相关条目与定义的模式匹配，工作流就会继续执行，而无需检查每个条目。

## **示例场景：**

* 用户将此卡片设置为检查“Customers”表格中“Email Address”列的条目，并使用用于匹配有效电子邮件格式的正则表达式模式。如果该列中至少有一个电子邮件地址与此模式匹配，卡片就会触发工作流的下一步，确保系统处理有效条目。

通过使用“Any Value of”卡片，组织可以根据动态的模式验证自动执行工作流，从而简化流程，并确保只有相关条目才能触发后续操作。

**相关指南** · [P1：计算表格列并检查正则依赖](../../../workflow-learning-path/table-calculations.md) · [选择 Field is、Docfield is 或 Compare two Fields](../../../workflow-learning-path/field-conditions.md)
