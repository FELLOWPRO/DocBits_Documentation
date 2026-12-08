# Configuración de validación y versiones aceptadas

Esta página explica el asistente de configuración, las versiones de XRechnung aceptadas y los perfiles de ZUGFeRD / Factur-X aceptados de la página [Validación de facturas electrónicas](./) (**Ajustes → Procesamiento de documentos → Documentos electrónicos → Validación de facturas electrónicas**, pestaña **Normas y políticas**). Solo los administradores de la organización pueden cambiar estos ajustes.

Use estas tarjetas para decidir **qué facturas electrónicas acepta en absoluto** y **con qué rigor las juzga DocBits**. Hacerlo una vez, al principio, evita los dos extremos: rechazar facturas de proveedores que quiere conservar o dejar pasar facturas que su proceso no puede gestionar.

## Configuración de validación

La tarjeta **Configuración de validación** muestra su perfil de validación actual y su estado (por ejemplo **Guardado** y _B2G — Receptor del sector público_). Haga clic en **Editar respuestas** para iniciar el asistente de configuración. El asistente tiene dos pasos: **Configuración** y **Revisar**.

En el paso **Configuración** elige uno de cinco perfiles rápidos:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-es.png" alt="Paso 1 Configuración del asistente de validación con los cinco perfiles rápidos"><figcaption><p>Paso 1 del asistente: los cinco perfiles rápidos.</p></figcaption></figure>

| Perfil rápido | Situación de negocio | Qué establece |
| --- | --- | --- |
| **B2G — Receptor del sector público** | Recibe facturas XRechnung como organismo del sector público alemán. | Las comprobaciones más estrictas, acepta las versiones de XRechnung 2.2 y posteriores y solo el perfil XRECHNUNG, bloquea las facturas no válidas y notifica al proveedor. |
| **B2B nacional — B2B alemán estándar** (**Por defecto**) | Facturas habituales entre empresas en Alemania. | Gravedades estándar (valores predeterminados de KoSIT), acepta XRechnung 2.x y posteriores y los perfiles conformes con EN 16931, no bloquea. |
| **Comercio transfronterizo B2B en la UE** | Facturas de proveedores de otros países de la UE. | Comprobaciones de identificación y de impuestos más estrictas, comprobaciones bancarias relajadas (IBAN no alemanes), no bloquea. |
| **Migración / Pruebas** | Está empezando con las facturas electrónicas y quiere que los proveedores se adapten sin perder facturas. | Toda infracción es solo una advertencia, no se bloquea nada. |
| **Personalizado: responde a preguntas detalladas** | Ninguno de los anteriores encaja. | Parte de la base de B2B nacional y le guía con preguntas detalladas (formato de documento, datos bancarios, impuestos, identificación, comportamiento). |

En el paso **Revisar** ve lo que el validador aplicará después de guardar: las categorías de reglas, las versiones y los perfiles aceptados y el comportamiento de bloqueo y notificación. Seleccione **Save & apply** para activarlo.

{% hint style="warning" %}
El asistente hace más que establecer gravedades. También **sustituye las versiones y perfiles aceptados, el ajuste de bloqueo y el ajuste de notificación al proveedor**, y **sustituye todos los cambios manuales de gravedad** que haya hecho en la [tabla de reglas](validation-rule-severities.md). DocBits muestra una advertencia antes de guardar. Anote antes sus cambios manuales si quiere restaurarlos. Los [informes de validación](validation-report.md) ya guardados no cambian.
{% endhint %}

Si tiene dudas, empiece con **B2B nacional** (no bloquea nada) y active **Bloqueo** por tipo de documento más adelante; consulte [Validación para cada tipo de documento](validation-per-document-type.md).

## Versiones de XRechnung aceptadas

La tarjeta **Versiones aceptadas de XRechnung** enumera las versiones de XRechnung. Cada versión lleva una insignia **actual**, **obsoleto** o **Fin de vida**, su fecha de publicación y una nota. Marque las versiones que acepta y seleccione **Guardar**.

