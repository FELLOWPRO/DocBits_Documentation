# Detección de duplicados

## Detecta duplicados y toma una decisión informada

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-es-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-es-light-20261029.png" alt="Detecta duplicados y toma una decisión informada"></picture><figcaption><p>Detecta duplicados y toma una decisión informada</p></figcaption></figure>

La detección de duplicados le protege de pagar o contabilizar dos veces el mismo documento, por ejemplo cuando un proveedor envía una factura por correo electrónico y de nuevo por correo postal. DocBits compara los campos que usted elija con otros documentos del mismo tipo de documento dentro de una ventana de tiempo y marca las coincidencias. Un documento marcado no se archiva ni se bloquea automáticamente: un usuario compara los documentos y decide. El bloqueo de la exportación de duplicados es un interruptor independiente.

## Abrir los ajustes

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. En la tarjeta del tipo de documento que desee configurar, seleccione el **icono de engranaje** para abrir **Más Ajustes**.
3. Despliegue **Detección de duplicados**.

<figure><img src="../../../../../.gitbook/assets/more-settings-duplicate-document-handling-settings-off-es-20261011.png" alt="Más Ajustes de Factura con la sección Detección de duplicados abierta y las opciones de detección desactivadas"><figcaption><p>Los ajustes de Factura muestran cuatro interruptores independientes. Los selectores de campos e intervalo aparecen al activar la detección.</p></figcaption></figure>

## Definir qué cuenta como duplicado

1. Active **Detección de documentos duplicados**. Aparecen los selectores **Campos de detección de duplicados** e **Intervalo de detección de duplicados**.
2. Seleccione los campos que deben coincidir. Para una factura, puede elegir **Nombre del proveedor** y **Número de factura**. Elija campos que identifiquen el mismo documento en su propio proceso. Con muy pocos campos (por ejemplo, solo **Nombre del proveedor**) se marcan como duplicados muchos documentos legítimos; con demasiados campos (por ejemplo, incluida la fecha) pasan duplicados reales cuando un valor se lee de forma distinta.
3. Elija un intervalo: **1 mes**, **3 meses (recomendado)**, **6 meses** o **1 año**. Un intervalo más largo comprueba un rango de fechas más amplio y puede tardar más en cargar.

DocBits guarda cada cambio de inmediato. En las facturas, los menús de selección de campos e intervalo siguen visibles mientras esté activa al menos una de las opciones «Detección de documentos duplicados» y «Detección de facturas duplicadas». Los menús solo se ocultan al desactivar ambas opciones.

<figure><img src="../../../../../.gitbook/assets/more-settings-duplicate-document-handling-settings-on-es-20261011.png" alt="Detección de documentos duplicados activada, mostrando los selectores de campos e intervalo"><figcaption><p>Active la detección antes de seleccionar los campos de comparación y el intervalo de tiempo.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-es.png" alt="Lista de campos de comparación con Número de factura seleccionado y opciones como Fecha de entrega y Orden de compra" width="350"><figcaption><p>El número de factura ya está seleccionado. Añada otro campo solo si su valor debe coincidir en ambos documentos.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/more-settings-duplicate-document-handling-interval-options-es-20261011.png" alt="Menú Intervalo de detección de duplicados con un mes, tres meses, seis meses y un año"><figcaption><p>Tres meses aparece marcado como el intervalo recomendado en el menú.</p></figcaption></figure>

## Interruptores adicionales para facturas

Para **Factura**, la sección ofrece además tres interruptores independientes, cada uno marcado como **Recomendado**. No se muestran para otros tipos de documento. Active solo el comportamiento que necesite su proceso de facturas.

| Interruptor | Qué ocurre | Cuándo usarlo |
| --- | --- | --- |
| **Detección de facturas duplicadas** | Para las facturas que aún están en curso (listas para validación, pendientes de aprobación o pendientes de exportación), se buscan facturas relacionadas del mismo proveedor y se ponen a disposición para compararlas. | Cuando los usuarios deban ver facturas anteriores del mismo proveedor mientras revisan una factura nueva. |
| **Exportación de documentos duplicados en bloque** | Un documento marcado como duplicado no se puede exportar. Solo se bloquea el documento posterior, no el anterior. La exportación falla con el mensaje de que el documento está marcado como duplicado y de que los ajustes de la organización no permiten exportar duplicados. | Cuando una contabilización doble en el ERP resultaría costosa. Los usuarios deben resolver el duplicado (por ejemplo, archivarlo) antes de exportar, de modo que un documento marcado por error queda retenido hasta que alguien decida. |
| **Ignorar la línea libre de impuestos** (activado por defecto) | Las líneas de factura libres de impuestos se omiten al construir las líneas de impuestos para la exportación. | Cuando su ERP espera líneas de impuestos solo para los importes sujetos a impuestos. Compruebe una exportación de prueba, porque una línea de impuestos ausente cambia lo que se contabiliza. |

## Revisar un documento marcado

Cuando DocBits encuentra una coincidencia, la fila del documento en el **Panel** muestra un icono de duplicado. Seleccione el icono para comparar los registros coincidentes en el panel lateral. El icono aparece solo cuando existe una coincidencia.

Al abrir un documento marcado, la advertencia de duplicado ofrece **Ver duplicados**, **Proceder de todos modos** y, si el documento aún no se ha archivado, **Archivo**. Revise los registros coincidentes antes de elegir una acción. Consulte [la guía del Panel](../../dashboard/README.md) para ver la lista de documentos.
