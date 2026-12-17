# 使用 Postman 测试 BOD 连接

## 概述

本页介绍如何使用 Postman 验证 BOD（Business Object Document）是否已成功处理。您将通过发送包含 BOD 映射文件的请求来测试相关 API 端点。请按照以下步骤完成操作。

## 获取 API 密钥和 BOD 映射文件

### 获取 API 密钥

1.  前往 **Settings → System & Administration → Integration & SSO**。

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p><strong>API Keys</strong> 表格位于 <strong>Integration &amp; SSO</strong> 页面。每一行显示密钥的遮蔽前缀、名称、到期时间、最后使用时间和状态。</p></figcaption></figure>
2.  您可以手动复制 **API key**，也可以点击复制按钮将其复制到剪贴板。

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>点击密钥旁边的复制图标可复制其值。出于安全考虑，表格只显示密钥的前缀及其后的 `****`；完整密钥仅在创建密钥时显示一次。如果您已不再拥有完整密钥，请按照 <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">API 密钥管理</a> 中所述创建新密钥。</p></figcaption></figure>

    密钥列表、复制图标以及三点 **Actions** 菜单在 [API 密钥管理](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) 页面中有完整说明。

### **下载 BOD 映射文件**

1.  前往 **Settings → Document Processing → Export**。

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p><strong>Export</strong> 列表。每一行对应一个导出配置；<strong>Export Method</strong> 列显示文档的发送方式。</p></figcaption></figure>
2.  在相关导出条目的 **Actions** 列中，点击三点菜单并选择 **Edit**。

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>该行的 <strong>Actions</strong> 菜单已打开，可使用 <strong>Edit</strong>。<strong>Edit</strong> 会打开导出配置；<a href="../../administration-and-setup/settings/document-processing/export/README.md">Export</a> 说明了每一列和每个操作。</p></figcaption></figure>
3.  找到 **BOD Mapping File**，然后点击 **Download** 按钮将其保存。

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>处于编辑模式的导出配置。在 <strong>Export Configuration</strong> 下，<strong>BOD Mapping File</strong> 字段带有一个 <strong>Download</strong> 按钮，可将映射文件（BOD-Mapping.properties）保存到您的计算机。如需编辑该文件，请参见 <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">创建 BOD 映射文件</a>。</p></figcaption></figure>

## 在 Postman 中测试端点

1.  **在 Postman 中粘贴 cURL 命令**

    打开 Postman，将以下 cURL 命令粘贴到 **Import** 区域。Postman 会自动配置该请求。

    ```bash
    curl -X 'POST' \
      'https://api.docbits.com/prod-api/import/purchase_order_bod' \
      -H 'accept: application/json' \
      -H 'X-API-KEY:' \
      -H 'Content-Type: multipart/form-data' \
      -F 'org_id=' \
      -F 'sub_org_id=' \
      -F 'file=@file.xml;type=text/xml' \
      -F 'custom_fields_mapping='
    ```

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>在 Postman 中，<strong>Import</strong> 按钮位于窗口的顶部栏。</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>在 <strong>Import</strong> 对话框中，将上面的 cURL 命令粘贴到 <strong>Paste cURL to import</strong> 字段中。Postman 会将其转换为可直接使用的请求。</p></figcaption></figure>
2.  **设置 API 密钥**\
    转到 **Headers** 选项卡，找到 `X-API-KEY` 标头，然后将您的 API 密钥粘贴到 **Value** 列中。

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>已导入请求的 <strong>Headers</strong> 选项卡。将您在 DocBits 中复制的 API 密钥粘贴到 <code>X-API-KEY</code> 行的 <strong>Value</strong> 列中。</p></figcaption></figure>
3.  **上传 BOD 文件**\
    转到 **Body** 选项卡，找到 `file` 键，然后点击 **Value** 列中的 **Select Files**，并上传您的 BOD XML 文件。

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>处于 <strong>form-data</strong> 模式的 <strong>Body</strong> 选项卡。在 <code>file</code> 行上，点击 <strong>Select Files</strong> 并选择您要测试的 BOD XML 文件。</p></figcaption></figure>
4.  **发送请求**\
    点击 **Send** 发起 API 调用。

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>设置好密钥和文件后，点击 <strong>Send</strong> 对 DocBits API 执行该请求。</p></figcaption></figure>
5.  **验证响应**\
    检查响应以确认您的 BOD 已成功处理。

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>调用成功会返回 <strong>200 OK</strong> 以及包含 <code>"success": true</code> 的 JSON 正文——说明 BOD 已被处理。</p></figcaption></figure>
