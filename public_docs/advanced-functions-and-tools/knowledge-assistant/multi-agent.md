# Cómo trabajar con varios agentes

[¿Qué agente se adapta a mi pregunta?](choose-the-right-agent.md)

[12 casos prácticos con varios agentes](multi-agent-use-cases.md)

## ¿Qué documentos faltan para mayo?

Compras tiene un certificado con fecha de caducidad. Control de Calidad tiene un certificado de material sin fecha. Quien solo busca documentos caducados pasa por alto la segunda consulta. Revise ambos certificados por separado y dé al equipo una lista común para la conversación con el proveedor.

[Ruta de aprendizaje y documentos de ejemplo](knowledge-transfer.md)

## Así trabajan dos agentes en la misma pregunta

1. Descargue el paquete de ejercicios en la ruta de aprendizaje. Abra la carpeta 02. Lea P7, Z17 y Z18. Compruebe en la ficha técnica si se requieren ambos certificados.
2. Configure el agente personal P7 Check en modo detallado, como en la ruta de aprendizaje. Limite su base de conocimiento a los tres archivos de ejercicio. Abra un chat nuevo y seleccione P7 Check.
3. Copie este encargo en el chat. Los dos roles valen solo para este encargo. No necesita dos cuentas de usuario adicionales.

> Inicia dos subagentes en paralelo con spawn_agent. Entrega a ambos solo los datos de ejercicio de este encargo. Compras revisa Z17, Calidad revisa Z18. P7 requiere ambos certificados. Z17 es válido hasta el 30.04.2027. Z18 no contiene fecha. La fecha de referencia es el 01.05.2027. Espera ambos resultados. Muestra por certificado fuente, hallazgo y consulta. Solo lectura. Sin aprobación y sin envío. Si falta la delegación, indícalo expresamente.

<figure><img src="../../.gitbook/assets/cb-team-work-es.png" alt="La tarea en el chat antes de enviarla"><figcaption><p>La tarea en el chat antes de enviarla</p></figcaption></figure>

Abra las llamadas a herramientas. En la prueba, dos tareas se ejecutaron a la vez. Compruebe si ambas están completadas. Dos encabezados en la respuesta por sí solos no prueban una delegación.

Si no aparecen subtareas, revise el modo y la disponibilidad para su agente. También puede abrir dos chats separados y combinar usted mismo los dos hallazgos con sus fuentes.

## ¿Qué debe preguntar el equipo al proveedor?

Z17 era válido hasta el 30 de abril. El 1 de mayo ya había caducado. Compras solicita un certificado actual. En Z18 falta la fecha. Control de Calidad pregunta para qué período es válido el certificado. El agente ha preparado las preguntas. El envío y la decisión quedan en el equipo.

En la segunda prueba en alemán solo indicamos la fecha de consulta y los nombres de los documentos. P7 Check encontró la fecha de vencimiento en Z17.pdf y dejó pendiente la validez de Z18.

Abra los PDF y compruebe los pasajes citados. Los datos también estaban en el encargo. Para un segundo intento, omita la fecha y el hallazgo en el encargo. ¿El agente da los mismos resultados a partir de los PDF? A continuación, elimine Z18 de una copia de ejercicio separada. Ahora la respuesta debe distinguir entre documento faltante y fecha faltante.

## ¿Cuándo vale la pena dividir?

Para un solo plazo, el chat suele bastar. Divida una tarea cuando los participantes evalúen distintos justificantes. Compruebe en la prueba piloto cuántos puntos abiertos tuvo que registrar una persona y cuánto duró la revisión, incluida la verificación de fuentes.

## Otros casos para su equipo

### Licitación

El equipo comercial lee el pliego de condiciones. El equipo técnico contrasta los requisitos con las fichas técnicas. Anote para cada partida el valor exigido, el valor documentado y la diferencia. ¿Qué debe aclarar antes de presentar la oferta?

### Cambio de turno

Mantenimiento busca el número de serie en el registro de averías. El almacén de repuestos compara la lista de piezas y la nota de conversión. Si aparece un tipo de junta nuevo, el turno de mañana recibe ambos números de pieza y el lugar donde está documentado el cambio.

### Despacho legal

Una tarea recopila reclamaciones y reservas de la carta de la otra parte, la segunda compara la nota interna. Use la carpeta 04. Separe la oferta y el límite interno de negociación. Solo la persona responsable decide qué comunica el despacho al exterior.

### Red de sucursales

Un agente lee los contratos de mantenimiento de las sedes, el otro los informes de servicio. Conecte ambas listas por sede y número de instalación. ¿Dónde se cobró un desplazamiento que según el contrato ya está incluido en el precio?

### Relevo en servicio al cliente

Pida a una compañera con experiencia que describa un caso difícil. Un agente recopila nombres antiguos de productos del acta de traspaso verificada. Un segundo busca las excepciones en el contrato. Entregue los documentos de la carpeta 01 a un sustituto. ¿Entiende sin ayuda por qué primero debe pedir el número de serie?

## ¿Qué debe recordar Company Brain?

