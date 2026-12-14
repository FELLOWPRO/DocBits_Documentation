# Qué puede y qué no puede hacer

Company Brain es una **herramienta de investigación con fuentes**. Encuentra lo que hay en tus documentos y muestra dónde. No sustituye ni la comprobación en la fuente ni una decisión profesional, jurídica o de aseguramiento de la calidad. Especialmente en química, ciencias de la vida y mercancías peligrosas: **abre la fuente y lee tú mismo el pasaje antes de cada decisión.**

Nuestras pruebas utilizaron documentos de demostración inventados, breves y limpios (30 por sector en ocho sectores; diez contratos de prueba para Jurídico y contratos). La mayoría se ejecutó en una instalación de pruebas aparte en noviembre de 2026. En el entorno de desarrollo actual comprobamos además las pantallas, una pregunta de ejemplo con su vista previa de la fuente, las plantillas sectoriales y la lista de documentos. La eliminación de documentos, los roles, la separación de organizaciones y el procesamiento de las cargas no se volvieron a probar allí. Cómo funciona el asistente con tus documentos solo puede mostrarlo una prueba piloto con tus propios documentos.

Etiquetas utilizadas a continuación:

* **Proven in test (probado en las pruebas):** observado así en nuestras pruebas (noviembre de 2026).
* **Known limitation (limitación conocida):** se aplica hoy; lo indicamos de forma explícita.

## Respuestas

| Afirmación | Etiqueta |
| --- | --- |
| Las respuestas proceden de tus documentos cargados e indican el documento. Un clic abre el lugar donde se encontró la respuesta. En las pruebas, el asistente indicó la fuente en las preguntas con respuesta, con dos excepciones individuales que no se repitieron. | Proven in test |
| En unas 650 preguntas de prueba, 654 de 656 se respondieron correctamente a través de la interfaz de programación y 143 de 144 en el navegador. Los fallos fueron un número de página desplazado en una unidad, una respuesta sin referencia de fuente y una pregunta de diferencia débil. Es un resultado con documentos de demostración breves, no una promesa para tus documentos. | Proven in test |
| Un modelo de lenguaje puede equivocarse. En los números que afectan a dinero, seguridad o plazos, abre la fuente. | Known limitation |
| Si falta un dato, el asistente dice «no está en los documentos» (88 de 88 preguntas de prueba de este tipo sin un valor inventado). Esto significa: no está en los documentos cargados, no: no existe. En ese caso pueden aparecer referencias de fuente; son documentos que se comprobaron, no una prueba. | Proven in test |
| Ante contradicciones entre dos versiones, el asistente nombra la más reciente y señala la anterior; ante dos valores distintos, nombra ambos con sus fuentes. | Proven in test |
| Preguntas de vigencia: si un documento caducado lleva él mismo la nota «valid», la respuesta a veces se matiza. Con la adición «Responde con sí o no e indica la fecha de validez.» fue clara en los casos que comprobamos. | Proven in test |
| Las preguntas de cálculo entre varios documentos (diferencia de dos valores) se respondieron correctamente en la prueba. Una pregunta de diferencia sobre un número de sección, que no es una cantidad, no. | Proven in test |
| Los totales, las listas y los filtros sobre muchos documentos («todas las facturas abiertas por encima de 10.000 EUR») proceden del panel de DocBits y de los campos extraídos, no de Company Brain. | Known limitation |
| Company Brain no toma decisiones ni ofrece asesoramiento jurídico. Aprobar, pagar y valorar sigue siendo cosa de tus especialistas. No es un archivo; los originales permanecen en tu archivo o sistema de gestión documental. | Known limitation |
| Company Brain no es un sistema validado. Para usos GxP, por ejemplo en ciencias de la vida, utilízalo solo como ayuda de consulta, no como base validada para decisiones. | Known limitation |

## Documentos y formatos

| Afirmación | Etiqueta |
| --- | --- |
| Se leyeron PDF, PDF escaneados, Word, Excel, Markdown, texto y fotos (como texto) y se respondió con una fuente. La vista previa de la fuente funciona con estos formatos; en Excel no se resalta la fila y en las imágenes el texto no se confirma. | Proven in test |
| Los archivos de correo electrónico (.eml) y los archivos XML se rechazan al cargarlos. La importación por dirección web está desactivada. | Known limitation |
| El tiempo de procesamiento fue de 8 a 23 segundos por documento en archivos pequeños (de 2 a 137 KB). No medimos tiempos con archivos grandes. | Proven in test |
| La pantalla indica un máximo de 50 MB por archivo. No probamos archivos de ese tamaño ni muchos archivos grandes a la vez. | Known limitation |
| Volumen: probamos con 30 documentos por conjunto de bases de conocimiento. No probamos bases de conocimiento con cientos o miles de documentos. | Known limitation |
| Los contratos largos y con muchas cláusulas, la correspondencia, la escritura a mano, los sellos y las copias de mala calidad no están probados; compruébalos aquí con la fuente. | Known limitation |
| La descripción breve automática de los documentos Excel y CSV a veces falla. El contenido se lee igualmente y responde a preguntas. | Known limitation |

