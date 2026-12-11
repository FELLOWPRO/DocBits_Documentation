# Automatizaciones

Una automatización ejecuta una tarea según un calendario, con tu identidad. Describes qué hacer y cuándo, y el asistente de DocBits la ejecuta. El resultado y cualquier aprobación pendiente te llegan como notificaciones arriba a la derecha.

Usos típicos: un informe semanal de certificados que caducan, una lista de los lunes con los contratos que terminan en los próximos 90 días, un resumen de los documentos nuevos de una base de conocimiento.

## La lista de automatizaciones

Abre **Company Brain** → **Automatizaciones**. Cada tarjeta muestra el nombre, la programación, por ejemplo «Cada lun a las 07:00», y el estado:

| Estado | Significado |
| --- | --- |
| **Pausa** | La automatización no se ejecuta por sí sola. |
| **Next** con una hora | La próxima ejecución programada. |
| **Ended** | Una programación única que ya se ejecutó. Ejecútala ahora o cambia la hora de ejecución antes de reanudarla. |

<figure><img src="../../.gitbook/assets/cb-automations-es.png" alt="Pestaña Automatizaciones con tarjetas de programaciones semanales, cada una Cada lun a las 07:00 y marcada como Pausa, y una tarjeta Nueva automatización"><figcaption><p>La lista de automatizaciones. Las programaciones semanales de las plantillas sectoriales empiezan en pausa.</p></figcaption></figure>

Cada tarjeta tiene tres iconos: **ejecutar ahora** (play), **editar** (lápiz) y **eliminar** (papelera). **Ejecutar ahora** pide confirmación e inicia una ejecución adicional sin cambiar la programación.

## Crear una automatización a partir de una frase

1. Elige **Nueva automatización**.
2. Escribe qué hacer y cuándo, por ejemplo: todos los viernes a las 17:00, resume las actualizaciones de esta semana en la base de conocimiento del producto.
3. Elige **Continuar con el asistente**. El asistente convierte el texto en una automatización. Con **Configurar manualmente** rellenas tú los campos.

<figure><img src="../../.gitbook/assets/cb-automation-describe-es.png" alt="Cuadro de diálogo Crea una tarea con el asistente con el campo Descripción de la tarea y los botones Configurar manualmente y Continuar con el asistente"><figcaption><p>El cuadro de diálogo «Crea una tarea con el asistente».</p></figcaption></figure>

## Los campos de una automatización

| Campo | Qué hace |
| --- | --- |
| **Name** | Se muestra en la lista y en las notificaciones. |
| **Task** | Indica qué hacer, qué fuentes usar y cómo presentar el resultado. Nombra los agentes que deben encargarse de partes de la tarea y sus encargos. Nadie vigila una ejecución, así que el asistente no puede hacerte preguntas. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** o un **Custom cron** de cinco campos. Las ejecuciones distan al menos 5 minutos. Se muestra una vista previa de las próximas ejecuciones. |
| **Timezone** | La programación sigue el reloj de esta zona horaria, incluido el cambio de hora de verano. |
| **Access** | **Read only**, **Ask first** o **Auto**. Consulta [Aprobaciones y niveles de acceso](approvals.md). |
| **Conversation** | Cada ejecución inicia una conversación nueva, o todas las ejecuciones comparten una conversación para que el asistente vea las anteriores. |
| **Include the last successful result** | Inicia cada conversación nueva con el último resultado, para resúmenes incrementales. |
| **If the last run is still going** | Qué ocurre cuando toca la siguiente ejecución y la anterior no ha terminado. |
| **Missed runs** | Qué hacer con las ejecuciones perdidas mientras el servicio estaba caído. |
| **Approval wait** | Una ejecución que espera una aprobación más tiempo que este falla. |
| **Max run time** | Una ejecución que dura más se detiene. |
| **Enabled** | Activa o desactiva la programación. |
| **Notify on success** | Notifica también cuando una ejecución termina bien. Los fallos, las aprobaciones pendientes y las pausas automáticas siempre te avisan. |
| **Run model** | El asistente integrado de DocBits ejecuta todas las automatizaciones. Puedes elegir otro modelo de chat o mantener el predeterminado. |

## Automatizaciones de las plantillas sectoriales

Cada plantilla sectorial trae una automatización semanal, por ejemplo un informe de plazos, con la programación «Cada lun a las 07:00». Empieza en **Pausa**. La activas con el campo **Enabled** del editor. El resultado aparece en el historial del asistente. No hay envío por correo electrónico.

## Eliminar una automatización

La papelera detiene una ejecución en curso y elimina las ejecuciones, las conversaciones y las aprobaciones permanentes de la automatización. No se puede deshacer.

## Límites

* Una automatización no hace preguntas a nadie mientras se ejecuta. Los cambios que necesitan aprobación la pausan y te avisan.
* Los informes semanales de las plantillas son una preselección automática, no una lista completa de plazos. Comprueba las fuentes.
* En nuestras pruebas, el resumen semanal se ejecutó correctamente con inicio manual en ocho de las nueve plantillas sectoriales. Comprobamos el resultado en cuanto a éxito y forma, no la corrección de cada línea.
