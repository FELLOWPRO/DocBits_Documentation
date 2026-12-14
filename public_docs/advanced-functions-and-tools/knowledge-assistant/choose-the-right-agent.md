# Elegir el agente adecuado

## ¿Qué agente se adapta a mi pregunta?

El proveedor Demo Nord anuncia el fin del suministro de P7. Compras debe aclarar tres cosas hoy. ¿Cuándo termina el suministro? ¿Cuánto está pedido? ¿Qué plantas necesitan sustitución? Elija el agente según la pregunta que quiere responder ahora.

Estas cinco entradas son agentes integrados. La selección del modelo de lenguaje es un ajuste propio. Los agentes propios puede configurarlos por separado para tareas fijas y fuentes de datos.

<figure><img src="../../.gitbook/assets/cb-select-es-choice.png" alt="¿Qué agente se adapta a mi pregunta?"><figcaption><p>¿Qué agente se adapta a mi pregunta?</p></figcaption></figure>

| Su pregunta | Agente en el chat | Lo que usted comprueba |
| --- | --- | --- |
| Encontrar una fecha | [Standard](choose-the-right-agent/standard.md) | Fecha de recepción y fecha de fin de suministro |
| Comparar varios documentos | [Thorough](choose-the-right-agent/thorough.md) | Norma y excepción |
| Comprender un proceso | [Preguntas al wiki](choose-the-right-agent/wiki-questioner.md) | Responsabilidades y pasos de verificación |
| Calcular con tablas | [Analista de datos DocBits](choose-the-right-agent/docbits-data-analyst.md) | Importe y líneas excluidas |
| Seguir dependencias | [Experto en grafo de conocimiento](choose-the-right-agent/knowledge-graph-expert.md) | Conexión y comprobante original |

<figure><img src="../../.gitbook/assets/cb-select-es-menu.png" alt="Entrada en el menú de selección"><figcaption><p>Entrada en el menú de selección</p></figcaption></figure>

En versiones anteriores, las dos primeras entradas pueden llamarse todavía Quick Answer y Smart Reasoning. El orden y los agentes visibles dependen de las funciones habilitadas.

Algunos nombres aparecen en alemán en las capturas. Estas son las equivalencias. **Preguntas al wiki** ↔ Wiki-Fragen · **Analista de datos DocBits** ↔ DocBits Datenanalyst · **Experto en grafo de conocimiento** ↔ Wissensgraph-Experte

## Cómo preparar el ejercicio

[Descargar el paquete de ejercicios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/P7-V57-es.zip)

El ZIP contiene seis PDF ficticios y un archivo CSV. Descomprímalo. Para el primer intento basta K57.pdf. Para comparar los cinco agentes necesita una base de conocimiento de ejercicios propia.

### Inicio rápido con un archivo

Para la pregunta rápida puede subir K57.pdf directamente a un nuevo chat. Para los ejercicios de wiki y grafo, un adjunto por sí solo no es suficiente.

### Archivos

1. Abra las bases de conocimiento en Company Brain. Cree una base de conocimiento basada en documentos y llámela P7 Demo · V57. Utilice un área de pruebas con acceso restringido.
2. Abra los ajustes avanzados antes de subir los archivos. Active la búsqueda RAG para fragmentos de texto y, para el ejercicio de wiki, active además la creación automática de páginas wiki. Para las relaciones siga primero la guía del grafo de conocimiento.
3. Guarde la base de conocimiento. Añada los siete archivos descomprimidos como documentos e inicie el procesamiento. Revise la lista de archivos. Un texto indexable no significa que wiki y grafo estén ya listos.

