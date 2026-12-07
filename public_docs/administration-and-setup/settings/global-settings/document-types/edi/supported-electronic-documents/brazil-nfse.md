---
description: Soporte del documento electrónico BRAZIL NFS-E en DocBits
---

# 🇧🇷 BRAZIL NFS-E

{% hint style="info" %}
**Antes de confiar en este formato.** Son familias de documentos diferentes. Una versión NFS-e configurada no certifica todos los esquemas municipales ni todos los diseños nacionales de facturas de servicios. Resumen del país: [Brasil](brazil.md).
{% endhint %}

| Propiedad | Valor |
|-----------|-------|
| **País / Región** | Brasil |
| **Tipos de documento** | Factura de servicios (Nota Fiscal de Serviços Eletrônica) |
| **Formato** | XML |
| **Estándar** | NFS-e 2.04 (norma nacional ABRASF para facturas municipales de servicios) |
| **Idioma** | `pt_BR` |

NFS-e (Nota Fiscal de Serviços Eletrônica) es la factura electrónica brasileña para servicios, emitida a nivel municipal. DocBits soporta el esquema del estándar ABRASF (Associação Brasileira das Secretarias de Finanças das Capitais). Los documentos NFS-e utilizan una estructura XML diferente a la NF-e: el impuesto principal es ISS (Imposto Sobre Serviços) en lugar de ICMS, y el proveedor/comprador se denominan `PrestadorServico` / `TomadorServico`. El elemento `Discriminacao` contiene la descripción del servicio en texto libre.

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformación, Rutas de extracción, Vista previa). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

| Componente | Estado |
|------------|--------|
| Vista previa | ✅ Compatible |
| Extracción de campos | ✅ Compatible |
| Transformación | ✅ Compatible |

Estos son los pasos que DocBits ofrece para este formato. No certifican una firma digital ni la aceptación por parte de una autoridad fiscal o de una red. Pruebe archivos representativos de sus propios socios comerciales antes de la puesta en marcha.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/brazil-nfse-preview.png" alt="Vista previa de Brazil NFS-e en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para un documento BRAZIL NFS-E</p></figcaption></figure>

## Mapeo de campos

Las tablas muestran dónde lee DocBits cada valor del archivo XML (columna XPath). La mayoría de los lectores solo necesita la primera y la última columna: el campo de DocBits y su nota.

### Campos de cabecera

| Campo DocBits | XPath de origen | Notas |
|---|---|---|
| `invoice_id` | `//*[local-name()='Numero']` | Número de la NFS-e |
| `invoice_date` | `//*[local-name()='DataEmissao']` | Fecha de emisión ISO 8601 |
| `currency` | Fijo: `BRL` | Siempre Real Brasileño |
| `total_amount` | `//*[local-name()='ValorServicos']` | Valor bruto del servicio |
| `net_amount` | `//*[local-name()='ValorLiquidoNfse']` | Valor neto tras deducciones |
| `tax_amount` | `//*[local-name()='ValorIss']` | ISS (impuesto municipal sobre servicios) |
| `supplier_name` | `//*[local-name()='PrestadorServico']//*[local-name()='RazaoSocial']` | Nombre del prestador de servicios |
| `supplier_id` | `//*[local-name()='PrestadorServico']//*[local-name()='Cnpj']` | CNPJ del prestador |
| `buyer_name` | `//*[local-name()='TomadorServico']//*[local-name()='RazaoSocial']` | Nombre del tomador de servicios |
| `buyer_id` | `//*[local-name()='TomadorServico']//*[local-name()='Cnpj']` | CNPJ del tomador |

> La NFS-e describe un único servicio en el elemento `Discriminacao` en lugar de líneas de detalle. No se extrae ninguna `INVOICE_TABLE`.

## Regla de clasificación

DocBits detecta documentos BRAZIL NFS-E mediante el namespace:

```
http://www.abrasf.org.br/nfse.xsd
```

## Relacionados

- [BRAZIL NF-E](brazil-nfe.md)
- [BRAZIL NFC-E](brazil-nfce.md)
- [BRAZIL CT-E](brazil-cte.md)
- [Documentos electrónicos compatibles](./)
