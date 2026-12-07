# Solución de problemas

## Solución de problemas comunes&#x20;

### Los campos no coinciden con los documentos escaneados:

* Compare el diseño con el documento de ejemplo: abra el diseño en el **Creador de diseño** y utilice **Documento** sobre el lienzo para mostrar el documento escaneado junto a los campos.
* Compruebe que el campo que ve en el lienzo es el campo que busca. Selecciónelo y lea el **Nombre del campo** en gris del panel **Propiedades**: dos campos pueden tener etiquetas parecidas, y el nombre técnico es el que se captura.
* Compruebe que el campo está colocado donde la gente lo espera. **Estructura** muestra el diseño como un árbol en el orden en que aparece en el documento; seleccione una fila para seleccionar el mismo elemento en el lienzo y arrastre grupos y campos en el lienzo para reordenarlos.
* Si falta un campo en la pantalla, abra **Campos**, cambie el filtro a **No usado** y arrastre el campo al grupo al que pertenece.

### Un campo no se puede introducir o no es visible en el documento:

* Seleccione el campo y compruebe sus **Propiedades**: **Solo lectura** mantiene el campo visible pero no editable, **Oculto** lo mantiene fuera del diseño. Ambos se establecen por diseño, de modo que el mismo campo puede comportarse de forma distinta en las pantallas de validación, aprobación, rechazo y revisión.
* El **ancho del elemento** decide qué parte de la fila ocupa un campo: el 25, 33, 50, 66, 75 o 100 % del ancho.

### Los datos no se extraen correctamente:

* El Creador de diseño solo decide qué campos se muestran y en qué orden. La extracción, el OCR y la coincidencia se configuran en el propio campo: vaya a **Configuración → Procesamiento de Documentos → Tipos de Documento**, localice el tipo de documento y seleccione **Campos**.
* Compruebe la calidad de la captura en el documento de ejemplo de la vista previa de **Documento** antes de cambiar el diseño: un campo que se captura mal ahí es un problema de configuración del campo o del modelo, no del diseño.

### Validación de datos defectuosa:

* Las reglas de validación no forman parte del diseño. Compruébelas en la configuración de **Reglas de validación** del tipo de documento y en la configuración de **Campos** del campo afectado.
* En el diseño, **Solo lectura**, **Oculto** y una **Etiqueta** solo cambian lo que ve el usuario; no pueden hacer que un valor sea válido o no válido.

### El diseño no se puede guardar:

* Un cuadro de diálogo enumera lo que está mal: el diseño no tiene nombre, un campo se utiliza dos veces, un grupo está vacío o un campo ya no existe en la configuración de Campos del tipo de documento. Seleccione una entrada para saltar al elemento y corregirlo. Para los campos que faltan, **Remove missing fields (and save)** elimina los elementos afectados y guarda; después vuelva a colocar el campo con su nuevo nombre. Consulte [Guardar y aplicar cambios](save-and-apply-changes.md).
* **Guardar** aparece atenuado mientras no haya cambiado nada. Un diseño de **Configuración predeterminada del sistema** no tiene botón **Guardar**: clónelo primero.

### Un cambio de diseño no llega a los documentos:

* Seleccione **Guardar** en la cabecera del Creador de diseño: un diseño solo se almacena cuando lo guarda.
* Cada pantalla tiene sus propios diseños y sus propias reglas: las pestañas **Validación de campos**, **Aprobación**, **Rechazar** y **Revisar** contienen diseños independientes, de modo que una regla de la pantalla de aprobación nunca cambia la pantalla de validación.
* Compruebe que el documento recibe realmente este diseño. Abra **Reglas de selección** de la pantalla y fíjese en la regla que coincide con el origen del documento: las reglas se evalúan por prioridad y gana la primera que coincide. La fila **RETROCEDER** es el diseño que se utiliza cuando ninguna regla coincide.
* El diseño de **Configuración predeterminada del sistema** se puede consultar pero no modificar. Seleccione **Clon** en su tarjeta, edite la copia y haga que una regla de selección apunte a ella.

### Los diseños de documentos resultan confusos o ineficientes:

* Agrupe los campos relacionados en lugar de enumerarlo todo en un único bloque y ponga primero, dentro de cada grupo, los campos que la gente necesita antes.
* Mantenga uno junto a otro los campos que van juntos con el **ancho del elemento** y utilice el **Índice de pestañas** para fijar el orden en que el teclado recorre los campos.
* Utilice la vista **Tabla** del lienzo para las líneas de detalle: una tabla de líneas larga se lee mejor si las columnas importantes van primero.
