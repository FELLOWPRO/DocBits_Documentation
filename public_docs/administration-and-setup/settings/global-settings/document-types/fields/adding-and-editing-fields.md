# Adding and Editing Fields

Add a field when a document type needs a value that DocBits does not extract by default, for example a customer-specific reference or a charge. A new field appears in the field list of the document type, where you set its properties. The field is created as soon as you save the dialog.

## Add a field

1. Open **Settings → Document Processing → Document Types** and select **Fields** on the card of the document type.
2. In the group the field belongs to (for example *Invoice details*), click **Create field**. The **Document field details** dialog opens.
3. Fill in the dialog:

<figure><img src="../../../../../.gitbook/assets/field_basic_configuration_form-20261207.png" alt="Document field details dialog with Name, Title and Select field type" width="375"><figcaption><p>The Document field details dialog.</p></figcaption></figure>

| Entry | Meaning |
| --- | --- |
| **Name** | Technical name of the field. It must start with a letter and may contain only letters, digits and underscores (no spaces or other special characters), at most 64 characters, and it must be unique. **It cannot be changed after the field is created.** |
| **Title** | The name users see in the interface. |
| **Select field type** | The data type, for example String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown or Group dropdown. **It cannot be changed after the field is created.** |
| **Select List of Values** | Required for the type **Dropdown**: the list that provides the choices. |
| **Barcode** and **Barcode Pattern** | For the type **Barcode**: the barcode type and the pattern to read. The pattern is required. |
| **Enable charges element** | Optional. Maps the field to a costing element so the amount is passed on as a charge. When ticked, **Please select costing mapping** is required. See [New Fields with Charges](new-fields-with-charges.md). |

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207.png" alt="Document field details dialog with the Select field type list open: Amount, String, Date, Number, Boolean, Currency, Dropdown, LOV, Barcode, User Dropdown and Group Dropdown"><figcaption><p>The list of field types.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-dropdown-20261207.png" alt="Document field details dialog with the type Dropdown and the additional Select List of Values field"><figcaption><p>The type <strong>Dropdown</strong> adds <strong>Select List of Values</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207.png" alt="Document field details dialog with the type Barcode and the additional fields Barcode and Barcode Pattern"><figcaption><p>The type <strong>Barcode</strong> adds <strong>Barcode</strong> and <strong>Barcode Pattern</strong>.</p></figcaption></figure>

The types **User dropdown** and **Group dropdown** are stored as text fields that offer users or user groups for selection.

4. Click **Save**. The field is created immediately and appears in its group; you do not need **Save Settings** for the creation itself. **Back** closes the dialog without creating the field. If the field cannot be created, the dialog reports that the field name already exists; check the name rules above.

## Set the properties of a field

The properties of a field, such as **Required**, **Read Only**, **Hidden**, **Force Validation**, **Use AI** and the **OCR** and **Match Score** thresholds, are not part of the dialog. You set them in the row of the field in the field list. See [Configuring Field Properties](configuring-field-properties-1.md) and [Setting Validation and Match Score](setting-validation-and-match-score.md).

## Edit a field

There is no edit dialog for an existing field. The name users see is an input field in the **Fields** cell of the row; change it there and click **Save Settings**. The technical name and the data type cannot be changed. If a field has the wrong name or type, create a new field and stop using the old one; fields you created yourself can be deleted with the trash icon in the row after you confirm **Are you sure?** (default fields are locked). Check layouts and rules that use a field before you delete it.

## Groups

**Create new group** in the page header asks for a **Name** (no spaces) and a **Title** and creates the group immediately. A group you created can be deleted with the trash icon in its header; default groups cannot. To move fields between groups, tick them in the first column and choose **Reassign Field Group**.

More about the field list and search is in [Fields](README.md).

**Where do I add a field?** · [Fields and rules](../../../../../practice/50-cases.md#set-3) · [Junior consultant · set up credit notes](../../../../../practice/50-cases.md#chat-2)
