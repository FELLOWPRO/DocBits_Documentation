# 导入

## 概述

使用**导入**设置文档如何自动到达 DocBits，而无需手动上传：来自 FTP/SFTP 服务器、来自已连接的邮箱，或通过电子邮件发送到 DocBits 入站地址。创建连接需要管理员账户。在输入连接详细信息之前，请先检查当前组织和环境。

| 如果您的文档…… | 使用 |
| --- | --- |
| 作为文件放置在 FTP、FTPS 或 SFTP 服务器上 | [FTP 导入](#ftp-import) |
| 到达您拥有的邮箱（IMAP 或 Microsoft 365） | [电子邮件导入](#email-import) |
| 可由获批的发件人直接发送到 DocBits 地址 | [入站电子邮件](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-overview-20261207-zh.png" alt="导入设置页面，包含“查看导入流程”按钮、“FTP 导入”卡片和“电子邮件导入”卡片，各自带有“新的”和导入日志按钮"><figcaption><p>导入页面：<strong>FTP 导入</strong>和<strong>电子邮件导入</strong>，各自带有自己的<strong>新的</strong>按钮和导入日志按钮。此示例中的服务器、邮箱和用户名已替换为示例值。</p></figcaption></figure>

## 如何访问

1. 依次转到**设置** → **文档处理** → **导入**。
2. 展开所需的部分。**FTP 导入**和**电子邮件导入**各自带有自己的**新的**按钮。只有在为您的组织启用了入站电子邮件选项时，才会显示**入站电子邮件**部分（参见 [Inbound Emails](#inbound-emails)）。

## 查看导入流程

右上角的**查看导入流程**按钮会打开 **Settings** → **System & Administration** → **Infrastructure** 的 **Import channels** 选项卡。它以只读方式概览您已配置的 FTP 文件夹和电子邮件收件箱，包括每个是否处于启用状态。那里的 **Edit** 按钮会带您回到此页面。参见[基础设施](../../infrastructure.md#import-channels)。

## FTP 导入

<figure><img src="../../../../.gitbook/assets/import-ftp-list-20261207-zh.png" alt="FTP 导入卡片，带有“新的”和导入日志按钮，以及类型、服务器 URL、用户名、港口、子组织、主目录和行动列"><figcaption><p><strong>FTP 导入</strong>卡片：使用<strong>新的</strong>添加服务器连接，旁边的日志按钮打开<strong>导入日志</strong>。此示例中的服务器和用户名已替换为示例值。</p></figcaption></figure>

### 要求

* 导入服务可访问的 FTP、FTPS 或 SFTP 服务器。
* 由管理员提供的服务器地址、协议、端口、用户名和密码。
* 一个导入目录，以及需要归档时的已批准归档目录。

### 添加新连接

在 **FTP 导入**中点击**新的**。连接通过三步向导创建（**服务器配置**、**选项**、**配置**）。使用**下一个**和**后退**在步骤之间切换；**保存**仅在最后一步可用。必填字段以星号标记。**取消**或关闭图标会在不保存的情况下离开向导。

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-server-20261207-zh.png" alt="FTP 向导第 1 步“服务器配置”，包含类型 SFTP、港口 22、服务器名称、用户名、密码和连接提示"><figcaption><p>第 1 步：<strong>服务器配置</strong>。此示例使用示例服务器和用户名，密码已遮盖；尚未保存。</p></figcaption></figure>

**步骤 1：服务器配置**

* **类型**：传输协议（**FTP**、**FTPS** 或 **SFTP**）。默认：**SFTP**。请选择您的服务器提供方要求的协议。普通 FTP 以未加密方式发送数据，因此只要服务器支持，就请使用 SFTP 或 FTPS。
* **港口**：默认 **22**（标准 SFTP 端口）。当您的服务器使用其他端口时请更改，例如常用的 FTP 端口 21 或 FTPS 端口 990。向导会显示包含此说明的**连接提示**。
* **服务器名称**：服务器的主机名或地址。
* **用户名**和**密码**：服务器上技术账户的登录信息。请使用只能看到导入文件夹的专用账户。
* **Ignore certificate**（仅适用于 **FTP** 和 **FTPS**）：跳过对服务器安全证书的检查。默认：关闭。仅当服务器使用您信任的自签名证书时才开启；开启后将失去对伪造服务器的防护。

**步骤 2：选项**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-options-20261207-zh.png" alt="FTP 向导第 2 步“选项”，包含主目录、导入目录、包含子文件夹文件、导入后存档、导入后删除、文档类型、文件名匹配模式和连接重试"><figcaption><p>第 2 步：<strong>选项</strong>，此处为未更改的默认值。</p></figcaption></figure>

* **主目录**：服务器上的基础目录。
* **导入目录**：DocBits 读取的文件夹。文件夹列表从服务器加载，因此只有在连接保存之后才可用。请先保存连接，然后打开 **Edit** 选择该文件夹。
* **包含子文件夹文件**：同时读取子文件夹中的文件。默认：关闭。
* **导入后**决定文件被导入后如何处理。两个选项互相排斥：
  * **导入后存档**会将文件移动到您选择的 **Archive directory**。推荐使用，因为您随时可以检查原件。开启**包含子文件夹文件**时，归档目录不得位于导入文件夹内，否则向导会显示错误。
  * **导入后删除**会从服务器上删除文件并显示警告。仅当源系统自己保留了副本时才使用，因为之后无法再从服务器恢复该文件。
  * 如果两者都未开启，文件保持在原处。
* **文档类型**：分配给已导入文件的文档类型。
* **文件名匹配模式**：限定要导入的文件名。留空则考虑所有文件。
* **重试间隔（分钟）**和**重试时间（小时）**：DocBits 多久重试一次失败的连接以及重试多长时间。默认值：**60** 分钟和 **48** 小时。允许的值：5 至 1440 分钟和 1 至 168 小时。如果在重试期限过去后仍未成功，DocBits 会自动停用该连接，并在您再次打开它时显示包含最后一次连接错误的提示。
* **通知邮件（逗号分隔）**：接收连接问题通知的地址，例如自动停用。无效地址在保存时会被拒绝。

**步骤 3：配置**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-config-20261207-zh.png" alt="FTP 向导第 3 步“配置”，包含子组织、被遮盖的 API 密钥（带眼睛图标和“复制”）、后退和保存"><figcaption><p>第 3 步：<strong>配置</strong>，API 密钥已被遮盖；未使用<strong>保存</strong>。</p></figcaption></figure>

* **子组织**：将已导入的文档分配给子组织。
* **API 密钥**：您组织现有的应用订阅密钥。眼睛图标显示或隐藏该密钥；**复制**将其复制到剪贴板。这些控件不会创建新密钥。请对其保密；不要将其包含在截图或支持消息中。
* 对于已保存的连接，步骤 3 还提供 **Test connection**（立即检查登录）和 **Import**（立即开始导入；请谨慎使用）。

点击**保存**创建连接。在已保存行的 **Actions** 菜单中，当允许导入运行时选择 **Activate**。

### FTP 导入日志

**FTP 导入**中**新的**旁边的日志按钮会打开所有 FTP 连接的**导入日志**。它列出每个文件及其状态（**完全的**、**失败的**或处理中）、所到达的步骤、文件名、源路径和目标路径、所属连接（配置）、创建时间以及错误（如有）。使用状态筛选和搜索栏缩小列表范围。在重试导入之前，请先查看错误列。

<figure><img src="../../../../.gitbook/assets/import-ftp-log-20261207-zh.png" alt="FTP 导入的“导入日志”对话框，带有筛选“全部”“完全的”“失败的”以及状态、步、文档名称、源路径、目标路径、配置、创建和错误列"><figcaption><p>FTP <strong>导入日志</strong>，带有状态筛选和搜索栏。此示例中的路径已替换为示例值。</p></figcaption></figure>

### FTP 的操作

已保存连接的 **Actions** 菜单提供：

* * **Test connection**：联系配置的服务器以检查连接。
* **Connection Logs**：查看连接尝试和错误。
* **Import Log**：显示此连接已导入的文件。
* **Activate/Deactivate**：为此连接启用或停止自动处理。
* **Edit**：更改其配置。
* **Delete**：删除该连接。

测试、激活、编辑和删除会影响真实连接。使用这些操作之前，请确认所选行和组织。

## 电子邮件导入

已连接的邮箱与 [Inbound Emails](#inbound-emails) 中描述的 DocBits 入站电子邮件地址是分开的。请选择适合您流程的方法。

列表按连接显示用户名、电子邮件地址、共享电子邮件地址、协议、加密方式、子组织、文件夹、文档路由、最后更改者（**Updated By**）以及更改时间（**Last Modified On**）。介绍文字链接到 DocBits 网站上的更多信息。

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-zh.png" alt="电子邮件导入卡片，带有“新的”、导入日志按钮，以及从用户名到最后修改于的列"><figcaption><p><strong>电子邮件导入</strong>卡片：<strong>新的</strong>创建邮箱连接，日志按钮查看导入。此示例中的邮箱名称和地址已替换为示例值。</p></figcaption></figure>

{% hint style="warning" %}
**Note**: 仅导入以下文件类型的文档。
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**附件的识别方式**

除上述文件扩展名外，DocBits 还会根据**实际文件内容**（文件签名）识别文档，而不仅仅依据发件邮件系统声明的 Content-Type。这对**转发**邮件很重要: 中间邮件服务器/网关经常将附件重新标记为通用类型（`application/octet-stream`），而不是例如 `application/pdf` 或 `application/xml`。DocBits 仍能正确识别并导入此类附件。

* **转发的 `.eml`** 邮件和 Outlook **`winmail.dat`**（TNEF）附件会被解包，并导入其中的文档。
* **XML 编码:** 当 XML 发票被重新标记为通用类型（`application/octet-stream`）时，DocBits 通过其 `<?xml` 声明识别它，并容忍开头的 **UTF-8** 或 **UTF-16**（LE/BE）字节顺序标记（BOM）——目前仅从内容中自动检测这些 BOM 编码。保留 `.xml` 文件名的附件无论编码如何都会被导入。
* **忽略:** 随邮件附带的内嵌图片（签名标志/嵌入图形——PNG、JPG、GIF、BMP）会被静默跳过，且**不**计为导入失败。

如果附件无法导入，且入站地址启用了选项**“如果无法导入，请回复此电子邮件”**，则会通知配置的回复地址。
{% endhint %}

### 添加新的 IMAP 连接

1. 在**电子邮件导入**中点击**新的**，并在 **Protocol** 下选择 **IMAP**。
2. 在 **Email Server Setup** 中，输入服务器名称、端口、加密方式（**SSL** 或 **TLS**）、用户名、电子邮件地址和密码。使用您的邮件提供商要求的值；993 是常用的 IMAP over SSL 端口，但必须与您的提供商一致。

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup，包含协议、服务器、端口、加密、账户凭据和 Next"><figcaption><p><em>图示语言 · 英语</em> — 在点击 Next 之前填写所需的服务器和账户字段。密码区域已被遮盖；此示例未提交任何邮箱凭据。</p></figcaption></figure>

**Password** 旁的复制图标会将输入的密码复制到剪贴板。**Cancel** 或关闭图标会在不保存的情况下离开此新连接向导。

3. 点击 **Next** 打开 **Options**。选择 **Merge attached documents** 或 **Block duplicate filename import**。**Email Notification** 会在导入后启用确认电子邮件；仅当需要该行为时才启用它。

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="IMAP Options 步骤，显示合并附件、重复文件名过滤、电子邮件通知、Back 和 Next"><figcaption><p><em>图示语言 · 英语</em> — Options 将导入行为与电子邮件通知分开。在此未保存的示例中，两个复选框和通知开关均处于关闭状态。</p></figcaption></figure>

4. 点击 **Next** 打开 **Config**。选择所需的 **Sub-Organizations**，检查现有的 **API Key**，设置导入错误的接收方，并检查 **Document Routing**。仅在流程需要其他选项时才展开 **Advanced Settings**。

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="IMAP Config 步骤，包含组织、被遮盖的 API 密钥、错误通知、文档路由、Advanced Settings 和 Save"><figcaption><p><em>图示语言 · 英语</em> — Config 汇集了组织分配、现有密钥、错误通知和路由。密钥已被遮盖，且尚未使用 Save。</p></figcaption></figure>

在 **Config** 中，眼睛图标显示或隐藏现有的 **API Key**，**Copy** 将其复制到剪贴板。这两个控件都不会生成新密钥。

5. 配置准备好后点击 **Save**。然后在已保存连接的 **Actions** 菜单中使用 **Activate** 启动自动处理。

对于已保存的 IMAP 连接，**Edit** 提供文件夹和导入后处理选项。仅当连接已创建且可用文件夹能够加载后，才选择源文件夹和已移动电子邮件的目标文件夹。

### IMAP 的操作

已保存连接的 **Actions** 菜单提供 **Test Connection**、**Connection Logs**、**Import Log**、**Activate/Deactivate**、**Edit** 和 **Delete**。连接测试会联系配置的邮箱；激活会启用处理。在重试失败的导入之前，请先查看日志。

### 添加新的 OAuth Office365 连接

1. 在**电子邮件导入**中点击**新的**，并在 **Protocol** 下选择 **OAuth Office365**。对于由管理员管理的租户应用程序，选择 **OAuth Office365 - Tenant** 并按照 [O365 Tenant](o365-tenant.md) 操作。
2. 在身份验证之前检查 **Document Routing**。

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="OAuth Office365 设置，显示 Document Routing 和 Microsoft 身份验证之前的 Authenticate 按钮"><figcaption><p><em>图示语言 · 英语</em> — 在 Authenticate 之前选择路由。此视图处于登录之前；尚未启动 Microsoft 身份验证。</p></figcaption></figure>

3. 邮箱连接获得授权后点击 **Authenticate**。使用 DocBits 显示的代码完成 Microsoft 设备代码登录，然后返回并选择 **Finish Authentication**。
4. 身份验证后，检查为该连接提供的组织、文件夹、共享邮箱、移动文件夹和错误通知选项。当 **Next** 可用时使用它继续前往 **Config**，然后保存预期设置。
5. 当应运行自动导入时，激活已保存的连接。对于已保存的连接，在提供 **Import** 时，它会启动实际导入；请谨慎使用。

### OAuth Office365 的操作

已保存连接的 **Actions** 菜单提供 **Connection Logs**、**Import Log**、**Activate/Deactivate**、**Edit** 和 **Delete**。停用会停止自动处理；删除会移除配置。

### 导入日志

使用 **电子邮件导入**右上角的日志图标查看已配置邮箱连接中的导入情况。使用已保存行的 **Import Log** 操作查看该连接。在决定是否重试之前，请检查主题、发件人、状态和可用的错误详细信息。

## 入站电子邮件

Inbound Emails 是接收文档最简单的方式：每个组织都有自己的 DocBits 接收地址，任何您批准的人都可以向它发送文档。无需登录邮箱。这与上文的邮箱连接是分开的。

只有在为您的组织开启了 Inbound Emails 选项时，才会显示 **Inbound Emails** 部分。管理员可以在组织的模块设置（**Document Integration**）中启用它；如果您没有看到该部分，请联系您的管理员或 DocBits 支持团队。

* **信息 / 电子邮件**：当前组织和环境的接收地址。复制图标会复制它。请完全使用此处显示的地址。
* **仅从预定义的电子邮件导入文档**：开启后将该地址限制为获批的发件人。来自未获批发件人的邮件会被拒绝，并在日志中显示为错误。在**在此处输入电子邮件**中输入获批的发件人，并可选择分配**子组织**；使用**添加**增加另一行，使用**删除**移除一行。
* **Receiver**：开启后可为此组织输入接收方地址。开关开启时，地址字段不得为空。
* **导入失败时通知发件人**和**回复发件人，告知已收到邮件。**：向发件人发送自动消息的开关（第二个在收到邮件时发送）。仅当发件人应收到自动邮件时才开启。
* **向指定的电子邮件地址发送失败通知**：开启后，输入会被告知导入失败的地址。
* **保存**存储配置。仅添加一行或更改开关并不会保存。**日志**打开入站电子邮件日志。

在日志中，**错误**仅显示失败的消息，**入境**和**出站**选择消息方向，搜索栏用于缩小列表范围。使用箭头展开某一行，可查看每个附件的状态、创建的文档以及失败原因。追踪 ID 旁的复制图标会复制该 ID 以便排查。当入站行提供 **Original email** 时，它会将选定的原始邮件下载为 `.eml` 文件；它不会重试导入。

<figure><img src="../../../../.gitbook/assets/import-inbound-emails-20261207-zh.png" alt="入站电子邮件卡片，显示接收地址、已开启的获批发件人开关及一行发件人、添加按钮和通知开关"><figcaption><p><strong>入站电子邮件</strong>卡片：接收地址、获批发件人和通知开关。此示例中的地址为示例值，未保存。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/import-inbound-log-errors-20261207-zh.png" alt="入站电子邮件的导入日志，已筛选“错误”，显示失败的行及其原因和失败的文件名"><figcaption><p>入站<strong>导入日志</strong>，已使用<strong>错误</strong>筛选，显示失败的消息及其原因。此示例中的接收地址已替换为示例值。</p></figcaption></figure>

## 视频教程: 收件箱与错误排查

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/zh.mp4" %}
收件箱与错误排查
{% endembed %}

[观看带字幕和章节导航的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/zh.html)

视频展示了 DocBits 入站地址（与已连接的邮箱不同）。要点：

* 检查显示的接收地址。它完全属于此组织及其环境；请使用那里显示的地址。
* 将收件箱限制为获批的发件人，保存，并重新打开该设置，确认发件人列表已被保留。
* 在日志中检查主题、发件人和附件，然后打开创建的文档，核对文件名、发票编号、供应商和金额。成功导入并不能说明已审批或已在 ERP 中记账。
* 对于被拒绝的邮件，请使用错误筛选在入站日志中搜索。详细信息会指明原因（例如未获批准的发件人）。请检查发件人列表，对于技术错误，请将追踪 ID 和错误消息转交给支持团队，而不是反复触发导入。

**系统会导入哪些邮件？** · [连接和权限](../../../../practice/50-cases.md#set-4) · 在哪里检查 FTP 文件夹？ [客户 · 发票未导入](../../../../practice/50-cases.md#chat-1)
