# Guardar y Eliminar Reglas

Una vez que hayas completado el entrenamiento o la corrección de una tabla, es importante **guardar tus reglas** para que DocBits pueda aplicarlas automáticamente a futuros documentos con el mismo diseño.

### Guardar Reglas

Después de definir todas las columnas y correcciones:

1. Haz clic en el botón **Guardar reglas** debajo de la tabla.
2. Un contador de reglas confirmará cuántas reglas de extracción se han guardado.

Esto asegura que DocBits utilizará automáticamente tu diseño entrenado la próxima vez que vea un documento similar.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-save-and-delete-rules-save-rules-es-20261009.png" alt="Pantalla de extracción de tablas en modo formación con los botones Guardar, Guardar reglas y Eliminar reglas y un contador de 3 reglas."><figcaption><p>Guardar reglas almacena las reglas; el contador muestra cuántas reglas existen.</p></figcaption></figure>

Para crear y asignar las columnas antes de guardar, consulte [Definición de tablas y columnas](defining-tables-and-columns.md). Para mejorar la extracción, consulte [Estructuración y mejora de la extracción de tablas en DocBits](improving-table-extraction-with-regex.md).

### Eliminar Reglas

Puedes eliminar reglas guardadas utilizando el botón **ELIMINAR REGLAS** si fueron configuradas incorrectamente o si el diseño del documento ha cambiado significativamente.

<mark style="color:red;">**Advertencia**</mark>: Eliminar reglas afecta a todos los documentos con el mismo diseño, incluidos los de otros proveedores que DocBits asigne a ese diseño. Necesitarás **reentrenar la extracción de la tabla desde cero**.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-save-and-delete-rules-delete-rules-es-20261009.png" alt="Diálogo de confirmación que aparece después de hacer clic en Eliminar reglas."><figcaption><p>La eliminación de reglas debe confirmarse.</p></figcaption></figure>

Para iniciar el modo de formación y volver a entrenar la extracción de tablas, consulte [Entrenamiento de campos de línea y tablas](README.md).
