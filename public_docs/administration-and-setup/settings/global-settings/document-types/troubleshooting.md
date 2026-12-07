# Solución de problemas

{% embed url="https://youtu.be/fQUIrp-qz9c" %}
Tutorial de tickets de soporte de DocBits: informa errores, adjunta archivos y obtén ayuda más rápido
{% endembed %}

Situaciones habituales al configurar tipos de documento. Las páginas de ajustes mencionadas en la tabla explican cada área en detalle.

| Síntoma | Qué comprobar |
| --- | --- |
| Un tipo de documento no procesa documentos. | Abra **Ajustes → Procesamiento de documentos → Tipos de documento** y compruebe que el interruptor **Activar** de su tarjeta esté activado. Un tipo personalizado recién creado permanece inactivo hasta que lo active. El interruptor **Extracción** solo selecciona el modo de extracción (Flex o Fix); no activa ni desactiva el tipo. Consulte [Activar o desactivar un tipo de documento](activation.md). |
| Falta un enlace como Reglas de validación, Reglas de transformación, Scripts o E-Doc en la tarjeta. | **Diseños**, **Campos**, **Tablas**, **Entrenamiento de modelos** y **Subtipos de documento** siempre se muestran. Reglas de validación, Reglas de transformación, Scripts, E-Doc y Registros solo aparecen cuando la función correspondiente está activada para el tipo o para la organización. Las reglas de validación personalizadas se activan por tipo de documento bajo el icono de engranaje. Consulte [Tipos de documento](README.md). |
| Un campo no se extrae o se extrae de forma incorrecta. | Compruebe el campo en **Campos** (grupo, nombre técnico, umbrales de OCR y de Match Score). Si el campo se captura mal en el documento de muestra, la causa está en los ajustes del campo o en el modelo entrenado, no en el diseño. Consulte [Campos](fields/README.md) y [Entrenamiento de modelos](model-training/README.md). |
| Falta un campo o una columna en la pantalla de validación. | Compruebe que el campo esté colocado en el diseño (Layout Builder, pestaña **Campos**, filtro **No usado**) y que no esté configurado como oculto. Consulte la [solución de problemas del Layout Manager](layout-manager/troubleshooting.md). |
| Una columna de tabla nueva o modificada no aparece en los documentos existentes. | Los cambios de columnas se aplican a los documentos que se cargan o se reinician después del cambio. Reinicie el documento. Consulte [Columnas de tabla](table-columns/README.md). |
| Los documentos se bloquean por la validación o desaparecieron las comprobaciones de importe integradas. | Mientras las reglas de validación personalizadas estén activadas para un tipo, las comprobaciones de importe integradas se sustituyen por sus reglas. Vuelva a crear las comprobaciones que necesite o revise los registros de reglas. Consulte [Reglas de validación personalizadas](custom-validation-rules.md). |
| Un valor es incorrecto tras la extracción. | Las reglas de transformación corrigen los valores después de la extracción y antes de la validación. Compruebe el orden de las reglas y los registros de reglas. Consulte [Reglas de transformación](transformation-rules/README.md). |
| Apareció un tipo de prueba en la lista. | **Siguiente** en el diálogo de creación guarda el nuevo tipo de inmediato. Evite nombres de prueba en una organización de producción; un tipo personalizado se puede eliminar con el icono de la papelera de su tarjeta (se eliminan sus campos, grupos, tablas y reglas, pero no los documentos existentes); los tipos predeterminados no se pueden eliminar. Consulte [Añadir y editar tipos de documento](adding-editing-document-types.md). |
