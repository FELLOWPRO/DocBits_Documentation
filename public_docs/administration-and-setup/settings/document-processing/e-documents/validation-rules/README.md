# Validación de facturas electrónicas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/es.mp4" %}

Si el informe muestra un error pero la factura avanza, revise la opción **Bloqueo** del tipo de documento. Cuando está desactivada, DocBits guarda el resultado y sigue procesando la factura.

[Validación para cada tipo de documento](validation-per-document-type.md) · [Códigos del informe de validación](validation-findings.md)

## Validación de facturas electrónicas con las reglas de KoSIT

En una XRechnung, DocBits comprueba el XML en formato UBL o CII con los esquemas y las reglas de [KoSIT](https://github.com/itplr-kosit/validator-configuration-xrechnung). A las reglas europeas EN 16931 se añaden requisitos alemanes, como la referencia del comprador (`BR-DE-15`).

En ZUGFeRD y Factur-X, DocBits comprueba también el PDF y cómo se adjunta el XML. Un PDF escaneado sin XML de factura sigue el proceso habitual de PDF. DocBits aplica además los controles de su organización, por ejemplo, sobre el IBAN y el redondeo.

**Ajustes → Procesamiento de documentos → Documentos electrónicos → Validación de facturas electrónicas**

Antes de activar el bloqueo, pruebe en un entorno de pruebas una factura correcta y una copia con un error. Desactive los avisos al proveedor y compare los informes. Compruebe qué versión de las reglas se aplicó.

[Las doce preguntas del asistente de validación](validation-questions.md) · [Enrutamiento de notificaciones](../notification-routing.md)

Si aparece `BR-CO-26`, busque el identificador del vendedor en el XML. Si solo figura en el PDF, pida al proveedor que lo incluya en el XML y reenvíe la factura.

[Informe de validación](validation-report.md)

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
