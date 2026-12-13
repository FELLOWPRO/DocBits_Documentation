# Settings Assistant

**Settings Assistant** 是“设置”区域内的聊天面板。您用自然语言提问，它会读取您组织的配置、给出回答，并直接带您前往正确的设置。当您的设置中有某项功能停止工作时，它还可以向您发出警告，并在您确认后为您更改设置。它还能在 docs.docbits.com 上找到匹配的帮助页面。

当您知道自己想做**什么**（“停止按条形码拆分文档”）但不知道设置**在哪里**，或者想知道某件事**为什么**没有发生（“为什么 PO 匹配没有启用？”）时，它最有帮助。

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings.png" alt="设置中的公司信息页面（英文界面）：左侧为设置导航，中间为页面，右侧为 Settings Assistant 面板"><figcaption><p>公司信息页面上的 Settings Assistant：针对当前页面的问候语、三个示例问题和提问字段位于右侧面板中。</p></figcaption></figure>

可以提问的内容以及它可以更改的内容，请参阅 [Settings Assistant：聊天可以做什么](settings-assistant-chat.md)。

## 谁可以使用

* **组织管理员**为整个组织开启或关闭该助手。它**默认关闭**。
* 开启后，每位可以打开 **Settings** 的管理员都可以为自己显示或隐藏该面板。
* 更改（应用建议、关闭或删除导入连接、创建规则）仅限**组织管理员**。其他用户会看到消息 _Available to administrators only._

## 开启

1. 前往 **Settings → Organization & Access → Company Information**。
2. 打开 **Assistants** 部分。
3. 开启 **Enable the settings assistant**。

简短的消息 **Settings assistant enabled** 会确认已开启。开关关闭时，面板及其按钮不会出现在任何地方。

{% hint style="warning" %}
同一部分中的 **Validation assistant** 是另一项不同的功能。它在文档内部解释阻塞字段，不能更改任何设置。更改其中一个开关不会影响另一个。
{% endhint %}

## 打开和关闭面板

在“设置”区域的每个页面上，设置搜索字段旁边的小型**神灯按钮**用于显示或隐藏该助手。

* 面板会按用户记住您的选择。
* 在宽屏幕上（1280 像素及以上），它位于页面旁边，您可以拖动其边缘来更改宽度。在窄屏幕上，它以叠加层的形式打开；按 **Esc** 或点击外部即可关闭。
* **New chat**（标题栏中的对话气泡图标）会清除对话。对话在页面重新加载后仍然保留，但关闭浏览器标签页后不会保留。

## 提出第一个问题

1. 打开 **Settings** 并前往需要帮助的区域。如果面板已隐藏，请选择神灯按钮。
2. 点击针对当前页面的三个建议问题之一，或输入您自己的问题并按 **Enter**。例如：“我在哪里可以更改发票校验规则？”
3. 阅读回答。使用 **Open setting** 跳转到该设置，或使用文档链接查看完整步骤。

请说明您想完成的设置或任务。如果回答没有有用的来源，请使问题更具体，或直接在 [DocBits Documentation](https://docs.docbits.com) 中搜索。

## 助手了解什么

* **您的配置。** 它会读取您组织的设置，以回答诸如“我们是否启用了电子邮件导入？”之类的问题。它不会读取您上传的发票或其他业务文档的内容。要搜索这些内容，请使用 [Fulltext Search](../document-processing/module/fulltext-search.md)。
* **公开的帮助页面。** 文档链接指向 docs.docbits.com。文档搜索使用**英文**和**德文**帮助页面；当您的 DocBits 界面使用其他语言时，助手会回退到英文结果，而链接的页面会显示其自己的语言。新发布的页面可能需要一小段时间才会出现在助手中。

## 故障排查

| 问题 | 原因和解决方法 |
|---|---|
| “设置”区域中没有神灯按钮 | 组织开关已关闭。组织管理员在 **Company Information → Assistants** 下将其开启。 |
| 公司信息中缺少 **Assistants** 部分 | 只有组织管理员才能看到它。 |
| 面板显示 **The assistant is being set up** | 该功能在您的环境中尚不可用。 |
| 面板存在，但回答显示 _Available to administrators only._ | 您的账户不是组织管理员。 |

## 相关页面

* [Settings Assistant：聊天可以做什么](settings-assistant-chat.md)
* [公司信息](../global-settings/company-information/README.md)

**为什么没有灯泡图标？** · [连接和权限](../../../practice/50-cases.md#set-4)