<a href="#pdf-tables" id="pdf-tables"></a>

## Tablas en PDF

| Afirmación | Etiqueta |
| --- | --- |
| Las tablas de los PDF se leen **fila por fila**. En nuestras pruebas, las preguntas sobre una sola entrada, el valor más alto y el más bajo y el número de filas de una tabla de resumen fueron correctas. Las celdas combinadas, varias tablas en una página y las tablas que abarcan varias páginas no están probadas; comprueba allí los valores en la vista previa. | Known limitation |

## Escaneos

| Afirmación | Etiqueta |
| --- | --- |
| Los PDF escaneados se leen mediante reconocimiento de texto y después se pueden buscar. Esto se aplica a escaneos impresos, limpios y a página completa. | Proven in test |
| Sin reconocimiento de texto accesible, un escaneo se queda sin texto; el documento acaba entonces con un mensaje de error en lugar de quedarse colgado. Una imagen que cubre solo parte de la página no se trata como escaneo. | Proven in test |
| Comprueba con la fuente la escritura a mano, los sellos y las copias de mala calidad. | Known limitation |

## Números de página

| Afirmación | Etiqueta |
| --- | --- |
| En documentos largos (unas 30 páginas), el número de página fue correcto en las diez preguntas de la ejecución repetida; en la primera ejecución una estaba desplazada una página. Un número de página no está garantizado: confirma la página en la vista previa. | Known limitation |

## Imágenes y galería

| Afirmación | Etiqueta |
| --- | --- |
| La galería muestra solo las imágenes **incrustadas en documentos** (por ejemplo en PDF o Word), y solo si el procesamiento de imágenes está activado. Las fotos y los escaneos cargados por sí solos no aparecen allí. | Known limitation |
| Las descripciones de las imágenes de la galería están actualmente vacías («No caption»); buscar texto de descripción en la galería no devuelve nada. | Known limitation |
| Las fotos cargadas por sí solas se leen mediante reconocimiento de texto. Las preguntas sobre el texto escrito en la foto fueron correctas en 24 de 24 ejecuciones. El asistente no valora el contenido de la imagen (por ejemplo «¿Está dañado el palé?»). | Proven in test |
| En versiones de prueba anteriores, la carga de una foto en pantalla estaba bloqueada hasta que el procesamiento de imágenes estaba activado. No lo hemos vuelto a comprobar en la versión actual. Las fotos pueden leerse como texto. | Known limitation |

## Organizaciones, permisos y datos

| Afirmación | Etiqueta |
| --- | --- |
| Cada organización tiene su propio espacio. Una segunda organización no obtuvo acceso a la base de conocimiento, los documentos, la descarga ni los asistentes de la primera. | Proven in test |
| Roles: quien solo puede leer (Viewer) no puede cargar, modificar, eliminar ni descargar. Los miembros tienen de forma predeterminada derechos de Contributor. | Proven in test |
| Los documentos eliminados dejan de aparecer en las respuestas; se libera el almacenamiento. | Proven in test |
| **Las suborganizaciones están separadas.** Una base de conocimiento pertenece a las suborganizaciones que tienen acceso a ella, y cada documento pertenece exactamente a una suborganización. Un usuario que trabaja en una suborganización ve los datos de esa suborganización y los datos de toda la organización, no los de otra suborganización; cada suborganización lee y modifica solo sus propios documentos. La vista **CROSS** muestra todas las suborganizaciones. Es de solo lectura y los chats siguen siendo privados; para crear una base de conocimiento o cargar documentos eliges primero una suborganización. Esto se deduce del programa y de sus comprobaciones automatizadas de aislamiento. No lo hemos probado de extremo a extremo en un entorno real, así que compruébalo en una prueba piloto antes de almacenar documentos confidenciales. | Known limitation |
| Existe una cuota de almacenamiento por organización; si se supera, se rechaza la carga. | Proven in test |

