# Company Brain para transporte, aduanas y piezas de aviación

El transportista pregunta cuándo notó alguien el daño. Pide la observación del envío CMR-2602-1062. Abre la carta de porte y encuentra «pallet tipped». La anotación documenta el daño. La responsabilidad sigue abierta.

[Del chat a una lista de comprobación semanal con RAG, wiki, graph y un agente propio: vídeo y tres archivos de práctica](../README.md)

## Dos palabras sobre una carta de porte

**¿Qué demuestra la anotación en la carta de porte?**

El vídeo muestra «Palé volcado». Compruebe el texto original en la carta de porte antes de responder al transportista. La anotación por sí sola no determina quién es responsable.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/e7d47f8b8eaa/es.mp4" %}

[Ver con subtítulos en español](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/4296e67247c259d7/index.html?v=company-brain-transport) · [Descargar el vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/e7d47f8b8eaa/es.mp4)

[Crear una base de conocimiento](../set-up-a-knowledge-base.md) · [Configurar un agente](../agents.md) · [Los nueve vídeos del sector](README.md)

## Más ejemplos de los documentos de demostración

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demostración con datos inventados · Inglés · 1:32 min · Full HD_

[Vídeo en inglés con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Descargar el vídeo en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
Los ejemplos de esta página utilizan **datos de demostración inventados**: 30 documentos ficticios para este sector. Los nombres de empresas, los números de documento y los valores son inventados.
{% endhint %}

## Qué ofrece la plantilla

Un administrador activa la plantilla de este sector en **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Consulta [Tareas y dónde encontrarlas](../tasks-and-where-to-find-them.md#switch-on-an-industry-template-administrator). La tarjeta muestra entonces «On · 3 agents · 3 knowledge bases».

**Bases de conocimiento** (en ellas cargas tus documentos):

* Contratos de transporte y siniestros (alemán: Frachtverträge und Schadensfälle)
* Aduanas y mercancías peligrosas (alemán: Zoll und Gefahrgut)
* Aviación: piezas y liberaciones (alemán: Luftfahrt: Teile und Freigaben)

**Agentes** (eliges uno en Chat):

* Asistente de daños en el transporte CMR (alemán: Frachtschaden-Assistent CMR)
* Control de comprobantes (alemán: Nachweis-Wächter)
* Verificador del origen de piezas (alemán: Teile-Herkunftsprüfer)

Los nombres y las descripciones vienen con la plantilla. Se crean en el idioma de la persona que la activa; aquí se muestra entre paréntesis el nombre en alemán. Los mismos nombres aparecen en **Knowledge Base** y en la selección de agentes del Chat.

## Preguntas de ejemplo del conjunto de demostración

| Pregunta | Respuesta |
| --- | --- |
| ¿Qué matrícula del vehículo y qué observación de daños constan para el envío CMR-2602-1062? | Matrícula XX-NR 4471, observación de daños «pallet tipped», con la carta de porte como fuente. |
| ¿Hay afirmaciones contradictorias sobre la masa bruta de la declaración de aduanas ZA-2609-9833? | Sí: 17.478 kg en el original y 8.194 kg en la copia. El asistente nombra ambos archivos y señala que se contradicen. |
| ¿Sigue vigente hoy (23 de noviembre de 2026) el certificado de liberación PN-2607-5726? | El documento indica válido hasta el 8 de junio de 2025. El asistente indica la fecha, señala el conflicto con el estado y deja la decisión en tus manos. |

Puedes preguntar en alemán, inglés o francés. En nuestras pruebas la respuesta siguió el idioma de la pregunta, con independencia del idioma del documento.

## Qué queda en tus manos

* **Comprobación:** cada respuesta indica su fuente. Ábrela y lee el pasaje antes de actuar. Si algo no está en tus documentos, el asistente dice «no está en los documentos».
* **Control:** la plantilla está desactivada hasta que tu administrador la activa. Al desactivarla se eliminan los asistentes; tus documentos se conservan.
* **Separación:** los documentos y las respuestas están separados por organización.
* **Decisión:** el asistente consulta y compara. Aprobar, pagar y valorar sigue siendo cosa de tus especialistas. No ofrece asesoramiento jurídico.

## No probado con el conjunto de demostración

La redacción de una carta de reclamación por daños y la comparación de pedido, albarán y certificado de liberación de piezas no se probaron con el conjunto de demostración. El asistente no ofrece asesoramiento jurídico, no asume ninguna responsabilidad y no libera ninguna pieza.

Cómo funciona el asistente con tus documentos, por ejemplo contratos largos, escritura a mano, sellos o copias de mala calidad, solo puede mostrarlo una prueba piloto con tus propios documentos. Consulta [Qué puede y qué no puede hacer](../what-it-can-and-cannot-do.md).