Para cada revisión desea una tabla breve. Este deseo pertenece a su memoria personal. La validez de Z17 pertenece a la base de conocimiento aprobada. Así un sustituto puede verificar el certificado sin depender de su perfil.

1. Abra Ajustes, luego Mis ajustes y Mi memoria. Compruebe si la memoria está activa para la organización, el espacio de trabajo y usted personalmente. Compruebe también si el agente tiene la memoria desactivada.
2. Pruebe una preferencia inofensiva. Escriba en el chat: «Recuerda que en las revisiones quiero ver primero las preguntas abiertas como tabla.» Compruebe la entrada guardada. Confirme las sugerencias solo cuando sean correctas.
3. Abra un chat nuevo con la misma cuenta. Pregunte por los puntos abiertos de P7. Controle la presentación. Edite o elimine después la entrada de prueba en Mi memoria. Una respuesta adecuada por sí sola no prueba el almacenamiento.

Los datos de perfil y las preferencias activos pueden influir en cada respuesta. Los datos y las tareas en curso se consultan cuando las preguntas coinciden. Una entrada archivada puede seguir apareciendo en la lista. Con respuestas desactualizadas, revise también las fuentes y abra un chat nuevo.

La administración decide si se guardan solo datos explícitos o si las conversaciones se resumen automáticamente. Con la búsqueda semántica activada, una pregunta formulada de otra manera también puede coincidir. Según la configuración, los recuerdos ya influyen en la búsqueda y en el orden de los resultados.

<figure><img src="../../.gitbook/assets/cb-team-memo-es.png" alt="Gestión de la memoria en el espacio de trabajo de prueba. Los cambios en el espacio de trabajo afectan a todos los miembros."><figcaption><p>Gestión de la memoria en el espacio de trabajo de prueba. Los cambios en el espacio de trabajo afectan a todos los miembros.</p></figcaption></figure>

## ¿Qué fuente encaja con la tarea?

### Revisión puntual

Adjunte el archivo actual en el chat. En un escaneo, abra la página original y compare cifras y unidades. Con una imagen sin texto legible, compruebe si el procesamiento de imágenes está disponible. En el chat pudimos seleccionar PDF, DOCX, XLSX, PPTX, CSV, TXT, Markdown, HTML, JSON, XML, JPG, PNG y XMind, entre otros. Antes de importar muchos archivos, pruebe uno. Para un mapa mental, pregunte por una rama y el tema del que depende. Compare ambos con el original.

### Conocimiento compartido

Guarde las versiones aprobadas como PDF o Word en una base de conocimiento. Mantenga separados el original y el añadido. Use una FAQ para respuestas recurrentes y revisadas editorialmente.

### Tablas

En Excel o CSV, describa filas, claves, unidades y celdas vacías. Ejemplo para la lista de mantenimiento: una fila por instalación. El número de sede conserva los ceros iniciales. Una fecha de revisión vacía significa desconocida.

### Fuentes externas

Compruebe en Ajustes, Organización, Funciones el estado de las fuentes de datos. Una importación de URL habilitada toma páginas web individuales. No implica una sincronización continua.

Si su entorno ofrece la conexión correspondiente, sirven Confluence para instrucciones de trabajo aprobadas, GitLab para documentación técnica, Notion para notas de proyecto y RSS para avisos de cambios. En nuestro entorno de prueba, las fuentes de datos externas aún no estaban disponibles.

Empiece con una carpeta de prueba compartida y permisos de lectura. Cambie una frase en la fuente. Tras la sincronización, compruebe si se encuentra la frase nueva y si la versión antigua sigue siendo reconocible. Pruebe también con una cuenta sin acceso. Si la sincronización no se produce, use una exportación con fecha y nombre a una persona responsable.

## ¿Qué está habilitado en su entorno?

En Ajustes, Organización, Funciones ve el estado de cada función. Se aplica a su organización y puede diferir de nuestro entorno de prueba.

* **Activo:** la organización permite la función. Por ejemplo, los modelos que haya añadido usted mismo solo se pueden usar mientras la función de modelos propios (**Own models**) esté en **Activo**.
* **Desactivado:** la función se ofrece, pero está desactivada. Revise los requisitos previos; después un administrador puede activarla.
* **Aún no disponible:** la función no se ofrece en su entorno por ahora y no puede activarla.

En nuestro entorno de prueba (comprobado el 14 de diciembre de 2026), los modelos propios y los servicios MCP estaban activados. La búsqueda web, las fuentes de datos externas, el entorno de código y los canales mostraban Aún no disponible. Es un ejemplo, no una promesa: no nos comprometemos con estas funciones ni con un canal o conector concreto para su entorno. Decide lo que se muestra en Ajustes, Organización, Funciones. La visualización de un interruptor por sí sola no prueba una conexión utilizable.

Un canal determina dónde alguien hace una pregunta. Una fuente de datos aporta el material para la respuesta. Mediante un servicio MCP, un agente puede llamar a una herramienta externa. Esto no significa automáticamente que programas externos puedan acceder a Company Brain.

[Administración](administration.md)
