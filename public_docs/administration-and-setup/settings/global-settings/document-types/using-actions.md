# 使用操作

子类型的 **Actions** 菜单还提供 **Copy** 和 **Delete**。请从 **Settings → Document Processing → Document Types → Document Sub Types** 中子类型所在的行打开该菜单。其余条目（**Fields**、**Layout Builder**、**Scripts**）在[配置子类型](configure-subtypes.md)中说明。

## 复制子类型

当新的子类型应以现有子类型为起点时，请使用 **Copy**，例如与现有变体仅有细微差别的第二个供应商变体。

1. 在子类型所在的行中，打开 **Actions** 并选择 **Copy**。
2. 在 **Clone Sub Document Type** 对话框中，保留建议的名称（以 `_copy` 结尾）或输入更清晰的名称。
3. 选择 **Save** 创建副本，或选择 **Cancel** 退出而不创建。

副本将沿用原子类型的字段、字段设置和布局。脚本**不会**被复制；请在 **Scripts** 下重新为副本附加脚本。副本的标题最初与其名称相同，如需不同的显示名称，请在 **Edit** 中修改。对副本的更改不会影响原子类型。

## 删除子类型

1. 在子类型所在的行中，打开 **Actions** 并选择 **Delete**。
2. 对消息 **Are you sure?** 选择 **Delete** 进行确认。

{% hint style="warning" %}
删除仅会移除子类型本身；其父文档类型及其文档不会被删除。仅在不再需要某个子类型时才删除它，并事先检查是否仍有文档或供应商在使用它。界面中没有撤销功能；如果您只是想尝试，请使用 **Copy** 并在副本上操作。
{% endhint %}
