# Configuración Avanzada

En algunos documentos, las estructuras de tabla pueden ser complejas, abarcando múltiples líneas, conteniendo información agrupada o incluyendo filas adicionales innecesarias. Los _Ajustes Avanzados_ en modo de entrenamiento te permiten ajustar la extracción de tablas para estos casos, mejorando la precisión y consistencia.

Para acceder a estos ajustes, activa el **Modo de Entrenamiento** y haz clic en el ícono de engranaje **Configuración** en la barra de acciones superior:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-gear-en-20261014.png)

## Cantidad de Filas de Encabezado

**Utiliza esta configuración para definir cuántas líneas componen el encabezado de la tabla.**

Algunas tablas tienen encabezados de varias líneas. Por ejemplo, el encabezado de esta tabla abarca dos líneas:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261014.png)

Ajusta la **Cantidad de filas de encabezado** para que coincida:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-row-count-en-20261014.png)

### ¿Por qué es importante?

Si no configuras esto, DocBits puede tratar la segunda línea como datos en lugar de parte del encabezado, lo que lleva a errores de extracción:

**Antes:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png)

Después:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png)

## Mover Filas Adicionales a la Papelera

**Utiliza esto para descartar entradas de varias líneas no deseadas, como descripciones que desbordan.**

En este ejemplo, la descripción se extiende a múltiples filas, pero solo la primera línea es relevante:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261014.png)

Habilita **Mover Filas Adicionales a la Papelera** para eliminar el exceso:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-move-extra-rows-en-20261014.png)

**Resultado después de mapear:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png)

## Mínimo de Filas Agrupadas

**Utiliza esto cuando las filas necesitan agruparse bajo una fila principal (por ejemplo, elementos de línea con múltiples sublíneas).**

Aquí, solo tres de seis filas son relevantes. Dos columnas clave están mapeadas (por ejemplo, Posición, Descripción), mientras que otras se tratan como campos personalizados.

Comienza configurando la **Cantidad de filas de encabezado** y el **Mínimo de filas agrupadas**:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-min-grouped-en-20261014.png)

También habilita **Mover Filas Adicionales a la Papelera** para limpiar datos irrelevantes.

Luego define la columna clave de agrupamiento, por ejemplo, _Posición_:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png)

**Resultado:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png)

## Agrupamiento Inverso

**Utiliza esto cuando la fila de agrupamiento aparece** _**después**_ **de las filas que debería agrupar.**

Si la fila que debería agruparse con otros datos aparece _encima_ de la clave de agrupamiento, habilita esta opción:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261014.png)

Habilita **Agrupamiento Inverso**, agrupa por una columna principal (por ejemplo, Monto neto) y utiliza **Mover Filas Adicionales a la Papelera** si es necesario:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-dialog-en-20261014.png)

**Resultado final:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png)

## Resumen

Utiliza la _Configuración Avanzada_ para enseñar a DocBits cómo manejar con precisión estructuras de tabla más complejas o inconsistentes. Estos ajustes mejoran la precisión de la extracción al tener en cuenta:

* Encabezados de varias líneas
* Descripciones de varias filas
* Elementos de línea agrupados
* Orden inverso de datos agrupados

Habilitar estas opciones durante el entrenamiento asegura que DocBits recuerde la estructura de tabla correcta para futuros documentos con el mismo diseño.

**Guías relacionadas** · [Entrenamiento de campos de línea y tablas](README.md) · [Entrenamiento de documentos](../README.md)
