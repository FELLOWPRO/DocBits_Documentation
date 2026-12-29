# 供应商常规设置

<figure><img src="../../../.gitbook/assets/prior-t012-zh.png" alt="供应商门户的常规设置。"><figcaption><p>供应商常规设置页面。从上到下依次为：General（附加邀请字段、Status、Vendor ID Grouping）、Upload Logo、Policy and Privacy Statement 和 Supplier Registration Reference Documents。</p></figcaption></figure>

### 概览

**Supplier General Settings**页面用于配置供应商门户对您的供应商的外观和行为。请从 **Settings → Supplier Settings → Supplier General Settings** 打开。该页面对管理员可用。它包含六个部分：

* **General** — 三个用于塑造供应商入驻工作流的模块：
  * **Supplier Portal Additional Invitation Fields**：为供应商注册表单添加额外字段。
  * **Status**：定义供应商可以经历的工作流状态，以及谁可以批准每个状态。
  * **Vendor ID Grouping**：将多个供应商 ID 分组，使其被视为同一个供应商。
* **Upload Logo** — 显示在供应商门户和邀请电子邮件中的公司徽标。
* **Policy and Privacy Statement** — 您的供应商门户的政策和隐私声明，以 PDF 形式显示。
* **Supplier Registration Reference Documents** — 供应商在注册期间可以查看的参考文档。

只有在启用了 **Supplier Portal** 模块后，这些部分才有意义；有关如何启用它，请参阅[供应商门户](../../setup/supplier-portal/README.md)。

### Supplier Portal Additional Invitation Fields

默认情况下，供应商使用供应商布局的标准字段进行注册。通过此部分，您可以在注册期间另外向供应商索取来自供应商主数据的字段（例如 **VAT ID**、**Website**、**IBAN** 或 **Contact Person**）。

1. 打开 **Supplier Portal Additional Invitation Fields** 开关。
2. 在出现的 **Fields** 下拉列表中选择一个或多个字段。列表包含为供应商主数据类型定义的字段；如果为空，说明您的组织尚未设置供应商主数据字段。
3. 所选内容会自动保存。受邀的供应商现在会在注册表单中看到所选字段。

### Status

**Status** 部分定义供应商注册所经过的工作流。左侧面板按顺序列出所有状态；右侧面板配置您选择的状态。有关激活、邀请、注册和审批状态之间的区别，请参阅[供应商门户 — 了解访问权限和状态](../../setup/supplier-portal/README.md#understand-access-and-status)。

* **Reorder statuses**：拖动状态左侧的手柄。新的顺序会自动保存。
* **Select a status**：点击列表中的状态，将其加载到 **Configure Status** 面板中。内置状态是锁定的：其名称和审批设置无法更改，也无法删除。
* **Status Name**：输入名称可创建新的自定义状态（未选择任何状态时），或重命名所选的自定义状态。
* **Approval Status**：如果供应商只有在获得明确批准后才能离开此状态，请打开 **Mark this as a status that requires approval**。该状态随后会在列表中带有 *Approval* 徽章。
* **Who Can Approve**：一旦某个状态需要审批，请选择哪些角色可以批准它 — **Admin User**、**Referrer**（邀请该供应商的用户）、**Assignee**，以及任意数量的 **User Groups**。
* **Save Changes** 保存所选状态；**Reset** 清空表单。
* **Delete a custom status**：点击其旁边的垃圾桶图标并确认。内置状态无法删除。

### Vendor ID Grouping

当同一个供应商在您的系统中以多个供应商 ID 出现时（例如合并之后或跨工厂），请使用 **Vendor ID Grouping**。同一组中的所有 ID 在供应商门户中被视为一个供应商。

1. 在输入字段中输入以逗号分隔的供应商 ID（例如 `1001, 1002`）。
2. 点击 **Create new group**。每个组至少需要两个 ID；否则会显示警告，并且不会创建组。
3. 每个组显示为一行 ID 标签，标记为 **GROUP 1**、**GROUP 2**，依此类推。更改会自动保存。
4. **Edit a group**：点击其所在行，调整以逗号分隔的列表，然后点击 **Save**（或点击 **Cancel** 放弃）。
5. **Delete a group**：点击该行末尾的垃圾桶图标。

### Upload Logo

徽标在供应商门户和邀请电子邮件中标识您的公司，使供应商认出该门户属于您。

1. 在 **Upload Logo** 部分，选择文件字段并从您的计算机中选择一个图像文件。
2. 图像的预览会显示在该字段旁边。
3. 选择 **Save** 应用徽标。如果在未选择图像的情况下选择 **Save**，DocBits 会要求您先上传图像。

请使用背景透明或为白色、缩小后仍清晰可读的图像，并在保存后在供应商门户中检查效果。页面没有说明所需的图像尺寸或文件大小；如果徽标被拒绝或显示异常，请尝试使用 PNG 或 JPEG 等常见图像格式的较小文件。

### Policy and Privacy Statement

此部分显示属于您的供应商门户的政策和隐私声明，以便供应商了解其数据如何被处理。该文档以 PDF 预览形式显示。如果尚未上传任何声明，该部分会说明这一点。

1. 在 **Policy and Privacy Statement** 部分上传文档。
2. 检查显示的预览。

上传之前，请让您的法务部门审核该文档，并在政策变更时保持其为最新。

### Supplier Registration Reference Documents

此部分存放在注册期间为供应商提供支持的文档 — 例如增值税登记表或营业执照模板。上传的文档列在表格中，包含 **Name** 和 **File Type** 两列。

* **Upload**：点击 **Upload**，然后选择文件。上传完成后，它会出现在表格中。
* **Preview**：点击文档名称旁边的眼睛图标，在预览窗口中打开该文档。
* **Copy link**：使用 **Actions** 列中的复制操作将文档链接复制到剪贴板，例如将其添加到您自己的说明中。
* **Delete**：使用 **Actions** 列中的删除操作并确认提示。
