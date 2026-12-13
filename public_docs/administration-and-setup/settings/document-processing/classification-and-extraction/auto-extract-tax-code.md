# Extraer automáticamente el código fiscal

Cuando este ajuste está activado, DocBits rellena automáticamente el campo de código fiscal en la pantalla de validación, de modo que los revisores no tienen que elegirlo en cada factura. El código se deriva del tipo de documento (factura de coste o factura de pedido), de si la factura muestra un importe de impuesto, del porcentaje de impuesto y del país del proveedor en comparación con el país de su empresa.

## Requisitos previos

* Hay un **campo de código fiscal** configurado para el tipo de documento. Sin él, no hay nada que rellenar.
* Sus códigos fiscales del ERP coinciden con los códigos de la tabla siguiente. La tabla muestra los códigos que utiliza la lógica automática; compárelos con su propia configuración antes de fiarse del resultado.

## Dónde activarlo

1. Vaya a **Settings → Document Processing → Classification and Extraction** (grupo **Document Processing** de la barra lateral).
2. Despliegue **Extraction** en la pestaña **General** y active **Auto extract tax code**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="La sección Extraction de los ajustes de Classification and Extraction con el interruptor Auto extract tax code"><figcaption><p>El interruptor <strong>Auto extract tax code</strong> en los ajustes de Extraction.</p></figcaption></figure>

## Cómo se determina el código fiscal

* **Factura de coste** significa una factura sin número de pedido. **Factura de pedido** significa una factura con número de pedido.
* El país del proveedor se toma de los dos primeros caracteres del identificador fiscal o del país de la dirección del proveedor.
* «País de la empresa» es el país de su propia empresa; «país de la UE» y «país no perteneciente a la UE» se comprueban con la tabla de países del ERP.
* El valor de texto («LD», «ED», «ID», «IG») se combina con el porcentaje de impuesto, redondeado al importe absoluto más alto de la factura.

| Tipo de factura | Importe de impuesto en la factura | País del proveedor | Código fiscal | Valor de texto |
| --- | --- | --- | --- | --- |
| Factura de coste | Sí | País de la empresa | NAGDH | LD + % |
| Factura de coste | No | País de la empresa | NAGD0 | LD + % |
| Factura de coste | No | Otro país de la UE | EUDH | ED 0 % |
| Factura de coste | No | País no perteneciente a la UE | IMGD | ID 0 % |
| Factura de pedido | Sí | País de la empresa | NAHGH | IG + % |
| Factura de pedido | No | País de la empresa | NAHG0 | IG + % |
| Factura de pedido | Sí | Otro país de la UE | EUGH | ED 0 % |
| Factura de pedido | Sí | País no perteneciente a la UE | IMHG | IG 0 % |

{% hint style="info" %}
Los códigos anteriores son los que utiliza la lógica automática. Aquí no se describe si se pueden cambiar por organización; póngase en contacto con el soporte si su ERP utiliza otros códigos fiscales.
{% endhint %}

Los revisores todavía pueden cambiar el código fiscal en la pantalla de validación antes de aprobar un documento.

**Guías relacionadas** · [Clasificación y extracción](README.md)
