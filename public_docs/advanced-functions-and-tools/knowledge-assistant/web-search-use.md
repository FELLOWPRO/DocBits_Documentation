# Usar la búsqueda web en el asistente

> En Ajustes, Organización, Funciones ve el estado. Activo significa que la organización permite la función. Con Desactivado, revise los requisitos previos. Aún no disponible significa que no puede activar la función aquí por ahora. En nuestro entorno de prueba, los modelos propios y los servicios MCP estaban activados. La búsqueda web, las fuentes de datos externas, el entorno de código y los canales aún no estaban disponibles. La visualización de un interruptor por sí sola no prueba una conexión utilizable. [Administración](administration.md)

Con la búsqueda web, Company Brain puede consultar **información pública en internet** además de tus propios documentos, por ejemplo la dirección actual de una empresa o el tipo de interés base vigente. Un administrador la activa por organización. Está **desactivada de forma predeterminada**. Esta página es para **usuarios**; los administradores encontrarán los ajustes en [Activar y controlar la búsqueda web](web-search-admin.md).

{% hint style="warning" %}
La búsqueda web es una función de **mejor esfuerzo** («best effort»). Los resultados son enlaces con un breve fragmento de texto de sitios web públicos. No están verificados y no sustituyen una consulta en un registro oficial. Comprueba cada valor en la página a la que apunta el resultado.
{% endhint %}

{% hint style="info" %}
Los ejemplos de esta página son genéricos. Hemos medido el comportamiento descrito aquí en nuestra instalación de pruebas DocBits Local el 28 de noviembre de 2026. Con qué fiabilidad funciona la búsqueda web con tus preguntas y en tu entorno no se trata en esta página.
{% endhint %}

## Cómo es una búsqueda

1. Haces en **Chat** una pregunta que requiere información pública, por ejemplo: «¿Cuál es el domicilio social de este proveedor?»
2. El asistente propone un texto de búsqueda. Si tu administrador no ha activado **Web search without confirmation**, ves el texto con la pregunta «This search text will be sent to the web search:» y eliges **Send** o **Don't send**. Nada sale de DocBits hasta que confirmas.
3. El asistente recibe los resultados y responde con las fuentes que utilizó. Los resultados web son enlaces a páginas públicas.

La pantalla indica que la búsqueda web se ejecuta en el modo Smart Reasoning y está desactivada en Quick Answer. Consulta [Elegir el agente adecuado](choose-the-right-agent.md).

Si tu administrador ha activado **Web search without confirmation**, un texto de búsqueda que procede de tu pregunta se envía sin preguntar. Según el aviso de la pantalla, los textos de búsqueda que el propio asistente ha formulado siguen confirmándose siempre.

## Qué puedes preguntar

* **Comprobar un proveedor:** nombre de la empresa y dirección de un proveedor que quieres comparar con los datos de una factura.
* **Tipos de referencia vigentes:** por ejemplo el tipo de interés base vigente cuando compruebas una cláusula de intereses de demora de tu contrato.

En ambos casos, el resultado web es una **indicación**. Compáralo con la fuente original antes de usarlo.

## Fuentes

Un resultado consiste en un **enlace y un breve fragmento de texto**, no en el texto de la página. El asistente nombra la fuente que utilizó. Por eso, valores como un tipo de interés o un tipo de cambio no siempre forman parte del fragmento. Si falta un valor, el asistente lo dice; abre la página enlazada y lee el valor allí.

Los resultados web son **contenido web no verificado**. Si te fías o no de una fuente es decisión tuya.

## Límites del mejor esfuerzo

* La búsqueda pasa por DocBits **sin clave** y está marcada como **Best effort**: con consultas automatizadas puede bloquearse o ser imprecisa, y entonces una búsqueda no devuelve ningún resultado o uno deficiente.
* Una búsqueda puede no devolver ningún resultado, uno antiguo o uno erróneo. Las páginas pueden bloquear las consultas automatizadas.
* **Como máximo 3 búsquedas por pregunta.** Las búsquedas rechazadas (**Don't send**) no cuentan para las 3, hasta 10 rechazos.

## Qué no funciona

* La búsqueda web **no es una consulta de registro**. Para comprobar el registro mercantil, el número fiscal o el número de IVA, utiliza el registro oficial.
* La búsqueda web **no ofrece asesoramiento jurídico** y no toma decisiones de aprobación ni de pago.
* El asistente no lee sitios web completos; trabaja con enlaces y breves fragmentos.
* **Sin números largos en el texto de búsqueda.** El asistente no puede escribir secuencias de números largas, como números de factura, números de cuenta o IBAN, en un texto de búsqueda. Pregunta sin el número, por ejemplo solo con el nombre de la empresa.

## Mensajes que puedes ver

| Mensaje | Qué significa | Qué hacer |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | El interruptor está desactivado. | Pregunta a tu administrador. |
| The search text contains characters or numbers that are not sent for data protection reasons. | El texto de búsqueda contenía una secuencia de números larga u otros caracteres. | Pregunta sin el número, por ejemplo solo con el nombre de la empresa. |
| The web search was not sent because it was not confirmed. | Elegiste **Don't send** o no confirmaste. | Vuelve a preguntar y confirma el texto de búsqueda. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | El servicio de búsqueda no respondió o no devolvió nada. Esto puede ocurrir con una búsqueda de mejor esfuerzo. | Inténtalo de nuevo más tarde o consulta el valor directamente en el sitio web. |
| Too many web searches in a short time. | El número de búsquedas está limitado. | Espera un momento. |
| Web search is not allowed for this account. | Tu cuenta no puede usarla. | Pregunta a tu administrador. |

Consulta también: [Activar y controlar la búsqueda web](web-search-admin.md), [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md), [Elegir el agente adecuado](choose-the-right-agent.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
