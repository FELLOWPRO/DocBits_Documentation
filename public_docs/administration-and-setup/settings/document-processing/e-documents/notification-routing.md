# Enrutamiento de notificaciones

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-es.png" alt="La página Agentes de notificación de AI Workforce con las cinco rutas de notificación, la sección Avanzado contraída y las tarjetas de Agentes disponibles"><figcaption><p>Enrutamiento de notificaciones: rutas, sección Avanzado y agentes disponibles.</p></figcaption></figure>

Cuando una factura electrónica entrante no supera la validación, DocBits puede notificar el problema al proveedor. El **enrutamiento de notificaciones** le permite decidir qué agente de notificación (un agente de AI Workforce que prepara el mensaje) gestiona cada tipo de hallazgo, de modo que, por ejemplo, los problemas de datos bancarios y los de NIF-IVA reciban cada uno un mensaje adecuado.

Ábralo en **Ajustes** → **Procesamiento de documentos** → **Documentos electrónicos** → **Acciones** (el título de la página es **Agentes de notificación de AI Workforce**). Solo surte efecto cuando **Validar facturas electrónicas entrantes** y **Notificar al proveedor en caso de rechazo** están activados en los [ajustes de Documentos electrónicos](README.md).

Cada hallazgo bloqueante (gravedad error o fatal) activa exactamente un agente: aquel cuyo prefijo de código de hallazgo coincide de forma más específica (el prefijo coincidente más largo). Por ejemplo, un hallazgo con el código `BR-DE-15` lo gestiona la ruta de **Reglas comerciales alemanas** (prefijo `BR-DE-`). Un hallazgo que no coincide con ninguna ruta va al agente de notificación al proveedor predeterminado, de modo que las organizaciones que no configuran nada mantienen el correo estándar al proveedor.

## Rutas de notificación

Elija quién gestiona cada tipo de problema de factura. Todo lo que no figure va al agente predeterminado:

| Ruta | Prefijo de código | Hallazgos que cubre |
| ---- | ----------------- | ------------------- |
| **Reglas comerciales colombianas** | `BR-CO-` | Hallazgos de reglas de negocio con el prefijo `BR-CO-`. |
| **Reglas comerciales alemanas** | `BR-DE-` | Hallazgos de reglas de negocio de XRechnung alemana. |
| **IBAN / comprobaciones de cuenta bancaria** | `VAL-IBAN-` | Hallazgos de datos de pago (suma de control del IBAN, longitud, país). |
| **comprobaciones del número de identificación fiscal (IVA)** | `VAL-VAT-` | Hallazgos sobre el formato del NIF-IVA. |
| **Todo lo demás** | `*` | El respaldo predeterminado para todo lo no coincidente. |

Para cada ruta, elija el agente responsable en el menú desplegable.

* **Finalidad:** el menú desplegable decide qué mensaje recibe el proveedor para ese tipo de problema.
* **Cuándo cambiarlo:** cuando una familia de hallazgos necesita un mensaje más específico que el genérico, por ejemplo una solicitud de una cuenta bancaria corregida para los hallazgos de IBAN.
* **Guardado:** el cambio se guarda de inmediato al seleccionar un agente y aparece un mensaje de confirmación. No hay un botón Guardar aparte.
* **Predeterminado:** todas las rutas usan la notificación al proveedor predeterminada. Al elegir **Estándar (agente predeterminado)** se elimina la ruta, de modo que los hallazgos vuelven al agente predeterminado.
* **Riesgo:** si una ruta apunta al agente equivocado, los proveedores reciben un mensaje que no se corresponde con el problema.

## Avanzado (reglas de código personalizadas)

La sección **Avanzado (reglas de código personalizadas)** está contraída por defecto. Úsela cuando las rutas anteriores sean demasiado generales, por ejemplo para enviar una única regla a un agente concreto.

1. Expanda **Avanzado (reglas de código personalizadas)**.
2. Haga clic en **Agregar ruta personalizada**.
3. En **¿A qué hallazgos se aplican?**, elija una familia de reglas o una regla individual. Solo si necesita un prefijo de código que no figura en la lista, active **Introduzca un prefijo personalizado (experto)** e introduzca el prefijo.
4. Elija el **Agente**.
5. Mantenga **Activado** activado para que la ruta surta efecto. Desactívelo para conservar la ruta sin usarla.
6. Haga clic en **Guardar**.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-es.png" alt="El diálogo Agregar ruta con ¿A qué hallazgos se aplican?, el interruptor del prefijo personalizado, Agente y Activado"><figcaption><p>El diálogo Agregar ruta, abierto desde Avanzado (reglas de código personalizadas).</p></figcaption></figure>

Una ruta personalizada se aplica a todo hallazgo cuyo código empiece por el valor elegido. Cuando coinciden varias rutas, gana el prefijo más largo, de modo que una ruta de una sola regla prevalece sobre una de familia. Un `*` final se ignora y el prefijo `*` por sí solo coincide con todos los hallazgos. Sin rutas personalizadas, la sección muestra «Sin rutas personalizadas.». Las rutas personalizadas se pueden volver a eliminar desde la lista.

{% hint style="warning" %}
Compruebe la asignación antes de cambiarla: si una ruta apunta al agente equivocado, los proveedores reciben un mensaje que no se corresponde con el problema.
{% endhint %}

## Agentes disponibles

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-es.png" alt="Registro de agentes disponibles"><figcaption><p>Registro de solo lectura de los agentes de AI Workforce</p></figcaption></figure>

La sección **Agentes disponibles** es un registro de solo lectura de los agentes de AI Workforce incluidos en su implementación. Cada tarjeta muestra la descripción del agente, el nombre técnico de la tarea y los prefijos de código de hallazgo que el agente gestiona de forma predeterminada:

| Agente | Finalidad | Prefijos predeterminados |
| ------ | --------- | ------------------------ |
| **Notificación de proveedor predeterminado** | Correo genérico de notificación al proveedor con el código de la regla, el nombre del campo y una breve justificación; el agente comodín. | `*` |
| **Bot bancario: correcciones de IBAN/BIC** | Plantilla para hallazgos de datos de pago; solicita al proveedor una cuenta bancaria corregida antes de que se pueda pagar la factura. | `VAL-IBAN-` |
| **Tax Bot — Correcciones de IVA/ID fiscal** | Explica el formato del NIF-IVA específico de cada país y solicita al proveedor una corrección. | `VAL-VAT-` |
| **Bot de cumplimiento — KoSIT / B2G** | Correo centrado en el cumplimiento normativo para los rechazos de Schematron de KoSIT XRechnung y EN 16931; hace referencia a la regla concreta. | `BR-DE-`, `BR-CO-` |
