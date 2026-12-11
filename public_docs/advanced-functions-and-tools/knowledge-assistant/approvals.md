# Aprobaciones y niveles de acceso

El asistente de DocBits puede hacer más que responder. Puede crear un agente, configurar una automatización o rellenar un formulario. Antes de cambiar nada te pregunta, salvo que hayas elegido otra cosa. Esta página explica los tres niveles de acceso y cómo aprobar o rechazar un cambio.

El asistente actúa con tu identidad. Ve y modifica exactamente lo que permite tu rol en el espacio de trabajo. El nivel de acceso solo restringe aún más ese margen y nunca lo amplía.

## Los tres niveles de acceso

| Nivel | Qué hace el asistente |
| --- | --- |
| **Solo lectura** | Mira, pero nunca cambia nada. |
| **Pregunta primero** | Te pregunta antes de cada cambio o eliminación. |
| **Auto** | Hace directamente los cambios recuperables. Sigue preguntando antes de eliminar. |

## Elegir tu nivel

1. Abre **Company Brain** → **Ajustes** y quédate en **My settings**.
2. Abre la pestaña **Assistant**.
3. En **Tus preferencias**, elige el **Nivel de acceso**.

También puedes cambiar el nivel debajo del cuadro de entrada del asistente.

<figure><img src="../../.gitbook/assets/cb-access-level-es.png" alt="Company Brain, Ajustes, pestaña Assistant, My settings: la indicación de que el asistente solo puede hacer lo que tú puedas y el nivel de acceso con las opciones Solo lectura, Pregunta primero y Auto"><figcaption><p>El nivel de acceso en Ajustes, Assistant. En este ejemplo el administrador del espacio de trabajo lo limitó a «Pregunta primero», así que Auto no está disponible.</p></figcaption></figure>

En la misma página eliges desde dónde se abre el asistente (**Punto de entrada**: **borde de página** o **Solo paleta de comandos**) y su **Disposición** (**Atracado** o **Flotante**). La paleta de comandos abre el asistente en cualquier momento.

### El tope fijado por tu administrador

Un administrador del espacio de trabajo fija el **Nivel de acceso más alto** que pueden elegir los miembros, en **Espacio de trabajo**, en la misma página. Si tu administrador lo limitó a «Pregunta primero», **Auto** no está disponible y la página lo indica. Con el tope **Solo lectura**, el asistente no cambia nada en el espacio de trabajo. Los administradores también pueden dar al asistente un nombre que ven todos los miembros (**Nombre del asistente**).

## Aprobar o rechazar un cambio

En el nivel **Pregunta primero**, un cambio se detiene y el chat muestra una tarjeta de aprobación con el título **Approval** o **Needs your review**. La tarjeta indica qué quiere hacer el asistente y con qué argumentos.

* **Approve & run** ejecuta el cambio.
* **Reject** lo descarta.
* **Allow this for the rest of the conversation** aprueba el mismo tipo de cambio durante la conversación actual.

Varias solicitudes abiertas aparecen una tras otra en una barra con **Previous** y **Next**. Una solicitud que nadie responde queda esperando en segundo plano. Puedes responder más tarde.

## Aprobaciones en automatizaciones

Una automatización se ejecuta sin ti, así que no puede hacer preguntas. En el nivel **Pregunta primero**, cada cambio detiene la ejecución y te notifica («Automation needs approval»). En el nivel **Auto**, los cambios reversibles se ejecutan directamente, y las eliminaciones y acciones similares siguen deteniendo la ejecución. En el nivel **Solo lectura**, la automatización solo lee.

* El campo **Approval wait** limita cuánto espera una ejecución. Una ejecución que sigue esperando pasado ese tiempo falla.
* Las **Standing approvals** enumeran las llamadas que permitiste para ejecuciones posteriores. Cada una cubre recursos concretos. Caducan cuando cambian la configuración de agentes de la automatización, tu rol o el tope de acceso, cuando expiran o cuando pasan mucho tiempo sin usarse. Las herramientas que siempre necesitan aprobación nunca aparecen ahí.

Consulta [Automatizaciones](automations.md).

## Qué no cubren las aprobaciones

Una aprobación controla los cambios que hace el asistente. No comprueba si una respuesta es correcta. Abre la fuente de cada respuesta antes de actuar. Consulta [Chat con fuentes](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->
