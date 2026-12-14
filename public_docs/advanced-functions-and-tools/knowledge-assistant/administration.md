# Administración

En Ajustes, Organización, Funciones ves el estado de cada función. **Activado:** la organización permite la función. **Desactivado:** la función se ofrece, pero está desactivada; revisa los requisitos previos y después un administrador puede activarla. **Aún no disponible:** la función no se ofrece por ahora en tu entorno y no se puede activar. [Cómo trabajar con varios agentes](multi-agent.md)

Esta página es para administradores. Enumera todo lo que configuras para Company Brain y dónde encontrarlo. Los miembros sin derechos de administrador usan el Chat, las bases de conocimiento y los agentes que tú proporcionas.

## Activar Company Brain

1. Abre **Settings** → **Module** → **Document Integration**.
2. Busca la tarjeta **Company Brain** y actívala.

La entrada **Company Brain** aparece entonces en el menú de la izquierda. La tarjeta también indica dónde están las funciones: «The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions.» Un botón abre esos ajustes.

## La pestaña Organisation

Todo lo demás que configuras para toda la organización está en **Company Brain** → **Ajustes** → **Organisation**. Solo los administradores ven esta pestaña. **My settings**, a su lado, contiene tus ajustes personales. Consulta [Aprobaciones y niveles de acceso](approvals.md).

La pestaña tiene tres partes: **Model Settings**, **Plantillas de la industria** y **Functions**.

### Model Settings

La lista muestra los modelos de tu organización por tipo: **Chat**, **Embedding**, **ReRank** y **Vision**. Los modelos estándar de DocBits son **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** y **DocBits Reranker**. Con **Add Model** puedes añadir un modelo propio. Un modelo propio vale para toda la organización, incluidas todas las suborganizaciones. Todos los miembros pueden usarlo y nadie puede leer la clave. Las preguntas y el contenido de los documentos van al proveedor de ese modelo.

### Plantillas de la industria

