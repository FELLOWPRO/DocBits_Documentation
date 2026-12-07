# Export quantity in base unit of measure

The switch **Export quantity in base unit of measure** sits in the **Purchase Order** section of a document type's **More Settings**. It changes the quantity and the unit price that the Infor ERP / SAP export writes for matched purchase order lines.

Open it under **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the document type card and expand **Purchase Order**.

## What the switch does

* **Off:** DocBits exports the quantity and the unit price in the unit of the invoice.
* **On:** DocBits converts the quantity and the unit price of every matched purchase order line to the base unit of measure of that purchase order line, using its conversion factor, and writes the base unit code instead of the invoiced unit code.

For example, if the purchase order line is ordered in a base unit of pieces with a conversion factor of 12 for the unit *carton*, an invoice line of 2 cartons is exported as 24 pieces, and the unit price is converted to the price per piece. A line without a conversion factor is exported unchanged, so a missing factor does not block the export.

{% hint style="info" %}
The conversion applies to the Infor ERP / SAP export only. Other export targets keep the invoiced unit.
{% endhint %}

## When to use it

Turn the switch on when the Infor ERP / SAP instance expects order quantities in the base unit of measure. The conversion uses the factor stored on the purchase order line, not a factor that DocBits calculates from the item master.

Settings can affect live documents. Check the result with a test document before you save the change in production. The switch changes the exported values; it does not change how invoice and purchase order lines are matched.

## Related pages

* [Purchase Order](README.md)
* [Export not matched PO lines](export-not-matched-po-lines.md)
* [Alternate Export](alternate-export.md)