[Activar el grafo de conocimiento](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-es-index.png" alt="Base de conocimiento y búsqueda"><figcaption><p>Base de conocimiento y búsqueda</p></figcaption></figure>

Abra un chat nuevo. Haga clic bajo el campo de entrada en el agente actual y seleccione el nombre de la tabla. Escriba @V57 y seleccione la base de conocimiento en la lista de resultados. Una sola coincidencia de archivo limita la pregunta a ese archivo.

Antes de enviar, revise el nombre sobre el campo de entrada. Elimine fuentes ajenas con la cruz. Restrinja el acceso adicionalmente mediante los permisos.

Si solo ve archivos individuales, compruebe si se encuentra en la organización correcta y si dispone de permisos de lectura para la base de conocimientos. Seleccione entre los resultados la colección con el icono de carpeta.

## Un caso, cinco perspectivas

La captura muestra una prueba con los originales alemanes de los archivos de ejercicios. En la descarga encontrará la versión en su idioma. Las designaciones de archivo y las cifras se mantienen iguales. La redacción y las localizaciones pueden diferir.

### 1 · [Standard](choose-the-right-agent/standard.md)

¿A qué fecha finaliza según K57 el suministro de P7? Indica la fuente.

<figure><img src="../../.gitbook/assets/cb-select-es-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 confirma la fecha de fin de suministro de P7 el 30.09.2027. El 15.06.2027 es la fecha de recepción del documento. Esta fuente no dice nada sobre P8.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Compara V57, N57 y K57. ¿Cuándo finaliza el suministro de P7 y P8? Justifica ambas fechas.

<figure><img src="../../.gitbook/assets/cb-select-es-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 indica el 31.12.2027. N57 adelanta el final solo para P7 al 30.09.2027. K57 confirma esa fecha. P8 sigue en el 31.12.2027. Compras necesita antes un sustituto para P7.

### 3 · [Preguntas al wiki](choose-the-right-agent/wiki-questioner.md)

¿Cómo se realiza el cambio de proveedor para P7? Muestra las responsabilidades y enlaza las páginas del wiki.

<figure><img src="../../.gitbook/assets/cb-select-es-out3.png" alt="Preguntas al wiki · W57.pdf"><figcaption><p>Preguntas al wiki · W57.pdf</p></figcaption></figure>

Compras registra la rescisión y determina las plantas. El equipo de calidad verifica Z17 y Z18. Si falta una fecha, la solicita por escrito. Solo después de la verificación, la dirección de planta confirma el cambio.

### 4 · [Analista de datos DocBits](choose-the-right-agent/docbits-data-analyst.md)

¿Cuál es el valor neto confirmado para P7 por planta y en total? Multiplica cantidad por precio unitario y excluye las anulaciones.

<figure><img src="../../.gitbook/assets/cb-select-es-out4.png" alt="Analista de datos DocBits · B57.csv · B57.pdf"><figcaption><p>Analista de datos DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Para P7, B01 y B02 en la planta Norte suman 1900 EUR. B03 en la planta Sur da 1200 EUR. El valor neto confirmado es 3100 EUR. B04 está cancelado y B05 pertenece a P8. El importe es un valor de pedido, no una previsión de sobrecostes.

### 5 · [Experto en grafo de conocimiento](choose-the-right-agent/knowledge-graph-expert.md)

¿Qué plantas y líneas están vinculadas a Demo Nord a través de P7? Muestra las relaciones con fuentes.

<figure><img src="../../.gitbook/assets/cb-select-es-out5.png" alt="Experto en grafo de conocimiento · R57.pdf"><figcaption><p>Experto en grafo de conocimiento · R57.pdf</p></figcaption></figure>

Demo Nord suministra P7. La planta Norte usa P7 en L1 y la planta Sur en L2. La planta Oeste usa P8 en L3. El proveedor común por sí solo aún no convierte L3 en una línea afectada.

## Cinco resultados para la entrega

Reúna los cinco resultados verificados en una tabla con fuente, hallazgo, pregunta pendiente y persona responsable. Cambiar de agente en el menú de selección no transfiere automáticamente ninguna tarea. En caso de delegación, revise las llamadas a herramientas y el cierre de cada tarea. Si la función falta, transfiera los resultados manualmente.

```text
Resume exclusivamente los hallazgos verificados sobre el cambio de proveedor. Separa plazos finales, valor de pedido confirmado, líneas afectadas, pruebas faltantes y responsabilidades. Indica la fuente por cada afirmación. Marca lagunas. No lances ningún pedido, aprobación ni mensaje.
```

### Probar dos subtareas en el mismo chat

Seleccione para este ejercicio el segundo agente de la lista. Inicie un nuevo chat. El encargo contiene los datos ya verificados. Con ello prueba la delegación. Para la búsqueda en documentos originales utilice los ejercicios individuales.

```text
Inicia dos subagentes en paralelo con spawn_agent. Utiliza solo estos datos de ejercicio verificados. A revisa las fechas de V57 y N57. B revisa el alcance de R57 y B57. V57 finaliza el 31.12.2027, N57 adelanta P7 al 30.09.2027. R57 menciona P7 en L1 y L2, P8 en L3. El valor confirmado de P7 según B57 es de 3100 EUR. Espera a ambos y resume los resultados para compras en máximo tres frases. Sin envío, sin aprobación. Si no puedes iniciar a ambos subagentes, indica cuál no se ha iniciado. Responde en español en un máximo de tres frases cortas con fuentes.
```

Abra las llamadas a herramientas y busque dos tareas finalizadas. Dos párrafos en la respuesta no son suficientes como prueba. Los roles A y B se aplican a este encargo. Las cinco entradas del menú no se ejecutan automáticamente en conjunto por ello.

<figure><img src="../../.gitbook/assets/cb-select-es-joint.png" alt="Verificar llamadas a herramientas"><figcaption><p>Verificar llamadas a herramientas</p></figcaption></figure>

[Colaboración de varios agentes](multi-agent.md) · [Configurar agentes propios](agents.md) · [Automatizaciones](automations.md) · [Base de conocimiento y búsqueda](knowledge-bases-and-search.md)

## Ahora pruebe usted mismo

Elija para su primer intento un caso con resultado conocido. Sustituya después los archivos de ejercicios por documentos propios autorizados. Compruebe primero un caso con documentos completos y después un caso con una laguna.

[Colaboración de varios agentes · 12](multi-agent-use-cases.md)

## Agentes de las plantillas sectoriales

Los **Custom Agents** de la lista son los agentes de tus plantillas sectoriales (consulta [Plantillas sectoriales](industry-templates/README.md)). Están preparados para los documentos de un sector: cada uno tiene instrucciones fijas y trabaja con las bases de conocimiento de su plantilla. Todos trabajan en varios pasos y usan la búsqueda, la lectura de documentos y el listado de documentos; algunos también pueden hacerte una pregunta. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Al elegir uno, sus bases de conocimiento aparecen como chips encima del campo de entrada. Para preguntas sobre los documentos de tu sector, elige el agente correspondiente en lugar de un agente integrado.

## Elegir las bases de conocimiento

Los agentes integrados están configurados para buscar en todas las bases de conocimiento que puedes leer. Los chips encima del campo de entrada muestran qué bases de conocimiento se usan; puedes quitar una con su **×** para acotar la búsqueda. Menos bases de conocimiento, pero adecuadas, dan respuestas más precisas.

## Wiki y grafo de conocimiento: qué esperar

Los dos agentes especializados solo ayudan en bases de conocimiento que tienen el índice correspondiente. Ocho de las nueve plantillas sectoriales usan la búsqueda de documentos estándar («RAG Search») y no tienen ni Wiki ni grafo de conocimiento. La plantilla **Jurídico y contratos** construye un grafo de conocimiento en su base de conocimiento **Contratos y adendas** (consulta [Jurídico y contratos](industry-templates/legal-and-contracts.md)). La opción Wiki y el ajuste del grafo de conocimiento se ofrecen en los ajustes de la base de conocimiento, y ambos agentes aparecen en la lista de agentes. Hemos probado el Wiki y el grafo de conocimiento en bases de conocimiento de demostración aparte, no de extremo a extremo en las plantillas sectoriales. <!-- docbitsEmbed.ts 187-243: wiki not hidden; graph shown only when the backend reports the graph capability -->
## ¿Qué está habilitado en su entorno?

En Ajustes, Organización, Funciones ve el estado de cada función. Se aplica a su organización y puede diferir de nuestro entorno de prueba.

* **Activo:** la organización permite la función. Por ejemplo, los modelos que haya añadido usted mismo solo se pueden usar mientras la función de modelos propios (**Own models**) esté en **Activo**.
* **Desactivado:** la función se ofrece, pero está desactivada. Revise los requisitos previos; después un administrador puede activarla.
* **Aún no disponible:** la función no se ofrece en su entorno por ahora y no puede activarla.

En nuestro entorno de prueba (comprobado el 14 de diciembre de 2026), los modelos propios y los servicios MCP estaban activados. La búsqueda web, las fuentes de datos externas, el entorno de código y los canales mostraban Aún no disponible. Es un ejemplo, no una promesa: no nos comprometemos con estas funciones ni con un canal o conector concreto para su entorno. Decide lo que se muestra en Ajustes, Organización, Funciones. La visualización de un interruptor por sí sola no prueba una conexión utilizable.

[Administración](administration.md) · [Cómo trabajar con varios agentes](multi-agent.md)

Consulta también: [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md#ask-a-question-and-open-the-source) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
