# Validación de facturas electrónicas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/es.mp4" %}

La página **Validación de facturas electrónicas** controla cómo valida DocBits las facturas electrónicas entrantes, para que las facturas que incumplen el estándar no lleguen sin ser detectadas a su proceso contable. Se basa en el conjunto de reglas oficial **KoSIT XRechnung + ZUGFeRD** y en comprobaciones adicionales de DocBits, y permite ajustar la gravedad de cada regla para su organización. Ábrala en **Ajustes → Procesamiento de documentos → Documentos electrónicos → Validación de facturas electrónicas** (antes llamada _Validation Rules_). El grupo **Documentos electrónicos** de la barra lateral contiene además **Acciones** y **Mapeo del código tributario**.

La página tiene dos pestañas: **Normas y políticas** (todos los ajustes) y **Registro de cambios** (quién cambió qué). Solo los administradores de la organización pueden cambiar estos ajustes.

> Esta página es para **facturas electrónicas** (XRechnung, ZUGFeRD, Factur-X). No es lo mismo que **Data Validation Rules**, que comprueban campos extraídos de documentos.

## Qué hay en esta página

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-es.png" alt="La página Validación de facturas electrónicas, pestaña Normas y políticas, con la tabla Validación para cada tipo de documento y los interruptores Activado y Bloqueo"><figcaption><p>Validación y bloqueo por tipo de documento.</p></figcaption></figure>

La pestaña **Normas y políticas** contiene, de arriba abajo: la tabla **Validación para cada tipo de documento**, la tarjeta **Configuración de validación**, las tarjetas **Versiones aceptadas de XRechnung** y **Perfiles ZUGFeRD / Factur-X aceptados**, la explicación **¿Qué significan estos niveles de gravedad?** y la tabla de reglas con todas las reglas.

| Tema | Qué hace | Para quién |
| ---- | -------- | ---------- |
| [Configuración de la validación y versiones aceptadas](validation-setup.md) | El asistente de configuración, las versiones de XRechnung aceptadas, los perfiles aceptados y qué significa cada gravedad. | Administradores de la organización |
| [Gravedad de las reglas](validation-rule-severities.md) | La tabla de reglas: cambiar la gravedad de cada regla para su organización. | Administradores de la organización |
| [Validación para cada tipo de documento](validation-per-document-type.md) | Activar la validación (**Activado**) y decidir si una comprobación fallida detiene el documento (**Bloqueo**). Cada cambio requiere confirmación. | Administradores de la organización |
| [Registro de cambios](validation-change-log.md) | Cada cambio de los ajustes: cuándo, quién, qué regla, de → a. | Administradores de la organización |
| [La pantalla de error de una factura electrónica rechazada](validation-error-screen.md) | Qué ve cuando sube un XML incorrecto: la explicación, la línea defectuosa y el siguiente paso. | Todos los que procesan facturas |
| [Informe de validación](validation-report.md) | Qué ve un usuario cuando una factura falla: los hallazgos en lenguaje claro. Se abre desde el documento, no desde esta página. | Todos los que procesan facturas |
| [Siguiente paso y rechazar un documento](validation-next-step-and-reject.md) | Qué hacer después de leer el informe, las descargas del informe y **Reject document**. | Todos los que procesan facturas |
