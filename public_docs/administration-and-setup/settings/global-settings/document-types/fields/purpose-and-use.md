# Propósito y Uso

La **Configuración de campo** controla, por tipo de documento, cómo se trata cada campo durante el procesamiento y la validación: si debe estar rellenado, si los usuarios pueden verlo o editarlo, si una persona tiene que confirmarlo y qué grado de confianza debe tener el reconocimiento para que un valor se acepte sin advertencia.

Abra la página en **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Campos** en la tarjeta del tipo de documento.

<figure><img src="../../../../../.gitbook/assets/field-settings-page-en-20261031.png" alt="Página de configuración de campo del tipo de documento Factura con los controles deslizantes de reconocimiento en la parte superior y el grupo de campos Detalles de la factura debajo"><figcaption><p>Configuración de campo del tipo de documento Factura: controles deslizantes de reconocimiento en la parte superior y una fila por campo debajo.</p></figcaption></figure>

## Cuándo cambiar la configuración de los campos

* Un valor falta o es erróneo con regularidad y los usuarios no deben poder completar un documento sin él: marque el campo como **Requerido**.
* Un valor debe ser comprobado siempre por una persona, por ejemplo un importe que se paga: utilice **Forzar la validación**.
* Un valor solo se muestra a título informativo o lo rellena un script: utilice **Solo lectura** u **Oculto**.
* Se marcan demasiados campos, o demasiado pocos, con una advertencia de baja confianza o de baja coincidencia: ajuste los umbrales de **OCR** y **Puntuación de coincidencia**.

## Qué debe tener en cuenta

* Un cambio se aplica solo al tipo de documento seleccionado. Los demás tipos de documento conservan su propia configuración.
* Los cambios en las filas de campos se aplican al hacer clic en **Guardar ajustes**. **Restaurar los valores predeterminados**, **Crear campo** y **Crear un nuevo grupo** actúan de inmediato.
* Ajustes como **Requerido** y **Forzar la validación** cambian lo que los usuarios deben hacer antes de que un documento pueda validarse. Compruebe unos cuantos documentos reales después de cada cambio, idealmente primero en una organización de prueba.

Los detalles de cada columna se describen en [Campos](README.md) y [Configuración de Propiedades de Campo](configuring-field-properties-1.md).
