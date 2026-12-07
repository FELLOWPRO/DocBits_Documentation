---
description: Compatibilidad de DocBits con el documento electrónico FACTURAE
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Antes de confiar en este formato.** Compruebe el espacio de nombres y la versión del esquema. Extraer datos de un XML firmado no verifica por sí solo su firma ni su aceptación por FACe. Resumen del país: [España](spain.md).
{% endhint %}

| Propiedad              | Valor                                       |
| ---------------------- | ------------------------------------------- |
| **País / Región**      | España                                      |
| **Tipos de documento** | Factura, Nota de crédito, Factura rectificativa |
| **Formato**            | XML                                         |
| **Estándar**           | Facturae                                    |

Facturae es el estándar español de facturación electrónica obligatorio para las operaciones entre empresas y administraciones públicas a través del portal FACe (Punto General de Entrada de Facturas Electrónicas). DocBits admite las versiones 3.2, 3.2.1 y 3.2.2. Las tres comparten una misma vista previa y el mismo conjunto de componentes, por lo que se describen en esta página.

## Versiones

| Versión | Qué es | Tipos de documento |
| --- | --- | --- |
| Facturae 3.2 | Una versión muy extendida del estándar. Define la estructura XML de las facturas, incluida la identificación del vendedor y del comprador, las líneas, los detalles del impuesto IVA y los requisitos de firma digital. | Factura, Nota de crédito, Factura rectificativa |
| Facturae 3.2.1 | Una actualización de mantenimiento con correcciones del esquema XML, reglas de validación mejoradas y categorías de impuestos adicionales exigidas por la normativa fiscal española. | Factura, Nota de crédito, Factura rectificativa |
| Facturae 3.2.2 | Tratamiento fiscal actualizado para la compatibilidad con el SII (Suministro Inmediato de Información) y mejor soporte de las facturas rectificativas. | Factura, Nota de crédito, Factura rectificativa |

Compruebe el espacio de nombres y la versión del esquema de su archivo para saber qué versión utiliza.

## Dónde encontrarlo

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el tipo de documento y abra **E-Doc**. Allí verá los tres pasos que DocBits ejecuta para este formato (Transformación, Rutas de extracción, Vista previa). Consulte [Documentos electrónicos y configuración EDI](../README.md).

## Qué ofrece DocBits

| Componente             | Estado          |
| ---------------------- | --------------- |
| Vista previa           | ✅ Compatible    |
| Extracción de campos   | ✅ Compatible    |
| Transformación         | ✅ Compatible    |

Estos son los pasos que DocBits ofrece para este formato. No certifican una firma digital ni la aceptación por parte de una autoridad fiscal o de una red. Pruebe archivos representativos de sus propios socios comerciales antes de la puesta en marcha.

## Vista previa predeterminada

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Vista previa de la factura Facturae en DocBits"><figcaption><p>Vista previa predeterminada de DocBits para una factura Facturae de España</p></figcaption></figure>

## Relacionado

* [España](spain.md)
* [Documentos electrónicos compatibles](./)