Las preguntas sobre el lugar de procesamiento, el modelo de lenguaje utilizado y los contratos de encargo de tratamiento de datos se responden para tu entorno, de forma vinculante, en tu oferta. Esta documentación no hace ninguna afirmación al respecto.

## Idioma

| Afirmación | Etiqueta |
| --- | --- |
| Se probaron alemán, inglés y francés. En todas las pruebas el idioma de la respuesta siguió al de la pregunta, incluso cuando el documento estaba escrito en otro idioma. Esto **no está garantizado**; si hace falta, indica en la pregunta el idioma deseado. No probamos otros idiomas. | Proven in test |
| Las pantallas siguen el idioma de tu usuario de DocBits. Comprobamos inglés y alemán. En versiones de prueba anteriores, algunos mensajes aparecían en chino. | Known limitation |

## Funcionamiento y funciones

| Afirmación | Etiqueta |
| --- | --- |
| Guardar el tamaño de sección en los ajustes de la base de conocimiento no funcionó de forma fiable en nuestras pruebas; no lo hemos vuelto a comprobar en la versión actual. | Known limitation |
| Los diagramas Mermaid de los documentos Markdown no se dibujan. | Known limitation |
| En pantalla no se pueden mover documentos entre bases de conocimiento; entre carpetas de una misma base de conocimiento sí. | Known limitation |
| La copia de una base de conocimiento tiene el mismo nombre que el original. | Known limitation |
| Documentos de DocBits (facturas, albaranes, contratos) como fuente de conocimiento sin volver a cargarlos (**From DocBits**): la transferencia se verificó a través de la interfaz para desarrolladores y el panel de selección existe. No añadimos documentos mediante el panel. Todas las personas que pueden abrir la base de conocimiento pueden leer el contenido añadido. | Known limitation |
| El resumen semanal (Automations) está desactivado de forma predeterminada, entrega su resultado en el historial del asistente y no envía ningún correo electrónico. En las pruebas se ejecutó con inicio manual en ocho de las nueve plantillas sectoriales. | Proven in test |
| Las herramientas que requieren iniciar sesión en un servicio externo no permiten por ahora iniciar sesión en Company Brain. | Known limitation |
| El grafo de conocimiento forma parte de la plantilla sectorial Jurídico y contratos. Se probó en bases de conocimiento de demostración aparte; los diez contratos de prueba de la plantilla tienen resultados esperados, pero todavía no una prueba de aceptación completa. | Known limitation |

## Tiempos de respuesta

| Afirmación | Etiqueta |
| --- | --- |
| El tiempo de respuesta fue de 6 a 9 segundos de media, con respuestas individuales de hasta 25 segundos (varias pruebas se ejecutaron al mismo tiempo). Las preguntas sobre contradicciones tardaron más (de 11 a 15 segundos). Ninguna respuesta tardó más de 60 segundos. | Proven in test |
## ¿Qué está habilitado en su entorno?

En Ajustes, Organización, Funciones ve el estado de cada función. Se aplica a su organización y puede diferir de nuestro entorno de prueba.

* **Activo:** la organización permite la función. Por ejemplo, los modelos que haya añadido usted mismo solo se pueden usar mientras la función de modelos propios (**Own models**) esté en **Activo**.
* **Desactivado:** la función se ofrece, pero está desactivada. Revise los requisitos previos; después un administrador puede activarla.
* **Aún no disponible:** la función no se ofrece en su entorno por ahora y no puede activarla.

En nuestro entorno de prueba (comprobado el 14 de diciembre de 2026), los modelos propios y los servicios MCP estaban activados. La búsqueda web, las fuentes de datos externas, el entorno de código y los canales mostraban Aún no disponible. Es un ejemplo, no una promesa: no nos comprometemos con estas funciones ni con un canal o conector concreto para su entorno. Decide lo que se muestra en Ajustes, Organización, Funciones. La visualización de un interruptor por sí sola no prueba una conexión utilizable.

[Administración](administration.md) · [Cómo trabajar con varios agentes](multi-agent.md)

## No probado (no es posible hacer ninguna afirmación)

* Carga desde varias organizaciones a la vez, importaciones muy grandes, cargas en paralelo de archivos de más de 20 MB.
* Descarga de más de 200 documentos o de volúmenes muy grandes.
* Comportamiento cuando falla el servicio de resumen o de embeddings durante un cambio de texto.

Consulta también: [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) y [Solución de problemas](troubleshooting.md).
