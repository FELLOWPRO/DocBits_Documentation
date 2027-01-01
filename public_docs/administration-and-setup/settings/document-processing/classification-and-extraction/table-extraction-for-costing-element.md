# Extracción de tablas para el elemento de coste

Los elementos de coste son cargos u otros importes que aparecen como líneas independientes en la tabla de una factura, por ejemplo el transporte o un recargo de embalaje, y que desea contabilizar de forma distinta a los artículos ordinarios. Si esta función está activada y el documento tiene líneas extraídas, DocBits puede clasificar esas líneas según los elementos de coste configurados para la organización. Un revisor puede corregir la clasificación de una línea en la tabla del documento.

## Activar el ajuste

1. Como administrador, abra **Clasificación Y Extracción** en los ajustes. Si no aparece en el menú, abra `/settings/classify-extract` en su entorno de DocBits.
2. En la pestaña **General**, despliegue **Extracción**.
3. Debajo de los campos solicitados, active **Extracción de tablas para el cálculo de costes**.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-es.png" alt="Interruptor «Extracción de tablas para el cálculo de costes» encima de «Extraer automáticamente el código fiscal»" width="800"><figcaption><p>El primer interruptor permite identificar elementos de coste. En el ejemplo está desactivado.</p></figcaption></figure>

{% hint style="info" %}
El interruptor por sí solo no crea elementos de coste ni líneas de factura. Configure primero los elementos e importe los datos necesarios. La [guía de configuración de elementos de coste](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) vinculada explica el ejemplo de M3. Consulte [Clasificación Y Extracción](README.md) para ver los demás controles de extracción.
{% endhint %}

## Revisar o corregir una línea

Abra un documento cuya tabla de factura contenga líneas extraídas y observe el icono de elemento de coste junto a la línea correspondiente. Seleccione el icono para abrir las clasificaciones disponibles. Elija el elemento de coste configurado correcto, o elija **Uncategorize** si la línea es un artículo ordinario. Después revise la línea resultante y los totales antes de guardar el documento.

Si falta el icono o una clasificación, confirme primero que el documento tiene líneas extraídas, que la función está activada y que hay un elemento de coste configurado para la organización.
