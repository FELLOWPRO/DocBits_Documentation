# Activate or deactivate a document type

Administrators can choose which document types are available to their organization. You can change this on the **Document Types** page without deleting the type or its configuration.

1. Open **Settings → Document Processing → Document Types** (sidebar group **Document Processing**).
2. Find the document type, for example **Invoice**, under **Default Document Types** or **Custom Document Types**.
3. Use the switch labelled **Activate** on that type's card. A colored switch means the type is active; a gray switch means it is inactive. Wait for the confirmation message before leaving the page. There is no separate Save button for this switch.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207.png" alt="The Document Types page: the Activate switch of each document type card, switched on for Invoice and off for Credit Note, Delivery Note, Order Confirmation, Contract and Total Withholding Tax"><figcaption><p>The Activate switch on each document type card. A colored switch is active, a gray switch is inactive.</p></figcaption></figure>

The **Extraction** switch beside **Activate** is a different setting. It selects the extraction mode (Flex or Fix) and can be changed for custom types only; it does not activate or deactivate the document type. The gear icon opens more settings for that type. The links below the type name open its layouts, fields, tables, scripts, and other available configuration areas.

{% hint style="warning" %}
A deactivated type is no longer available for processing. Before you switch off a type that is in daily use, check that no documents of that type are still waiting for processing, and test a document after you switch it on again. Deactivating keeps the type and its configuration; it does not delete anything.
{% endhint %}

A **newly created custom document type is inactive by default**. Switch on **Activate** after you finish the creation wizard, otherwise the type processes no documents. DocBits provides the default document types, which cannot be deleted. You can also create and manage custom types, and delete them with the trash icon on their card (see [Document Types](README.md#delete-a-custom-document-type)). See [Adding and Editing Document Types](adding-editing-document-types.md) for the next setup steps and [Table Columns](table-columns/README.md) to configure extracted line items.

**Is the document type active?** · [Fields and rules](../../../../practice/50-cases.md#set-3) · [Junior consultant · set up credit notes](../../../../practice/50-cases.md#chat-2)
