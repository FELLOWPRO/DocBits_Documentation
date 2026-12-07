# Resolución de problemas

Problemas habituales con los campos y cómo encontrar el ajuste que los causa. Todos los ajustes se encuentran en la página **Configuración de campo**: **Configuración → Procesamiento de Documentos → Tipos de Documento** y, a continuación, **Campos** en la tarjeta del tipo de documento.

| Síntoma | Qué comprobar |
| --- | --- |
| Un campo queda vacío tras la extracción | En la fila del campo, compruebe **Utilizar IA**. **No** significa que la extracción por IA no rellena el campo; **Predeterminado** mantiene el comportamiento integrado del campo. |
| Un documento no se puede validar y un campo está marcado como requerido | El campo es **Requerido** y no tiene valor. Rellene el campo o desactive **Requerido** para el tipo de documento si el valor no siempre está presente. |
| Un campo muestra «requiere validación» | **Forzar la validación** está activado para el campo. Un usuario tiene que confirmar el valor en la pantalla de validación. Desactívelo solo si el valor no necesita una comprobación manual. |
| Un campo muestra un mensaje de baja confianza o de baja puntuación de coincidencia | La confianza del reconocimiento está por debajo del umbral de **OCR**, o la coincidencia está por debajo del umbral de **Puntuación de coincidencia** del campo (o de los controles deslizantes predeterminados de la parte superior). Compruebe el valor; reduzca el umbral solo si las advertencias no son útiles. |
| Un campo no se puede editar | **Solo lectura** está activado para el campo. |
| Un campo no se muestra | **Oculto** está activado para el campo. Al activar Oculto también se desactivan Requerido y Forzar la validación. |
| Un cambio no tiene efecto | No se hizo clic en **Guardar ajustes**, o se cambió otro tipo de documento. Los ajustes se guardan por tipo de documento. |
| Muchos campos han cambiado a la vez | La casilla de la cabecera de una columna activa o desactiva esa columna para todos los campos del tipo de documento. Revise las filas antes de guardar, o tenga en cuenta que **Restaurar los valores predeterminados** restablece toda la configuración de campos del tipo de documento de inmediato, sin confirmación. Los controles deslizantes de OCR y Puntuación de coincidencia sobrescriben el valor de todas las filas. |

Para el significado de cada columna, consulte [Campos](README.md) y [Validación y puntuación de coincidencia](setting-validation-and-match-score.md).
