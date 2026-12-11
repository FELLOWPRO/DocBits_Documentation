# Descripción general de la asignación de campos de ZUGFeRD

[Validación de facturas electrónicas con las reglas de KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

ZUGFeRD (Zentraler User Guide des Forums elektronische Rechnung Deutschland) es un estándar alemán de facturación electrónica. Una factura ZUGFeRD es un archivo PDF/A-3 que lleva sus datos de factura como XML estructurado (UN/CEFACT Cross Industry Invoice, CII) dentro del PDF. Factur-X es su equivalente francés y utiliza el mismo vocabulario CII.

DocBits lee el XML incrustado en lugar de interpretar la página impresa. Extrae los campos, genera una vista previa legible y alinea los campos con su exportación al ERP (para Infor ERP / SAP mediante los documentos de objeto de negocio OAGIS, BOD). Utilice esta página cuando quiera saber qué elementos XML acaban en qué campo de DocBits o cuando necesite ajustar la asignación.

**Dónde encontrarlo:** **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → E-Doc** y, a continuación, abra el formato ZUGFeRD o Factur-X / ZUGFeRD bajo **Germany** (consulte [Documentos electrónicos y configuración de EDI](../README.md)). Cómo modificar la Transformation, la Preview y las Extraction Paths se describe en [Configuración de ZUGFeRD](configuration.md).

## Versiones de ZUGFeRD admitidas

La administración de E-Doc enumera estos formatos ZUGFeRD bajo Germany. Cada formato tiene su propia Transformation, Preview y Extraction Paths. Para la lista exacta, con todos los perfiles (MINIMUM, BASIC WL, BASIC, EN16931 y EXTENDED), consulte la [guía de Alemania](../supported-electronic-documents/germany.md).

| Versión | Qué es diferente | Dónde difieren las rutas |
| --- | --- | --- |
| ZUGFeRD 1.0 (BASIC, COMFORT, EXTENDED) | Versión original con el vocabulario CII heredado. | Elemento raíz `CrossIndustryDocument`. El tipo de documento se lee de `HeaderExchangedDocument/TypeCode` y la referencia del pedido de compra de `ApplicableSupplyChainTradeAgreement`. Las tablas de la versión 2.x que figuran más abajo no se aplican una a una. |
| ZUGFeRD 2.0 | Primera versión alineada con EN 16931; utiliza la estructura UN/CEFACT CII D16B. | Elemento raíz `CrossIndustryInvoice`; se aplican las rutas de las tablas siguientes. |
| ZUGFeRD 2.1, 2.2, 2.3, 2.3.2 | Otras publicaciones de la línea 2.x, disponibles con los perfiles MINIMUM, BASIC WL, BASIC, EN16931 y EXTENDED. | La misma lógica de tipo y subtipo de documento que en 2.0 (`ExchangedDocument/TypeCode`, `ApplicableHeaderTradeAgreement`). |
| ZUGFeRD 2.4 | Figura como formato propio con los mismos perfiles. | Compruebe las rutas de extracción del formato en E-Doc. |
| ZUGFeRD 2.5 CII y 2.5 UBL | Dos formatos independientes: la variante CII y una variante UBL. | Las tablas siguientes describen rutas CII. La variante UBL tiene sus propias Extraction Paths. |

{% hint style="info" %}
Factur-X y ZUGFeRD comparten el vocabulario CII, pero el número de publicación de Factur-X no es un número de versión de ZUGFeRD. La [guía de Francia](../supported-electronic-documents/france.md) enumera las publicaciones de Factur-X por separado. Consulte también [Factur-X / ZUGFeRD: no deduzca una versión de publicación sin pruebas](../supported-electronic-documents/README.md#factur-x--zugferd-no-deduzca-una-versión-de-publicación-sin-pruebas).
{% endhint %}

## Referencia de campos

Las dos secciones de referencia siguientes enumeran las rutas CII que lee DocBits, el campo de DocBits que recibe el valor y el campo BOD de Infor correspondiente. La columna **Infor BOD Field** solo es relevante si exporta a Infor ERP / SAP. Abra una sección para ver la tabla.

<details>

<summary>Campos de cabecera (número de factura, fechas, proveedor, comprador, pago, importes, impuestos)</summary>

### Identificación de la factura

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `ExchangedDocument/ID` | `INVOICE_NUMBER` | `DocumentID` | STRING | Invoice number |
| `ExchangedDocument/TypeCode` | `INVOICE_TYPE_CODE` | `DocumentType` | STRING | Código de tipo de factura |
| `ExchangedDocument/IssueDateTime` | `INVOICE_DATE` | `DocumentDateTime` | DATE | fecha de emisión de la factura |
| `ExchangedDocument/IncludedNote` | `INVOICE_NOTE` | `Note` | STRING | Invoice notes |

### Tipo y subtipo de documento

La misma lógica se aplica a **Factur-X**: Factur-X 1.x utiliza el mismo vocabulario CII que ZUGFeRD 2.x.

Además del `INVOICE_TYPE_CODE` original, el XSLT TRANSFORMATION predeterminado emite un árbol canónico `<INVOICE>` con dos campos derivados:

| Campo DocBits | Origen | Lógica |
| :--- | :--- | :--- |
| `INVOICE_TYPE` | `ExchangedDocument/TypeCode` (o `HeaderExchangedDocument/TypeCode` para ZUGFeRD 1.0) | UNCL 1001 `381` o `261` → **Credit Note**; cualquier otro código → **Invoice** |
| `INVOICE_SUB_TYPE` | Presencia de `BuyerOrderReferencedDocument/IssuerAssignedID` (bajo `ApplicableHeaderTradeAgreement` para 2.x / `ApplicableSupplyChainTradeAgreement` para 1.0) | No vacío → **Factura de Compra**; vacío/ausente → **Factura de Costo** |

`INVOICE_SUB_TYPE` distingue las facturas vinculadas a una OC de las facturas de coste directas para el enrutamiento de AP.

### Referencias de documentos

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `BuyerOrderReferencedDocument/ID` | `PURCHASE_ORDER` | `CustomerOrderID` | STRING | Número de orden de compra |
| `ContractReferencedDocument/ID` | `CONTRACT_NUMBER` | `ContractID` | STRING | Contract reference |
| `DespatchAdviceReferencedDocument/ID` | `DELIVERY_NOTE` | `ShipmentID` | STRING | Referencia del albarán de entrega |

### Fechas

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `ExchangedDocument/IssueDateTime` | `INVOICE_DATE` | `DocumentDateTime` | DATE | Invoice date |
| `ActualDeliverySupplyChainEvent/OccurrenceDateTime` | `DELIVERY_DATE` | `ActualShipDateTime` | DATE | Fecha de entrega/envío |
| `SpecifiedTradePaymentTerms/DueDateDateTime` | `DUE_DATE` | `PaymentDueDateTime` | DATE | fecha de vencimiento del pago |
| `BillingSpecifiedPeriod/StartDateTime` | `BILLING_PERIOD_START` | `BillingPeriodStart` | DATE | Inicio del periodo de facturación |
| `BillingSpecifiedPeriod/EndDateTime` | `BILLING_PERIOD_END` | `BillingPeriodEnd` | DATE | Fin del periodo de facturación |

### Información del proveedor (vendedor)

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `SellerTradeParty/ID` | `VENDOR_ID` | `SupplierPartyID` | STRING | Supplier ID |
| `SellerTradeParty/GlobalID` | `VENDOR_GLN` | `SupplierPartyGLN` | STRING | Número de ubicación global |
| `SellerTradeParty/Name` | `VENDOR_NAME` | `SupplierPartyName` | STRING | Supplier name |
| `SellerTradeParty/PostalTradeAddress/Line1` | `VENDOR_ADDRESS` | `SupplierAddress1` | STRING | Address line 1 |
| `SellerTradeParty/PostalTradeAddress/Line2` | `VENDOR_ADDRESS_2` | `SupplierAddress2` | STRING | Address line 2 |
| `SellerTradeParty/PostalTradeAddress/PostcodeCode` | `VENDOR_POSTAL_CODE` | `SupplierPostalCode` | STRING | Postal code |
| `SellerTradeParty/PostalTradeAddress/CityName` | `VENDOR_CITY` | `SupplierCity` | STRING | City |
| `SellerTradeParty/PostalTradeAddress/CountryID` | `VENDOR_COUNTRY` | `SupplierCountryCode` | STRING | Country code |
| `SellerTradeParty/SpecifiedTaxRegistration/ID` | `VAT_NO_EXTRACTED` | `SupplierTaxID` | STRING | VAT registration number |
| `SellerTradeParty/DefinedTradeContact/EmailURIID` | `VENDOR_EMAIL` | `SupplierEmail` | STRING | Email |
| `SellerTradeParty/DefinedTradeContact/TelephoneUniversalCommunication` | `VENDOR_PHONE` | `SupplierPhone` | STRING | Phone |

### Información del comprador

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `BuyerTradeParty/ID` | `COMPANY_ID` | `CustomerPartyID` | STRING | Customer ID |
| `BuyerTradeParty/GlobalID` | `COMPANY_GLN` | `CustomerPartyGLN` | STRING | Número de ubicación global |
| `BuyerTradeParty/Name` | `COMPANY_NAME` | `CustomerPartyName` | STRING | Company name |
| `BuyerTradeParty/PostalTradeAddress/Line1` | `COMPANY_ADDRESS` | `CustomerAddress1` | STRING | Address line 1 |
| `BuyerTradeParty/PostalTradeAddress/PostcodeCode` | `COMPANY_POSTAL_CODE` | `CustomerPostalCode` | STRING | Postal code |
| `BuyerTradeParty/PostalTradeAddress/CityName` | `COMPANY_CITY` | `CustomerCity` | STRING | City |
| `BuyerTradeParty/PostalTradeAddress/CountryID` | `COMPANY_COUNTRY` | `CustomerCountryCode` | STRING | Country code |
| `BuyerTradeParty/SpecifiedTaxRegistration/ID` | `COMPANY_VAT_ID` | `CustomerTaxID` | STRING | VAT ID |

### Información de pago

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `PayeePartyCreditorFinancialAccount/IBANID` | `IBAN_EXTRACTED` | `PayeeIBAN` | STRING | IBAN |
| `PayeeSpecifiedCreditorFinancialInstitution/BICID` | `BIC` | `PayeeBIC` | STRING | BIC/SWIFT code |
| `SpecifiedTradePaymentTerms/Description` | `PAYMENT_TERMS` | `PaymentTerms` | STRING | Descripción de las condiciones de pago |
| `SpecifiedTradeSettlementPaymentMeans/TypeCode` | `PAYMENT_METHOD` | `PaymentMethod` | STRING | código de método de pago |

### Moneda e importes (cabecera)

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `InvoiceCurrencyCode` | `CURRENCY` | `CurrencyCode` | STRING | Invoice currency |
| `TaxBasisTotalAmount` | `TOTAL_NET_AMOUNT` | `TaxBasisTotalAmount` | AMOUNT | Total net amount |
| `TaxTotalAmount` | `TOTAL_TAX_AMOUNT` | `TaxTotalAmount` | AMOUNT | Monto total del impuesto |
| `GrandTotalAmount` | `TOTAL_AMOUNT` | `GrandTotalAmount` | AMOUNT | Grand total |
| `DuePayableAmount` | `AMOUNT_DUE` | `DuePayableAmount` | AMOUNT | Amount due |
| `TotalPrepaidAmount` | `PREPAID_AMOUNT` | `TotalPrepaidAmount` | AMOUNT | Prepaid amount |
| `AllowanceTotalAmount` | `NEGATIVE_AMOUNT` | `AllowanceTotalAmount` | AMOUNT | Total allowances |
| `ChargeTotalAmount` | `CHARGES` | `ChargeTotalAmount` | AMOUNT | Total charges |

### Desglose de impuestos (clasificado por niveles)

El XSLT TRANSFORMATION predeterminado distribuye los bloques `ApplicableTradeTax` en tres niveles basados en la tasa, en lugar de usar índices posicionales. Cada bloque se asigna a un nivel según su `RateApplicablePercent`:

| Nivel | Campos DocBits | Regla de selección |
| :--- | :--- | :--- |
| Nivel 1 (estándar) | `TAX_RATE`, `NET_AMOUNT`, `TAX_AMOUNT` | rate ≥ 19 |
| Nivel 2 (reducido) | `TAX_RATE_2`, `NET_AMOUNT_2`, `TAX_AMOUNT_2` | 0 < rate < 19 |
| Nivel 3 (cero) | `TAX_RATE_3`, `NET_AMOUNT_3`, `TAX_AMOUNT_3` | rate = 0 |

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `ApplicableTradeTax/RateApplicablePercent` (nivel 1) | `TAX_RATE` | `TaxPercent` | NUMBER | Porcentaje de IVA a tasa estándar |
| `ApplicableTradeTax/BasisAmount` (nivel 1) | `NET_AMOUNT` | `TaxableAmount` | AMOUNT | Importe neto a tasa estándar |
| `ApplicableTradeTax/CalculatedAmount` (nivel 1) | `TAX_AMOUNT` | `TaxAmount` | AMOUNT | Importe del impuesto a tasa estándar |
| `ApplicableTradeTax/RateApplicablePercent` (nivel 2) | `TAX_RATE_2` | `TaxPercent2` | NUMBER | Porcentaje de IVA a tasa reducida |
| `ApplicableTradeTax/BasisAmount` (nivel 2) | `NET_AMOUNT_2` | `TaxableAmount2` | AMOUNT | Importe neto a tasa reducida |
| `ApplicableTradeTax/CalculatedAmount` (nivel 2) | `TAX_AMOUNT_2` | `TaxAmount2` | AMOUNT | Importe del impuesto a tasa reducida |
| `ApplicableTradeTax/RateApplicablePercent` (nivel 3) | `TAX_RATE_3` | `TaxPercent3` | NUMBER | Porcentaje de IVA a tasa cero |
| `ApplicableTradeTax/BasisAmount` (nivel 3) | `NET_AMOUNT_3` | `TaxableAmount3` | AMOUNT | Importe neto con tasa cero |
| `ApplicableTradeTax/CalculatedAmount` (nivel 3) | `TAX_AMOUNT_3` | `TaxAmount3` | AMOUNT | Importe del impuesto a tasa cero |

</details>

<details>

<summary>Líneas (columnas de la tabla) y descuentos y recargos a nivel de línea</summary>

### Identificación de la línea

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `AssociatedDocumentLineDocument/LineID` | `POSITION` | `LineNumber` | STRING | Line number |
| `SpecifiedTradeProduct/BuyerAssignedID` | `ITEM_NUMBER` | `BuyerItemID` | STRING | Número de artículo del comprador |
| `SpecifiedTradeProduct/SellerAssignedID` | `SUPPLIER_ITEM_NUMBER` | `SellerItemID` | STRING | Número de artículo del vendedor |
| `SpecifiedTradeProduct/GlobalID` | `ITEM_CODE` | `ItemCode` | STRING | Global ID (GTIN/EAN) |
| `SpecifiedTradeProduct/Name` | `DESCRIPTION` | `ItemDescription` | STRING | Item description |

### Referencias de la línea

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `BuyerOrderReferencedDocument/ID` | `PURCHASE_ORDER` | `CustomerOrderID` | STRING | Número PO de nivel de línea |
| `BuyerOrderReferencedDocument/LineID` | `PO_LINE_NUMBER` | `CustomerOrderLineNumber` | STRING | PO line number |
| `DespatchAdviceReferencedDocument/ID` | `DELIVERY_NOTE` | `ShipmentID` | STRING | Delivery note |
| `DespatchAdviceReferencedDocument/LineID` | `DELIVERY_LINE` | `ShipmentLineNumber` | STRING | Delivery line |

### Cantidades y unidades

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `BilledQuantity` | `QUANTITY` | `InvoicedQuantity` | NUMBER | Billed quantity |
| `BilledQuantity/@unitCode` | `UNIT` | `UnitCode` | STRING | Código de unidad de medida |
| `PackageQuantity` | `PACKAGE_QUANTITY` | `PackageQuantity` | NUMBER | Número de paquetes |

### Precios

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `NetPriceProductTradePrice/ChargeAmount` | `UNIT_PRICE` | `UnitPrice` | AMOUNT | Precio unitario neto |
| `GrossPriceProductTradePrice/ChargeAmount` | `GROSS_PRICE` | `GrossUnitPrice` | AMOUNT | Precio unitario bruto |
| `NetPriceProductTradePrice/BasisQuantity` | `UNIT_PRICE_PER_QUANTITY` | `PricePerQuantity` | NUMBER | Cantidad base de precio |

### Importes de la línea

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `LineTotalAmount` | `TOTAL_AMOUNT` | `ExtendedAmount` | AMOUNT | Line total |
| `TotalAllowanceChargeAmount` | `NET_AMOUNT` | `NetAmount` | AMOUNT | Importe neto de la línea |

### Impuestos de la línea

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `ApplicableTradeTax/RateApplicablePercent` | `VAT` | `TaxPercent` | NUMBER | VAT rate |
| `ApplicableTradeTax/TypeCode` | `TAX_CODE` | `TaxCode` | STRING | Código de tipo de impuesto |
| `ApplicableTradeTax/CategoryCode` | `TAX_CATEGORY` | `TaxCategoryCode` | STRING | Tax category |

### Descuentos y recargos (línea)

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `AppliedTradeAllowanceCharge/ActualAmount` | `DISCOUNT` | `AllowanceAmount` | AMOUNT | Discount amount |
| `AppliedTradeAllowanceCharge/CalculationPercent` | `DISCOUNT_PERCENT` | `AllowancePercent` | NUMBER | Discount percentage |
| `AppliedTradeAllowanceCharge/ActualAmount` | `SURCHARGE` | `ChargeAmount` | AMOUNT | Surcharge amount |
| `AppliedTradeAllowanceCharge/Reason` | `ALLOWANCE_REASON` | `AllowanceReason` | STRING | Razón de la asignación |

### Campos adicionales de línea

| ZUGFeRD CII Path | DocBits Field | Infor BOD Field | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `SpecifiedTradeProduct/OriginTradeCountry/ID` | `COUNTRY_OF_ORIGIN` | `CountryOfOrigin` | STRING | País de origen |
| `SpecifiedTradeProduct/ApplicableProductCharacteristic/Value` | `PRODUCT_CHARACTERISTIC` | `ProductCharacteristic` | STRING | Product characteristic |
| `ActualDeliverySupplyChainEvent/OccurrenceDateTime` | `DELIVERY_DATE` | `ActualDeliveryDate` | DATE | Fecha de entrega de la línea |

</details>

## Reglas utilizadas y activación

Si una nota de crédito electrónica aparece como Invoice, siga la [guía de resolución de problemas de clasificación](../credit-note-recognized-as-invoice.md). Explica el origen personalizado o predeterminado que se está utilizando, los códigos de tipo, Extraction Paths y la activación segura.

## Guías por país

Consulte las guías por país para conocer las etiquetas de formato exactas, la sintaxis, los límites de versión y el estado de configuración inspeccionado. [Formatos, versiones y guías por país de eDocs](../supported-electronic-documents/README.md).
