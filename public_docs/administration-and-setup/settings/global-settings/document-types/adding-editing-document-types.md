# Adding/Editing Document Types

Administrators can create a custom document type or change the settings of an existing one. Open **Settings → Document Processing → Document Types** (sidebar group **Document Processing**). The page separates the built-in **Default Document Types** from **Custom Document Types**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-en-20261104.png" alt="The Document Types page: the Default Document Types section with the Invoice card, which has Activate and Extraction switches, the More Settings gear and the links Layouts, Fields, Tables, Validation Rules, Transformation Rules, Scripts, Model Training, E-Doc, Document Sub Types and Logs; the other cards show fewer links."><figcaption><p>Use a document type card to open the setting you want to change. The Invoice card offers the most links because validation and transformation rules are enabled for it.</p></figcaption></figure>

## Create a custom document type

1. Scroll to **Custom Document Types** and select **+ New**. The default types supplied by DocBits cannot be deleted; create a custom type for a new category.
2. On **Create**, enter a clear **Name**. Select **Table available** if this document type needs line-item tables. Choose **Auto** for model training with sample documents or **Regex** for pattern-based recognition. The **Description** and the choice between **Auto** and **Regex** only steer the steps of the wizard; the description is not stored with the document type.
3. Select **Next** to create the document type and continue the setup. **Next saves the new type at this point**; it is not just a preview. Avoid entering a test name in a production organization.
4. For **Auto**, upload at least **10 sample documents** before continuing. For **Regex**, create at least **two patterns**. These requirements come from the current creation flow. See [Model Training](model-training/) for training details.
5. Under **Fields & groups**, create the groups you need (tab **Groups**) and at least one field (tab **Fields**). If **Table available** was selected, continue to the table step (tabs **Tables** and **Columns**) and configure the table. Select **Finish** when the required setup is complete.
6. Switch on **Activate** on the card of the new type. **A new document type is inactive by default**; it processes no documents until you activate it. If you leave the wizard before **Finish**, the already saved type stays in the list in an incomplete, inactive state.

### Naming rules

* The name is required and may contain letters, digits, spaces, hyphens and underscores.
* DocBits converts spaces to underscores and the name to upper case; the **Title** stays as you typed it.
* The name must be unique and must not match a default document type (for example Order Confirmation) or one of your own types.
* The name cannot be changed after creation. To use another name, create a new type.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-en.png" alt="Custom Document Types section with the New button"><figcaption><p>The New button starts the custom document type wizard.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207.png" alt="Create New Document Type page with the steps Create, Upload and Fields & groups, the fields Name and Description, the Table available checkbox, the Auto and Regex buttons and Next"><figcaption><p>The first step of the wizard. Choose Auto or Regex and select Next, which saves the new type.</p></figcaption></figure>

## Edit an existing document type

Find the type's card under **Default Document Types** or **Custom Document Types**. The controls on each card have different jobs:

| Control                | What it does                                                                                                                                                     |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Activate**           | Turns processing for this document type on or off. Check the current state before changing it.                                                                   |
| **Extraction**         | Switches between the **Flex** and **Fix** extraction modes; it does not activate or deactivate the document type. Hover over the switch to see the current mode. It can be changed for custom document types only; for default types DocBits rejects the change with an error message. |
| **Settings** (gear)    | Opens **More Settings** for that document type.                                                                                                                  |
| **Layouts**            | Opens the validation layout. See [navigating the Layout Manager](layout-manager/navigating-the-layout-manager.md).                                               |
| **Fields**             | Opens field configuration. See [adding and editing fields](fields/adding-and-editing-fields.md).                                                                 |
| **Tables**             | Opens table columns for this document type.                                                                                                                      |
| **Validation Rules**   | Opens the [custom validation rules](custom-validation-rules.md) of this document type. Shown when the rule manager is available.                                |
| **Transformation Rules** | Opens the [transformation rules](transformation-rules/README.md) of this document type. Shown when the rule manager is available.                                    |
| **Scripts**            | Opens processing scripts when that feature is available.                                                                                                         |
| **Model Training**     | Opens training data and model options.                                                                                                                           |
| **E-Doc**              | Opens electronic document settings when available. See [E-Doc settings](edi/).                                                                                   |
| **Document Sub Types** | Opens subtype settings; see [Document Sub Types](document-sub-types.md).                                                                                         |
| **Logs**               | Opens the [Rule Execution Logs](rule-execution-logs.md) of this document type, one row per evaluated rule. Shown when Manage Layouts, Custom Validation Rules or Transformation Rules is switched on. |

**Layouts**, **Fields**, **Tables**, **Model Training** and **Document Sub Types** are always shown; the other links depend on the organization's enabled features. Open the relevant section, make the intended change there, and check a sample document in the validation view before using the updated type in regular processing.

## Delete a custom document type

Custom types show a trash icon on their card; default types do not. After you confirm **Are you sure?** with **Delete**, the type is removed together with its field groups, fields, field validation rules, tables and table columns. Existing documents are not changed and there is no undo in the interface. See [Document Types](README.md#delete-a-custom-document-type).
