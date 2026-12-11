# Company Brain para jurídico y contratos

¿Qué contratos tiene una parte, cuándo terminan y qué dice la cláusula 7? La respuesta llega con el lugar del contrato, y el departamento de contratos la comprueba allí.

{% hint style="info" %}
Los ejemplos de esta página utilizan **datos de demostración inventados**: diez contratos ficticios. Los nombres de empresas, los números de contrato y las fechas son inventados.
{% endhint %}

## Qué ofrece la plantilla

Un administrador activa la plantilla en **Company Brain** → **Ajustes** → **Organisation** → **Plantillas de la industria**. Consulta [Administración](../administration.md). La tarjeta muestra entonces «On · 3 agents · 3 knowledge bases».

**Bases de conocimiento** (en ellas cargas tus documentos):

* Contratos y adendas (alemán: Verträge und Nachträge): contratos firmados o aprobados. Carga solo versiones finales, sin borradores. Esta base de conocimiento construye el grafo de conocimiento con las partes del contrato, la duración y el plazo de preaviso.
* Notificaciones y correspondencia (alemán: Kündigungen und Schriftverkehr): notificaciones de rescisión, recordatorios y cartas sobre contratos. Pon el número de contrato, la fecha y el remitente en el nombre del archivo o en la primera línea.
* Modelos de contrato y políticas (alemán: Vertragsmuster und Richtlinien): modelos, módulos de cláusulas y políticas internas, con número de versión. Un modelo solo se aplica donde un contrato se remite a él.

**Agentes** (eliges uno en Chat):

* Partes del contrato (alemán: Vertragsparteien-Auskunft): quién es parte de qué contrato y qué contratos tiene una parte. Usa el grafo de conocimiento y muestra la fuente.
* Consulta de cláusulas (alemán: Klausel-Auskunft): encuentra cláusulas en contratos y modelos y las cita literalmente con el apartado y el documento. El contrato prevalece sobre el modelo. No da ninguna interpretación.
* Control de plazos de contratos (alemán: Fristenwächter Verträge): da el fin de la duración y el plazo de preaviso solo a partir del contrato. Cada lunes a las 07:00 enumera los contratos que terminan en los próximos 90 días y señala los contratos que la correspondencia ya rescindió. La automatización se crea en **Pausa**. Consulta [Automatizaciones](../automations.md).

Los nombres y las descripciones se crean en el idioma de la persona que activa la plantilla.

## Activa primero el grafo de conocimiento

La base de conocimiento **Contratos y adendas** construye un grafo de conocimiento. Para ello, un administrador debe activar la función **Knowledge graph** en **Company Brain** → **Ajustes** → **Organisation** → **Functions**. Consulta [Grafo de conocimiento](../knowledge-graph.md).

* El grafo se construye solo con los documentos que se leen después de activar la función. Vuelve a cargar los contratos que ya estén en DocBits.
* Sin la función, el agente **Partes del contrato** no tiene ningún grafo que consultar. Activa la función antes de cargar los contratos.
* Las fechas se almacenan como año-mes-día, para poder ordenar y filtrar los plazos.
* Un contrato sin fecha de fin no tiene ninguna entrada «termina el» en el grafo.

## Preguntas de ejemplo del conjunto de demostración

La plantilla incluye diez contratos ficticios (contratos de alquiler, mantenimiento, suministro marco, licencia de software, servicios, leasing, confidencialidad, seguro, cooperación y consultoría) y un archivo con los resultados esperados.

| Pregunta | Respuesta esperada |
| --- | --- |
| ¿Qué contratos vencen en 2027? (Control de plazos de contratos) | Cinco de los diez: los contratos de alquiler, mantenimiento, licencia de software, seguro y cooperación. |
| ¿En qué contratos es parte Feldmark Getränke KG? (Partes del contrato) | Cinco contratos: alquiler, mantenimiento, suministro marco, leasing y seguro. |
| ¿Quiénes son las partes del contrato de cooperación KV-2026-019? (Partes del contrato) | Tres: Nordlicht Lagerhaus GmbH, Rollgut Leasing AG y Spedition Wiesengrund GmbH. |
| ¿Cuándo termina el contrato de consultoría BV-2026-061? (Control de plazos de contratos) | De duración indefinida. No hay fecha de fin en los documentos. |

Las respuestas son los valores escritos en los documentos de prueba. Todavía no se ha completado una prueba de aceptación completa de estas preguntas.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## Qué queda en tus manos

* **Comprobación:** cada respuesta indica su fuente. Ábrela y lee la cláusula antes de actuar. Si algo no está en tus documentos, el agente dice «no está en los documentos».
* **Control:** la plantilla está desactivada hasta que tu administrador la activa. Al desactivarla se eliminan los agentes. Tus documentos y bases de conocimiento se conservan.
* **Separación:** los documentos y las respuestas están separados por organización.
* **Decisión:** los agentes consultan y comparan. **No dan asesoramiento jurídico.** No se calcula la última fecha posible de rescisión: los agentes nombran el fin de la duración y el plazo de preaviso a partir del contrato y remiten a las condiciones del contrato. Decide el departamento jurídico.
* **Lista de plazos:** la lista semanal es una preselección automática, no una lista completa de plazos.

## No probado con el conjunto de demostración

Cómo funciona la plantilla con tus contratos, por ejemplo contratos largos, escaneos, escritura a mano o adendas con redacción poco habitual, solo puede mostrarlo una prueba piloto con tus propios documentos. Consulta [Qué puede y qué no puede hacer](../what-it-can-and-cannot-do.md).
