# Enrutamiento de notificaciones

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-es.png" alt="Rutas de notificación"><figcaption><p>Asignación de hallazgos de validación a agentes</p></figcaption></figure>

Cuando una factura electrónica entrante no supera la validación, DocBits puede notificar el problema al proveedor. **Enrutamiento de notificaciones** le permite decidir qué agente de notificación (un agente de AI Workforce que prepara el mensaje) gestiona cada tipo de hallazgo, de modo que, por ejemplo, los problemas de datos bancarios y los de NIF-IVA reciban cada uno un mensaje adecuado.

Ábrala en **Ajustes** → **Procesamiento de documentos** → **Documentos electrónicos** → **Enrutamiento de notificaciones**. Solo surte efecto cuando **Validar facturas electrónicas entrantes** está activado en los [ajustes de Documentos electrónicos](README.md).

Cada hallazgo bloqueante activa exactamente un agente: aquel cuyo prefijo de código de hallazgo coincide de forma más específica (el prefijo coincidente más largo). Por ejemplo, un código de hallazgo que empieza por un prefijo de reglas de negocio alemanas lo gestiona la ruta de **Reglas de negocio alemanas**. Un hallazgo que no coincide con ninguna ruta va al agente de notificación al proveedor predeterminado.

## Rutas de notificación

Elija quién gestiona cada tipo de problema de factura. Todo lo que no figure va al agente predeterminado:

| Ruta | Hallazgos que cubre |
|------|---------------------|
| **Reglas de negocio colombianas** | Hallazgos de reglas de negocio específicas de Colombia. |
| **Reglas de negocio alemanas** | Hallazgos de reglas de negocio específicas de Alemania. |
| **Comprobaciones de IBAN / cuenta bancaria** | Hallazgos de datos de pago (suma de control del IBAN, longitud, país). |
| **Comprobaciones de NIF-IVA** | Hallazgos sobre el formato del NIF-IVA. |
| **Todo lo demás** | El respaldo predeterminado para todo lo no coincidente. |

Para cada ruta, elija el agente responsable en el menú desplegable. **Avanzado (reglas de código personalizadas)** permite enrutar por un código de hallazgo exacto cuando necesita un control más fino que el de las rutas anteriores.

{% hint style="warning" %}
Compruebe la asignación antes de cambiarla: si una ruta apunta al agente equivocado, los proveedores reciben un mensaje que no se corresponde con el problema.
{% endhint %}

## Agentes disponibles

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-es.png" alt="Registro de agentes disponibles"><figcaption><p>Registro de solo lectura de los agentes de AI Workforce</p></figcaption></figure>

La sección **Agentes disponibles** es un registro de solo lectura de los agentes de AI Workforce incluidos en su implementación, por ejemplo:

| Agente | Finalidad |
|--------|-----------|
| **Notificación de proveedor predeterminada** | Correo genérico de notificación al proveedor; el agente comodín cuando ningún agente más específico coincide. |
| **Banking Bot** | Plantilla especializada para hallazgos de datos de pago (correcciones de IBAN/BIC). |
| **Tax Bot** | Notificación al proveedor específica para NIF-IVA. |
| **Compliance Bot** | Agente de notificación para hallazgos relacionados con el cumplimiento normativo. |

Cada agente muestra también los prefijos de código de hallazgo que gestiona de forma predeterminada.