* **Finalidad:** excluir versiones que su proceso o su ERP no pueden gestionar, o que están obsoletas.
* **Efecto:** una factura cuya versión no esté marcada se rechaza antes de cualquier otra comprobación, con el código de hallazgo `VAL-VERSION-NOT-ALLOWED`. Esta comprobación se aplica al tipo de documento Factura.
* **Comparación:** las versiones se comparan por número mayor y menor (por ejemplo, 3.0). Una factura XRechnung no indica el número de parche, por lo que marcar `3.0.2` también acepta las facturas de la familia 3.0.
* **Aceptar todo:** acepta todas las versiones, también las que se añadan más adelante. Se guarda de inmediato, sin **Guardar**. Es el valor predeterminado si nunca ha configurado una política.
* **Al menos una entrada:** no se puede guardar una selección vacía. Si quiere aceptarlo todo, use **Aceptar todo**.
* **Versiones de vista previa** como 4.0 Preview aparecen en la lista, pero sin marcar. Márquelas solo para pruebas con proveedores que ya envían la nueva versión.
* **Riesgo:** si quita una versión que un proveedor sigue enviando, sus facturas se rechazan. Compruebe su base de proveedores antes de desmarcar una versión **current**.

## Perfiles de ZUGFeRD / Factur-X aceptados

La tarjeta **Perfiles ZUGFeRD / Factur-X aceptados** funciona como la de versiones. Los perfiles describen cuántos datos contiene una factura, de mínimo a ampliado:

| Perfil | Significado |
| --- | --- |
| **MINIMUM** | Solo los datos básicos de cabecera. Insignia **no EN 16931**. |
| **BASIC WL** | Datos de cabecera sin líneas de factura. Insignia **no EN 16931**. |
| **BASIC** | Datos de cabecera y líneas de factura. |
| **EN 16931 / COMFORT** | Estándar europeo completo. |
| **EXTENDED** | Estándar más extensiones. |
| **XRECHNUNG (CIUS)** | La variante alemana para el sector público. |

Un documento que declara un perfil fuera de su selección se rechaza con `VAL-PROFILE-NOT-ALLOWED`. Los archivos XRechnung UBL simples no se ven afectados. Seleccione **Aceptar todo** o marque los perfiles y seleccione **Guardar**. Acepte los perfiles que sus proveedores envían realmente y que su proceso puede gestionar. Los perfiles marcados como **no EN 16931** no contienen todos los datos del estándar europeo, por lo que los documentos de estos perfiles pueden requerir completarse manualmente.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-es.png" alt="La tarjeta Configuración de validación y la tarjeta Versiones aceptadas de XRechnung con las casillas de versión"><figcaption><p>Versiones de XRechnung aceptadas.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-es.png" alt="La tarjeta Perfiles ZUGFeRD / Factur-X aceptados con las casillas de perfil"><figcaption><p>Perfiles de ZUGFeRD y Factur-X aceptados.</p></figcaption></figure>

## Gravedades

Cada regla de validación tiene una **gravedad** que decide qué ocurre cuando se activa. Los mismos nombres se muestran en la tarjeta **¿Qué significan estos niveles de gravedad?** de la página:

| Gravedad | Efecto |
| --- | --- |
| **Error fatal** | Detiene la validación de inmediato. No se ejecuta ninguna otra comprobación. Que el documento se bloquee depende además del ajuste **Bloqueo** del tipo de documento. |
| **Error** | El documento se rechaza. Los demás hallazgos del mismo documento se siguen mostrando y se notifica al proveedor si está activado. Con **Bloqueo** desactivado para el tipo de documento, el documento no se detiene. |
| **Advertencia** | Aparece en el informe de validación, pero el documento continúa por el flujo con normalidad. |
| **Información** | Se registra solo a título informativo. No rechaza ni bloquea el documento. |

Siguiente: [Gravedad de las reglas](validation-rule-severities.md) y [Validación para cada tipo de documento](validation-per-document-type.md).
