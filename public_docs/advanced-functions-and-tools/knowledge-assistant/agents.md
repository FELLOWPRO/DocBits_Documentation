# Agentes

[12 casos prácticos con varios agentes](multi-agent-use-cases.md)

[Cómo trabajar con varios agentes](multi-agent.md)

Un agente es un especialista con instrucciones fijas y bases de conocimiento fijas. Lo eliges en **Chat** y el mismo agente puede ejecutarse en una automatización. Company Brain trae agentes integrados, las plantillas sectoriales añaden tres más cada una y puedes crear los tuyos.

## La lista de agentes

Abre **Company Brain** → **Agentes**. Las pestañas **Todo**, **Sembrado de estrellas**, **Reciente** y **Espacio de trabajo** filtran la lista. Las tarjetas están agrupadas:

* **Incorporado:** los agentes que vienen con Company Brain: **Standard**, **Thorough**, **Wiki Questioner** y **DocBits Data Analyst**. [Elegir el agente adecuado](choose-the-right-agent.md) explica en qué se diferencian.
* **Creado por mí:** tus propios agentes.
* **Espacio de trabajo · Otros miembros:** agentes de tus compañeros y de las plantillas sectoriales.

<figure><img src="../../.gitbook/assets/cb-agents-es.png" alt="Pestaña Agentes con los botones Crear agente y Crear con asistente, los filtros Todo, Sembrado de estrellas, Reciente y Espacio de trabajo, y tarjetas de los agentes integrados"><figcaption><p>La lista de agentes con los agentes integrados.</p></figcaption></figure>

Cada tarjeta muestra el nombre, una descripción breve, quién puede usar el agente (por ejemplo **Organisation-wide**) e iconos de lo que puede usar, como bases de conocimiento.

## Describir un agente en una frase

1. Elige **Crear con asistente**.
2. Escribe a quién sirve el agente y qué debe hacer. El campo admite hasta 2000 caracteres. La indicación en pantalla da un ejemplo: un agente de soporte que responde preguntas sobre productos con nuestra base de conocimiento, cita las fuentes y reconoce la información que falta.
3. Elige **Continuar con el asistente**. El asistente elige los recursos y crea el agente. Con **Configurar manualmente** lo rellenas todo tú.

<figure><img src="../../.gitbook/assets/cb-agent-describe-es.png" alt="Cuadro de diálogo Describe a tu agente con el campo Descripción de la tarea y los botones Configurar manualmente y Continuar con el asistente"><figcaption><p>El cuadro de diálogo «Describe a tu agente».</p></figcaption></figure>

Comprueba el resultado antes de fiarte de él. Abre el agente nuevo y revisa las bases de conocimiento y las instrucciones que eligió el asistente. Cambia lo que no encaje.

## Crear un agente a mano

Elige **Crear agente**. El editor tiene estas secciones:

| Sección | Qué configuras |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** o **Thorough**), **Agent Type** (un ajuste preestablecido que rellena las instrucciones, la lista de herramientas y las bases de conocimiento recomendadas), **Name**, **Description** y **Long-term Memory**. |
| **Prompts** | Las instrucciones del agente. |
| **Conversation** | Cómo mantiene el agente una conversación. |
| **Question suggestions** | Preguntas sugeridas al empezar un chat. |
| **Knowledge Base** | De qué bases de conocimiento lee el agente. |
| **Tools** | Qué herramientas puede usar el agente. |

Escribe las instrucciones de modo que el agente indique la fuente de cada valor y responda «no está en los documentos» cuando falte un valor. Los agentes de las plantillas sectoriales siguen estas reglas y pueden servirte de modelo.

## Varios agentes en una misma tarea

Puedes nombrar varios agentes y sus encargos en una sola tarea. El asistente de DocBits entrega cada parte al agente nombrado, y los agentes trabajan con sus propios modelos y bases de conocimiento. Por ejemplo: «Pregunta al agente Consulta de cláusulas por el plazo de preaviso del contrato X y al agente Partes del contrato por todas las partes del contrato. Después resume ambas respuestas en una sola con las fuentes.»

Esto funciona en un chat y en una automatización. En una automatización no eliges un agente en un campo: nombras los agentes en el texto de la tarea. Consulta [Automatizaciones](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Quién puede usar un agente

Con **Organisation-wide**, un agente es visible para todas las personas de la organización. En una suborganización ves los agentes de esa suborganización. Consulta [Administración](administration.md#sub-organizations).

## Consejos

* Dale al agente un nombre claro y una descripción que diga para qué documentos sirve. Tus compañeros eligen según la descripción.
* Un agente, una tarea. Crea un segundo agente en lugar de añadir una segunda tarea al primero.
* Empieza con **Standard**. Cambia a **Thorough** cuando las respuestas exijan comparaciones entre documentos.