Nueve tarjetas, una por sector. **Encender** crea tres bases de conocimiento y tres agentes para toda tu organización. **Switch off** elimina de nuevo los agentes. Las bases de conocimiento y los documentos se conservan. Consulta [Plantillas sectoriales](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-es.png" alt="Sección Plantillas de la industria con las tarjetas Construcción, productos químicos, Eléctrico, Comercio, Alimento, Ciencias de la vida, Ingeniería Mecánica, Legal and contracts y Transporte, cada una con la indicación Agentes 3 y 3 bases de conocimiento y un botón Encender"><figcaption><p>Las nueve plantillas sectoriales. Las tarjetas de las plantillas desactivadas ofrecen Encender.</p></figcaption></figure>

### Functions

Algunas funciones envían datos fuera de DocBits o se ejecutan fuera de tu organización. Cada una está desactivada hasta que la activas, y el ajuste vale para toda la organización, incluidas todas las suborganizaciones. Las funciones se configuran solo aquí, no en los ajustes del módulo.

<figure><img src="../../.gitbook/assets/cb-functions-es.png" alt="Sección Functions con interruptores para Web search, Web search without confirmation, Import from web addresses, Data sources y otras funciones"><figcaption><p>Las funciones de Company Brain. Cada interruptor vale para toda la organización.</p></figcaption></figure>

| Función | Qué hace |
| --- | --- |
| **Búsqueda web** (Web search) | El asistente puede buscar en internet. Los textos de búsqueda salen de DocBits. Consulta [Activar y controlar la búsqueda web](web-search-admin.md). |
| **Búsqueda web sin confirmación** (Web search without confirmation) | Un texto de búsqueda que procede de la propia pregunta se envía sin preguntar. Requiere que la búsqueda web esté activada. |
| **Importación desde direcciones web** (Import from web addresses) | Se pueden añadir a las bases de conocimiento páginas de direcciones web. DocBits obtiene esas direcciones de internet. |
| **Fuentes de datos** (Data sources) | Conecta servicios externos como fuente de documentos. Se intercambian datos con esos servicios. |
| **Entorno aislado de código** (Code sandbox) | El asistente ejecuta código de programa en un entorno aislado y puede crear archivos con él. |
| **Habilidades** (Skills) | Instala y ejecuta capacidades adicionales para el asistente. Proceden de fuentes externas. Requiere el code sandbox. |
| **Navegador local** (Local browser) | El asistente puede controlar un navegador de un ordenador conectado y abrir páginas web en él. |
| **Memoria** (Memory) | El asistente recuerda detalles sobre las personas entre conversaciones y los almacena. |
| **Entrada de voz** (Voice input) | La entrada hablada se envía a un servicio de voz y se convierte en texto. |
| **Modelos propios** (Own models) | Usa tus propios modelos de IA con tu propia clave. |
| **Canales** (Channels) | Hace que el asistente sea accesible desde fuera, por ejemplo mediante servicios de chat. |
| **Servicios MCP** (MCP services) | Servicios de herramientas externos a los que el asistente puede llamar. Las preguntas y los datos se envían a esos servicios. |
| **Imágenes y documentos con fotografías** (Images and documents with pictures) | Las imágenes de las preguntas y de los documentos se envían al servicio de IA de la plataforma para describirlas. Las fotos pueden mostrar personas. |
| **Grafo de conocimiento** (Knowledge graph) | Las entidades y relaciones se extraen de los documentos con el modelo de IA y se almacenan con la base de conocimiento. Necesario para las partes de contratos y las preguntas sobre el grafo. Consulta [Grafo de conocimiento](knowledge-graph.md). |
| **Importación automática de documentos de DocBits** (Automatic import of DocBits documents) | Los documentos de los tipos elegidos se copian en una base de conocimiento cuando alcanzan el estado elegido. Al eliminar un documento en DocBits se elimina la copia. |
| **Invoice processing times** | El asistente puede consultar adónde fueron los días de una factura. Consulta [Configurar los tiempos de procesamiento de facturas](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | El asistente compara factura, pedido, recepción de mercancías y conocimiento de embarque línea por línea. Solo lectura. Consulta [Configurar la conciliación de unidades de medida](uom-reconcile-setup.md). |
| **Supply chain investigations** | Cinco herramientas de investigación sobre cambios de pedido, recepción de mercancías, vencimientos, conciliación y calidad de proveedores. Solo investigación, sin contabilizaciones. |

Algunos interruptores muestran **Aún no disponible.** en tu entorno. Esa función no se ofrece allí. Los modelos que hayas añadido solo se pueden usar mientras **Modelos propios** (Own models) esté en **Activado**. No prometemos la búsqueda web, los canales, el entorno aislado de código, las fuentes de datos ni un canal o conector concreto para tu entorno; la pantalla Funciones muestra lo que tu organización puede usar. En nuestro entorno de desarrollo, **Modelos propios** mostraba en la última comprobación **Activado**, mientras que **Búsqueda web** (Web search), **Canales** (Channels), **Entorno aislado de código** (Code sandbox) y **Fuentes de datos** (Data sources) mostraban **Aún no disponible.**

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Suborganizaciones

Una base de conocimiento pertenece a una suborganización. Así se mantienen separados los documentos y las respuestas entre las unidades de una misma organización.

* En la organización principal puedes leer y asignar, pero no se puede crear ni cargar nada. Crea las bases de conocimiento y carga los documentos en una suborganización.
* Las bases de conocimiento sin suborganización llevan la marca **Organisation-wide** y son de solo lectura en la vista de la suborganización. El aviso «organisation-wide knowledge bases without a sub-organisation, read-only in this view» tiene el botón **Assign**. Una tarjeta ofrece **Assign to sub-organisation**.
* Los agentes y las automatizaciones siguen la misma asignación. Un miembro ve las bases de conocimiento, los agentes y las automatizaciones de la suborganización en la que trabaja.
* Las funciones y las plantillas valen para toda la organización, incluidas todas las suborganizaciones.

## Roles

* **Administrator:** activa y desactiva el módulo, las plantillas sectoriales y las funciones, y fija el tope del nivel de acceso.
* **Contributor (rol predeterminado de los miembros):** carga, edita y elimina sus propias bases de conocimiento y crea otras nuevas.
* **Viewer:** lee y pregunta. Cargar, editar, eliminar, crear y descargar están bloqueados.

## Lista de comprobación para empezar

1. Activa **Company Brain** en **Settings** → **Module** → **Document Integration**.
2. Abre **Company Brain** → **Ajustes** → **Organisation** y activa la plantilla de tu sector.
3. Decide qué funciones necesitas. Deja el resto desactivado.
4. Comprueba el **Nivel de acceso más alto** en **Ajustes**, pestaña **Assistant**.
5. Crea o elige una suborganización y carga los primeros documentos.
6. Haz tres preguntas cuyas respuestas conozcas y una sobre algo que no esté en los documentos.
