# Third-party Integrations

**Third-party integrations** contains DocBits connections to external systems, for example Infor ION and Vertex Tax. Each integration has its own card and page. Only organization administrators can change a connection.

Open **Settings** → **Third-party integrations** (sidebar group **System & Administration**), then choose an integration. **Add integration** lists the integration types you can connect; an integration that already has a connection is marked **Already connected**.

## Infor ION

Open **Settings** → **Third-party integrations** → **Infor ION**. The connection lets DocBits read ERP data from Infor M3, LN or CSD and search documents in Infor Document Management (IDM) through the Infor ION API Gateway. The **Connection name** is an optional label for people, for example `Infor PROD`.

### Choose the connection type

Under **How should DocBits connect to Infor?** choose one of two connection types. Only one connection type is in use at a time.

| Connection type | Works with | Sign-in |
|---|---|---|
| **Infor APIs** | The standard Infor API Gateway | One service account for the whole organization |
| **Infor MCP servers** | The Infor Velocity Suite | Each person signs in with their own Infor account |

The card shows which type is **In use now**. A change takes effect when you click **Save**; DocBits keeps the previous type's settings so that you can switch back. Until you choose a type and save, everything keeps working as before.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-connection-en-20261231.png" alt="Third-party integrations, Infor ION page: connection status card with Connected, and the question How should DocBits connect to Infor with Infor APIs selected and Infor MCP servers not selected"><figcaption><p>The connection status and the connection type of the Infor ION connection. Names and host are examples.</p></figcaption></figure>

### Connect with Infor APIs

1. Optional: enter a **Name** for the connection.
2. Under **Credentials**, upload the `.ionapi` file from Infor ION API. Drag the file onto the area or click it to browse. Only `.ionapi` files are accepted. The file is sent to the server and never displayed; use **Replace .ionapi file** or **Remove** to change it later.
3. Under **Infor systems**, switch on the systems DocBits may read:
   * **Infor LN**: orders, receipts, items and business partners.
   * **Infor M3**: orders, deliveries, items and suppliers.
   * **Infor Document Management (IDM)**: search document details. IDM works with either system.
4. Fill in the company fields of the systems you switched on, for example **LN company** or **M3 company** and **M3 division**. A **CSD company** may contain only letters and digits (up to 8 characters). Leave a field empty and save to remove its stored value.
5. Click **Save**. **Test connection** checks the saved connection, so save your changes before you test.

An organization that is already connected to **Infor CSD** (CloudSuite Distribution, formerly SX.e) keeps that connection. No CSD APIs can be switched on yet.

The **Connection status** card shows **Connected**, **Untested**, **Error** or **Not configured**, together with the tenant, host, last test date and credential storage (**Encrypted** or **Not encrypted**). DocBits stores a connection unencrypted only when the server has no encryption key, and encrypts it the next time you save the connection.

### Choose the APIs DocBits may read

The **Available APIs** list contains the Infor APIs of the systems you switched on. All APIs are off until you switch them on. Each entry shows its risk level (**Low risk**, **Medium risk** or **High risk**); a High risk entry carries the hint that the data is sensitive and should only be switched on when needed.

Access is read-only. DocBits reads the data through the service account of the connection, and organization administrators can use it through the DocBits MCP. A switch saves its API immediately, independent of the form's **Save** button. After you change the switches of **Infor systems**, save the connection to update the list.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-en-20261231.png" alt="The Available APIs card with the entries Purchase orders, Business partners, Item prices and Search documents, their risk labels and switches, above the Delete, Test connection and Save buttons"><figcaption><p>The Available APIs list with risk labels. API names, descriptions and switches are examples.</p></figcaption></figure>

### Connect with Infor MCP servers

Switch on the servers your Infor tenant offers:

* **Infor LN**: orders, items and business partners.
* **Infor M3**: M3 data. Needs tools enabled in Infor.
* **Infor IDM**: search documents.

Then click **Save**. This connection type needs no `.ionapi` file, because each person signs in with their own Infor account.

### Delete a connection

**Delete** removes the stored credentials and settings of the connection. The integration stops working until it is set up again. When your organization uses the **Infor MCP servers**, **Delete** removes the credentials and settings for the Infor APIs only; the Infor MCP servers stay in use.

## Vertex Tax

**Vertex Tax** is configured under **Settings** → **Third-party integrations** → **Vertex Tax**. See [Vertex Tax Verification](global-settings/document-types/more-settings/vertex-tax-verification.md).
