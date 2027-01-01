# Configuración Avanzada

Una partida ocupa tres filas y la siguiente, solo una. ¿Cómo sabe DocBits qué filas van juntas? En el modo de formación puedes indicar dónde termina el encabezado, agrupar las filas de cada partida y separar el texto en el límite entre dos columnas.

Abre la extracción de tablas y activa **Modo Formación**. Si aún no aparece ninguna tabla, usa la detección automática. Haz clic en el engranaje **Ajustes** situado encima de la tabla y despliega **Ajustes avanzados** para ver las opciones de agrupación.

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-es.png" alt="Modo Formación activado y engranaje de Ajustes sobre la tabla" width="574"><figcaption></figcaption></figure>

## Cantidad de Filas de Encabezado

Cuenta las filas que contienen nombres de columnas y unidades. Si «Precio» aparece en la primera fila y «en EUR» justo debajo, ambas forman parte del encabezado.

<figure><img src="../../../../.gitbook/assets/training-example-header-two-lines-20270101-es.png" alt="Encabezado con nombres de columnas en la primera fila y monedas en la segunda" width="700"><figcaption><p>Encabezado con nombres de columnas en la primera fila y monedas en la segunda</p></figcaption></figure>

En este ejemplo, escribe **2** en **Recuento de hileras de encabezado**.

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-es.png" alt="Recuento de hileras de encabezado fijado en 2" width="700"><figcaption></figcaption></figure>

### ¿Por qué es importante?

Si indicas una sola fila, la segunda puede aparecer como una partida. Compara la primera partida extraída con el documento original.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png" alt="Antes de corregir el encabezado, la segunda fila aparece como dato."><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png" alt="Después de la corrección, la tabla empieza por la primera partida."><figcaption></figcaption></figure>

## Mover Filas Adicionales a la Papelera

Una descripción puede ocupar varias filas. Antes de descartar las siguientes, comprueba si contienen datos importantes, como códigos de artículo.

<figure><img src="../../../../.gitbook/assets/training-example-overflow-doc-20270101-es.png" alt="Artículos con descripciones de varias filas en el documento original" width="700"><figcaption><p>Artículos con descripciones de varias filas en el documento original</p></figcaption></figure>

Si solo necesitas la primera fila de cada partida, selecciona **Basura** en **Mover filas adicionales a**.

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-es.png" alt="Basura como destino de las filas adicionales" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png" alt="Tabla extraída con una fila por partida"><figcaption></figcaption></figure>

## Mínimo de Filas Agrupadas

Si cada partida ocupa dos filas, seis filas forman tres partidas. Escribe **2** en **Filas mínimas agrupadas**. Este valor indica cuántas filas hacen falta para formar un grupo.

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-es.png" alt="Mínimo de dos filas por grupo" width="700"><figcaption></figcaption></figure>

Si también quieres descartar las filas adicionales, selecciona **Basura**.

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-es.png" alt="Dos filas de encabezado, un mínimo de dos por grupo y Basura como destino" width="700"><figcaption></figcaption></figure>

Abre el menú de la columna que identifica cada partida, por ejemplo, *Posición*, y elige **Hileras grupales**. Comprueba que cada partida aparezca una sola vez.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png" alt="Menú de la columna con la opción para agrupar filas"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png" alt="Resultado de agrupar las filas por posición"><figcaption></figcaption></figure>

## Filas agrupadas máximas

Si una partida suele ocupar dos o tres filas, escribe **3** en **Filas agrupadas máximas**. Un bloque de cuatro filas quedará sin agrupar para que puedas revisarlo. Deja el campo en blanco si no necesitas un límite superior.

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-es.png" alt="Mínimo de dos filas y máximo de tres por grupo" width="700"><figcaption></figcaption></figure>

## Columnas de grupo distintas

Si se repite el identificador de una partida, activa **Columnas de grupo distintas**. DocBits muestra el identificador la primera vez y deja su celda en blanco en los grupos siguientes con el mismo identificador. Los valores de las demás columnas se conservan.

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-es.png" alt="Opción Columnas de grupo distintas activada" width="700"><figcaption></figcaption></figure>

## Agrupamiento Inverso

Si el número de posición figura debajo de la descripción, las filas anteriores corresponden a esa posición.

<figure><img src="../../../../.gitbook/assets/training-example-reverse-doc-20270101-es.png" alt="Descripción encima de la fila con el número de posición y el importe" width="700"><figcaption><p>Descripción encima de la fila con el número de posición y el importe</p></figcaption></figure>

Activa **Agrupación inversa** y agrupa las filas por la columna que contiene el identificador. Revisa en especial la primera y la última partida.

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-es.png" alt="Agrupación inversa activada y Basura como destino de las filas adicionales" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png" alt="Las descripciones se han asignado a las posiciones que aparecen debajo."><figcaption></figcaption></figure>

## Texto dividido

Si la descripción y la cantidad aparecen en la misma celda, comprueba primero la ubicación de la línea que separa ambas columnas. Activa **Texto dividido**. Al volver a extraer la tabla, DocBits separará el texto por esa línea.

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-es.png" alt="Texto dividido seleccionado al final de los ajustes avanzados" width="700"><figcaption></figcaption></figure>

Al marcar la casilla aparece una solicitud de confirmación. Pulsa **Proceder** para volver a extraer la tabla o **Cancelar** para regresar a los ajustes. Después de la extracción, revisa los valores a ambos lados de la línea.

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-es.png" alt="Confirmación de la nueva extracción con los botones Cancelar y Proceder" width="358"><figcaption></figcaption></figure>

## Resumen

Antes de guardar las reglas, compara el número de partidas, la primera y la última fila, las cantidades y los importes con el original. Revisa también una partida con una descripción de varias líneas. Las reglas guardadas pueden aplicarse a otros documentos del mismo tipo y con el mismo diseño.

**Guías relacionadas** · [Entrenamiento de campos de línea y tablas](README.md) · [Entrenamiento de documentos](../README.md)
