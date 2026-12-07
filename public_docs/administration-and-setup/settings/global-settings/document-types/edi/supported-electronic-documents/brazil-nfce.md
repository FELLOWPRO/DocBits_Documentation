---
description: Soporte del documento electrónico BRAZIL NFC-E en DocBits
---

# 🇧🇷 BRAZIL NFC-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Antes de confiar en este formato.** Brasil tiene varias familias de documentos con esquemas distintos: NF-e (mercancías, modelo 55), NFC-e (comercio minorista, modelo 65), CT-e (transporte, modelo 57) y NFS-e (servicios). Elija la página que coincida con el código de modelo o el espacio de nombres de su archivo. Resumen del país: [Brasil](brazil.md).
{% endhint %}

| Propiedad | Valor |
|-----------|-------|
| **País / Región** | Brasil |
| **Tipos de documento** | Factura al consumidor (Nota Fiscal de Consumidor Eletrônica) |
| **Formato** | XML |
| **Estándar** | NFC-e 4.0 (factura minorista para el consumidor final) |
| **Idioma** | `pt_BR` |

NFC-e (Nota Fiscal de Consumidor Eletrônica, `<mod>65</mod>`) es la factura electrónica brasileña para ventas minoristas al consumidor final. Utiliza el mismo namespace que NF-e (`http://www.portalfiscal.inf.br/nfe`), pero con el código de modelo 65. El comprador en una NFC-e normalmente tiene un número CPF (identificador fiscal individual) en lugar de CNPJ. En transacciones minoristas simples, las líneas no incluyen impuestos PIS/COFINS.

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformation, Extraction Paths, Preview). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

Estos son los pasos que DocBits ofrece para este formato. No certifican una firma digital ni la aceptación por parte de una autoridad fiscal o una red. Pruebe archivos representativos de sus propios socios comerciales antes de la puesta en producción.

| Componente | Estado |
|------------|--------|
| Vista previa | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación | ✅ Compatible |

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/brazil-nfe-preview.png" alt="Vista previa de ejemplo de una NF-e brasileña en DocBits"><figcaption><p>Vista previa de ejemplo de una NF-e brasileña. NFC-e comparte el esquema XML de la NF-e, por lo que DocBits la representa con el mismo tipo de diseño.</p></figcaption></figure>

## Mapeo de campos

Las tablas muestran dónde lee DocBits cada valor del archivo XML (columna XPath). La mayoría de los lectores solo necesitan la primera y la última columna: el campo de DocBits y su nota.

### Campos de cabecera

| Campo DocBits | XPath de origen | Notas |
|---|---|---|
| `invoice_id` | `//*[local-name()='ide']/*[local-name()='nNF']` | Número de Nota Fiscal |
| `invoice_date` | `//*[local-name()='ide']/*[local-name()='dhEmi']` | ISO 8601 con desplazamiento BRT |
| `currency` | Fijo: `BRL` | Siempre Real Brasileño |
| `total_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vNF']` | Valor total de la NFC-e |
| `net_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vProd']` | Subtotal de productos |
| `tax_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vICMS']` | Importe total del impuesto ICMS |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']` | Nombre del comercio minorista |
| `supplier_id` | `//*[local-name()='emit']/*[local-name()='CNPJ']` o `CPF` | CNPJ o CPF |
| `buyer_name` | `//*[local-name()='dest']/*[local-name()='xNome']` | Nombre del consumidor |
| `buyer_id` | `//*[local-name()='dest']/*[local-name()='CPF']` o `CNPJ` | CPF (persona física) o CNPJ |

### Tabla de líneas (`INVOICE_TABLE`)

Ruta de fila: `//*[local-name()='det']`

| Columna | XPath relativo | Notas |
|---|---|---|
| `POSITION` | `@nItem` | Número de posición secuencial |
| `ITEM_CODE` | `*[local-name()='prod']/*[local-name()='cProd']` | Código de producto |
| `DESCRIPTION` | `*[local-name()='prod']/*[local-name()='xProd']` | Descripción del producto |
| `NCM_CODE` | `*[local-name()='prod']/*[local-name()='NCM']` | Clasificación arancelaria NCM |
| `CFOP_CODE` | `*[local-name()='prod']/*[local-name()='CFOP']` | Código de operación fiscal |
| `UNIT` | `*[local-name()='prod']/*[local-name()='uCom']` | Unidad de medida |
| `QUANTITY` | `*[local-name()='prod']/*[local-name()='qCom']` | Cantidad comercial |
| `UNIT_PRICE` | `*[local-name()='prod']/*[local-name()='vUnCom']` | Precio unitario |
| `TOTAL_AMOUNT` | `*[local-name()='prod']/*[local-name()='vProd']` | Total de línea |
| `ICMS_AMOUNT` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='vICMS']` | Impuesto ICMS por línea |
| `VAT_RATE` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='pICMS']` | Tasa ICMS (%) |

> La NFC-e no incluye impuestos PIS/COFINS a nivel de línea en transacciones minoristas simples.

## Regla de clasificación

DocBits detecta documentos BRAZIL NFC-E mediante el patrón `<mod>65</mod>` dentro del namespace `http://www.portalfiscal.inf.br/nfe` en el XML.

## Relacionados

- [BRAZIL NF-E](brazil-nfe.md)
- [BRAZIL CT-E](brazil-cte.md)
- [BRAZIL NFS-E](brazil-nfse.md)
- [Documentos electrónicos compatibles](./)
