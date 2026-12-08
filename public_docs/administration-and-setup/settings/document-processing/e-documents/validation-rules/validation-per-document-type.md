# Validación para cada tipo de documento

Los administradores deciden para cada tipo de documento si DocBits valida las facturas electrónicas entrantes y si una comprobación fallida bloquea el documento. Cada cambio se confirma y se escribe en el [registro de cambios](validation-change-log.md).

> Solo los **administradores de la organización** pueden cambiar estos ajustes.

## La tabla

Vaya a **Ajustes → Procesamiento de documentos → Documentos electrónicos → Validación de facturas electrónicas**. La pestaña **Normas y políticas** empieza con la tabla **Validación para cada tipo de documento**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-es.png" alt="La tabla Validación para cada tipo de documento con los interruptores Activado y Bloqueo y las versiones y perfiles aceptados de la fila Invoice"><figcaption><p>La tabla con los interruptores Activado y Bloqueo.</p></figcaption></figure>

La tabla tiene cuatro columnas: **Tipo De Documento**, **Activado**, **Bloqueo** y **Versiones Y Perfiles Aceptados**. Los tipos de documento se muestran con su nombre visible, por ejemplo Invoice o Credit Note.

| Interruptor | Qué hace |
| --- | --- |
| **Activado** | DocBits valida cada factura electrónica entrante de este tipo de documento y guarda un [informe de validación](validation-report.md). |
| **Bloqueo** | Un hallazgo que es un error detiene el documento. Recibe el estado **Error**. Con el bloqueo desactivado, DocBits guarda el informe y el documento continúa. Solo puede activar **Bloqueo** cuando **Activado** está activado. |

Ambos interruptores muestran **Activado** o **Apagado**. La columna **Versiones Y Perfiles Aceptados** muestra las versiones de XRechnung y los perfiles de ZUGFeRD / Factur-X aceptados que se aplican al tipo de documento, según se definen en [Configuración de validación y versiones aceptadas](validation-setup.md). Si un tipo de documento tiene ajustes de subtipo, la tabla muestra junto a él la nota «La configuración del subtipo anula esta política.».

Cuándo cambiarlo: active **Activado** para los tipos de documento que llegan con regularidad como facturas electrónicas. Active **Bloqueo** cuando confíe en las reglas y quiera detener las facturas no válidas antes de que lleguen a su proceso. Riesgo de **Bloqueo**: las facturas con un error no se procesan hasta que se corrigen o se rechazan, así que empiece con **Bloqueo** desactivado si tiene dudas (véase **Migración / Pruebas** en el asistente de configuración).

## Cambiar un ajuste

1. Seleccione el interruptor que quiere cambiar.
2. DocBits muestra **Confirmar el cambio de validación** con el tipo de documento y el cambio, por ejemplo _Invoice: Bloqueo → Apagado_, y una línea que indica qué ocurre, por ejemplo «Los documentos con errores ya no se bloquean. El informe se sigue guardando.».

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207-es.png" alt="El diálogo Confirmar el cambio de validación para Invoice: Bloqueo a Apagado, con los botones Cancelar y Confirmar cambio"><figcaption><p>Cada cambio requiere confirmación</p></figcaption></figure>

3. Lea la nota: **Los informes ya guardados no se modifican.** El cambio solo se aplica a las nuevas comprobaciones, también cuando se reinicia el procesamiento de un documento.
4. Seleccione **Confirmar cambio**, o **Cancelar** para mantener el ajuste anterior.

Si no tiene el permiso, DocBits muestra un mensaje indicando que se necesita un administrador de la organización y no cambia nada.

## Páginas relacionadas

* [Validación de facturas electrónicas](./)
* [Registro de cambios](validation-change-log.md)
* [Configuración de validación y versiones aceptadas](validation-setup.md)
* [Informe de validación](validation-report.md)
* [Activar o desactivar la validación de facturas electrónicas](../#activar-o-desactivar-la-validacion-de-facturas-electronicas)
