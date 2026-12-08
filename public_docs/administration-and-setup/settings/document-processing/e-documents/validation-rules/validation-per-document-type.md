# Validación para cada tipo de documento

Los administradores deciden para cada tipo de documento si DocBits valida las facturas electrónicas entrantes y si una comprobación fallida bloquea el documento. Cada cambio se confirma y se escribe en el [registro de cambios](validation-change-log.md).

> Solo los **administradores de la organización** pueden cambiar estos ajustes.

## La tabla

Vaya a **Ajustes → Procesamiento de documentos → Documentos electrónicos → E-Invoice Validation**. La pestaña **Normas y políticas** empieza con la tabla **Validation for each document type**.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-es-20261104.png" alt="Validación y bloqueo por tipo de documento"><figcaption><p>La tabla con los interruptores Activado y Bloqueo.</p></figcaption></figure>

La tabla tiene cuatro columnas: **Document Type**, **Activado**, **Bloqueo** y **Accepted Versions And Profiles**. Los tipos de documento se muestran con su nombre visible, por ejemplo Invoice o Credit Note.

| Interruptor | Qué hace |
| --- | --- |
| **Activado** | DocBits valida cada factura electrónica entrante de este tipo de documento y guarda un [informe de validación](validation-report.md). |
| **Bloqueo** | Un hallazgo que es un error detiene el documento. Recibe el estado **Error**. Con el bloqueo desactivado, DocBits guarda el informe y el documento continúa. Solo puede activar **Bloqueo** cuando **Activado** está activado. |

Ambos interruptores muestran **On** u **Off**. La columna **Accepted Versions And Profiles** muestra las versiones de XRechnung y los perfiles de ZUGFeRD / Factur-X aceptados que se aplican al tipo de documento, según se definen en [Configuración de validación y versiones aceptadas](validation-setup.md). Si un tipo de documento tiene ajustes de subtipo, la tabla muestra junto a él la nota «Subtype settings override this policy.».

Cuándo cambiarlo: active **Activado** para los tipos de documento que llegan con regularidad como facturas electrónicas. Active **Bloqueo** cuando confíe en las reglas y quiera detener las facturas no válidas antes de que lleguen a su proceso. Riesgo de **Bloqueo**: las facturas con un error no se procesan hasta que se corrigen o se rechazan, así que empiece con **Bloqueo** desactivado si tiene dudas (véase **Migration / Testing** en el asistente de configuración).

## Cambiar un ajuste

1. Seleccione el interruptor que quiere cambiar.
2. DocBits muestra **Confirm validation change** con el tipo de documento y el cambio, por ejemplo _Invoice: Bloqueo → On_, y una línea que indica qué ocurre, por ejemplo «New documents of this type are checked.».

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-es.png" alt="El diálogo Confirm validation change"><figcaption><p>Cada cambio requiere confirmación</p></figcaption></figure>

3. Lea la nota: **Los informes ya guardados no se modifican.** El cambio solo se aplica a las nuevas comprobaciones, también cuando se reinicia el procesamiento de un documento.
4. Seleccione **Confirm change**, o **Cancel** para mantener el ajuste anterior.

Si no tiene el permiso, DocBits muestra un mensaje indicando que se necesita un administrador de la organización y no cambia nada.

## Páginas relacionadas

* [Validación de facturas electrónicas](./)
* [Registro de cambios](validation-change-log.md)
* [Configuración de validación y versiones aceptadas](validation-setup.md)
* [Informe de validación](validation-report.md)
* [Activar o desactivar la validación de facturas electrónicas](../#activar-o-desactivar-la-validacion-de-facturas-electronicas)
