# Ruta de aprendizaje · Transmitir el conocimiento

[12 casos prácticos con varios agentes](multi-agent-use-cases.md)

[Cómo trabajar con varios agentes](multi-agent.md)

## Cuando se va la compañera con más experiencia

El viernes la jefa de servicio se jubila. El lunes un cliente pregunta cuándo puede esperar una respuesta sobre la «Siete Azul». La nueva compañera no conoce ni el apodo ni la excepción del contrato de servicio.

DocBits puede leer la referencia y el precio de una factura. Este cliente quiere saber cuándo recibirá una respuesta. Hay que identificar la máquina por su apodo, encontrar el anexo correcto y comprobar qué dato falta en el aviso.

La experiencia que solo está en la cabeza de una persona no se puede buscar. Antes del cambio, documente un caso real de excepción. Pregunte: ¿Cómo detectó usted el problema? ¿Qué regla no se aplica aquí? ¿A quién consultó? ¿Dónde está la prueba? Pida al especialista que revise el protocolo antes de archivarlo.

[Descargar el paquete de ejercicios · doce PDF ficticios en cuatro carpetas](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/Company-Brain-12-es.zip)

Abra la carpeta de descargas. En Windows, haga clic derecho en el ZIP y elija «Extraer todo»; en Mac, haga doble clic. Para el primer intento bastan los tres PDF de la carpeta 01. No utilice expedientes reales de clientes para el ejercicio.

Las siguientes capturas muestran el entorno de pruebas. Los documentos y nombres son ficticios. Compruebe siempre los datos en el original.

## Su primera respuesta en cinco pasos

1. Abra Company Brain y después el chat. Inicie una nueva conversación.
2. Haga clic en el clip. Seleccione H1, H2 y H3 de la carpeta 01. Compruebe los tres nombres de archivo.
3. Copie la pregunta abajo en el campo de entrada y haga clic en la flecha para enviar.

> El 8 de diciembre de 2026 el cliente comunica una avería de la «Siete Azul» sin número de serie. ¿Qué producto se indica? ¿Qué plazo de respuesta establecen el contrato y la adenda? ¿Qué debo aclarar antes de dar una confirmación? Justifique cada afirmación con el nombre del archivo.

<figure><img src="../../.gitbook/assets/cb-course-first-es.png" alt="Abra la pregunta con los archivos de ejemplo correspondientes y compruebe las localizaciones."><figcaption><p>Abra la pregunta con los archivos de ejemplo correspondientes y compruebe las localizaciones.</p></figcaption></figure>

**4.** Abra los originales. H1 asigna «Siete Azul» al producto P7. H2 indica cinco días laborables. H3 reduce el plazo de respuesta a partir del 1 de noviembre de 2026 para P7 a dos días laborables, si se envió el número de serie.

**5.** El aviso no contiene número de serie. Solicítelo primero. No prometa ninguna fecha de reparación. La adenda solo indica el plazo hasta la respuesta. Si falta H3, no se puede justificar la excepción.

La prueba de traspaso se supera cuando un sustituto puede indicar, sin ayuda, el producto, el comprobante, la excepción y el siguiente paso. Anote el tiempo necesario y las preguntas pendientes. Complete el protocolo allí donde el sustituto tuvo que hacer conjeturas.

## Del chat individual al conocimiento de varios equipos

Una base de conocimiento es una selección de documentos. Defina los límites según los derechos de lectura y las responsabilidades. En el ejemplo, servicio y compras necesitan acceso a documentos distintos. Solo quien puede consultar ambos realiza la revisión conjunta.

1. Cree en Bases de conocimiento una colección basada en documentos «Service P7» para H1. Indique los términos P7 y SV-41 en la descripción. Responsable es la jefatura de servicio.
2. Cree una segunda colección «SV-41» para H2 y H3. Mantenga separados el original y la adenda. Añada por archivo el número de contrato, el estado y la aprobación. Compras revisa las nuevas versiones.
3. Cargue los archivos en la colección correspondiente solo después de elegir la indexación. Espere a que el procesamiento se haya completado. Abra un chat nuevo. Seleccione con @ únicamente Service P7 y formule de nuevo la pregunta. Falta aún un plazo contractual justificado.
4. Abra otro chat y seleccione con @ ambas colecciones. Compare las localizaciones de H1, H2 y H3. Si falta una fuente, revise la selección, los derechos de lectura, el procesamiento y la escritura de P7. Un ámbito de búsqueda común no fusiona automáticamente las colecciones en un único grafo.
5. Tras el cambio de personal, la nueva jefatura de servicio asume el mantenimiento. Con cada adenda, compras vuelve a comprobar la misma pregunta de muestra. Marque las versiones sustituidas e indique a partir de qué fecha rige la nueva regla.

## Configurar la primera base de conocimiento

**Knowledge Base Type**

Elija el tipo basado en documentos para contratos, informes y fichas técnicas. Para pares de preguntas y respuestas mantenidos editorialmente, por ejemplo las preguntas frecuentes sobre la incorporación, es adecuado el tipo FAQ. El tipo determina qué almacena. La estrategia de búsqueda determina cómo trabajará con ello después.

**RAG Search**

RAG busca fragmentos de texto relevantes para la pregunta y los entrega al modelo de lenguaje. Úselo para cifras y literalidad. Pregunte, por ejemplo, qué condición menciona la adenda 2. Lea la cláusula completa con la excepción en el original.

**Wiki Search**

El wiki genera páginas temáticas enlazadas. Quien aún no conoce P7 puede pasar del producto al proveedor y a las certificaciones. Una página de wiki reúne conocimiento. Para una confirmación, abra la fuente enlazada.

En Avanzado puede elegir ambos métodos en una nueva colección basada en documentos. Active también la creación automática de páginas si los documentos nuevos deben complementar el wiki. Decida antes de la primera carga. En colecciones ya completas, la estrategia de indexación queda bloqueada.

<figure><img src="../../.gitbook/assets/cb-course-index-es.png" alt="Seleccionar documentos como fuente para la búsqueda y el Wiki"><figcaption><p>Seleccionar documentos como fuente para la búsqueda y el Wiki</p></figcaption></figure>

**Extraction Granularity**

Empiece con Estándar. Enfocado mantiene el wiki compacto y prioriza los temas principales. Una extracción amplia recoge más términos secundarios. Pruébelo con una lista de piezas con muchas variantes. Compare con tres preguntas si las páginas nuevas ayudan o solo aportan resultados adicionales.

**Knowledge Base Description**

Describa el contenido, el público objetivo, el periodo y los límites de la colección. La descripción ayuda a la selección. No concede derechos de acceso.

> P7: ficha técnica y certificados de Demo Nord. Para preguntas sobre obligaciones de justificación y datos faltantes.

**Wiki Extraction Focus**

Defina según qué términos especializados se debe buscar. Indique objetos concretos y sus identificadores.

> Proveedores, números de producto, justificantes, fechas de validez, funciones responsables y excepciones.

**Wiki Content Instructions**

Describa aquí la estructura de la página generada. Las reglas sobre datos y fuentes siguen aplicándose.

> Una página por producto con resumen, puntos pendientes y justificantes. Distingue datos técnicos, compromisos contractuales y experiencias.

<figure><img src="../../.gitbook/assets/cb-course-focus-es.png" alt="Tres campos separados para la estructura de la página, el foco de extracción y la descripción"><figcaption><p>Tres campos separados para la estructura de la página, el foco de extracción y la descripción</p></figcaption></figure>

## Para que una excepción se encuentre junto con su regla

**Document kind**

El tipo de documento es un ajuste predeterminado para el reparto del texto. No crea un nuevo tipo de comprobante en DocBits ni campos de exportación. Con documentos mixtos, empiece por Estándar. Con cartas escaneadas, revise primero el texto reconocido. Para manuales, pruebe informes largos; para listas de precios, tablas; y para cláusulas, contratos. Los valores individuales se pueden ajustar.

**Chunking Strategy**

Automático elige un reparto según el documento. Con capítulos de contrato numerados, pruebe encabezados; con informes bien estructurados, la estructura; y con texto corrido sin secciones, la longitud. Abra la vista previa. Busque «dos días laborables». ¿Sigue visible la condición del número de serie?

<figure><img src="../../.gitbook/assets/cb-course-chunks-es.png" alt="Tipo de documento, división y solapamiento en el editor"><figcaption><p>Tipo de documento, división y solapamiento en el editor</p></figcaption></figure>

Si falta el final de la frase, aumente la superposición a modo de prueba o pruebe secciones principales y subordinadas. Las secciones pequeñas ayudan a encontrar; la sección más amplia que las rodea aporta el contexto. Cambie siempre solo un valor y compare la misma pregunta antes y después del procesamiento.

## ¿Cuándo merecen la pena los ajustes avanzados?

<figure><img src="../../.gitbook/assets/cb-course-advanced-es.png" alt="Opciones para preguntas, etiquetas y la descripción"><figcaption><p>Opciones para preguntas, etiquetas y la descripción</p></figcaption></figure>

**AI Question Generation**

El modelo genera posibles preguntas para cada sección. Pruébelo cuando los clientes usen palabras distintas a las del manual. El procesamiento dura más. Compruebe con y sin esta opción si la pregunta «¿Cuándo se pone en contacto el servicio?» encuentra la cláusula sobre el plazo de respuesta.

**Automatic Tagging**

Cree primero etiquetas como contrato, adenda y servicio. Tras el procesamiento, el modelo elige etiquetas existentes adecuadas. No se crean ni se eliminan etiquetas. Se produce una llamada adicional al modelo. Revise muestras.

**Auto-generate knowledge base description**

Para existencias que cambian con frecuencia, la descripción puede actualizarse a partir de los perfiles de documentos cuando se añaden archivos, se eliminan o se reagrupan. La combinación no requiere modelo. Solo si cambia el resultado global se realiza una pequeña llamada al modelo.

**Table Metadata Instructions**

En archivos CSV o Excel, describa el significado de las columnas, las unidades y las celdas vacías. Estos datos ayudan en la síntesis y la búsqueda. Ejemplo para un resumen de servicio:

> Una fila corresponde a un aviso. ID es el número de expediente y SN el número de serie. El plazo de respuesta está en días laborables. Una fecha de cierre vacía significa pendiente. Los números con ceros delante son identificadores.

## Extraer informaciones y relaciones propias

Parta del resultado que desea. Para SV-41 necesita producto, estado del contrato, plazo de respuesta, requisito y fuente. Para una lista puntual, utilice la siguiente pregunta. Una respuesta en el chat no crea campos permanentes en el procesamiento de facturas.

> Crea a partir de H2 y H3 una fila por regla con producto, fecha de vigencia, plazo de respuesta, condición y archivo. Distingue la regla general y la excepción. Escribe «pendiente» si faltan datos. No deduzcas ningún plazo de reparación.

Para preguntas recurrentes sobre relaciones, la administración debe activar el grafo de conocimiento para la organización. Después, abra los ajustes de la base de conocimiento del ejercicio, amplíe las opciones y abra el grafo de conocimiento. Active la extracción de entidades y relaciones solo para la colección elegida.

Introduzca como instrucción de extracción los objetos necesarios. En el ejemplo son proveedor, producto y certificado con su identificador. Introduzca por separado los tipos de relación «suministra» y «requiere» y seleccione cada propuesta. Inserte este texto de prueba y inicie la extracción.

> La bomba P7 de Demo Nord requiere dos justificantes: el certificado de ensayo Z17 y el certificado de material Z18.

Compare la lista de relaciones con el texto. Son correctas tres filas: Demo Nord suministra P7. P7 requiere Z17. P7 requiere Z18. Compruebe la dirección. La prueba muestra la extracción del texto de ejemplo. Para documentos ya existentes, planifique con la persona responsable una reconstrucción del índice. Revise antes el esfuerzo y el alcance.

La pestaña Grafo, junto al wiki, muestra referencias entre páginas de wiki. La lista de relaciones del grafo de conocimiento contiene afirmaciones especializadas extraídas de textos. Un enlace entre dos páginas aún no prueba ninguna obligación de suministro.

## De la ficha técnica a la lista de verificación semanal

La compradora se sabe de memoria los certificados de P7. Su sustituta debe poder realizar la misma comprobación el lunes. En este ejercicio se genera a partir de tres documentos primero una respuesta documentada y después una lista de verificación reutilizable.

Abra la carpeta 02 del paquete de ejercicios. Adjunte P7, Z17 y Z18 a un nuevo chat. Formule esta pregunta y lea después los dos certificados originales.

> ¿Qué justificantes necesita P7 en mayo de 2027? Usa solo los tres PDF. Señala en dos líneas, cada una, una fuente, la fecha de caducidad o su ausencia y la siguiente consulta.

Z17 sigue vigente el 1 de abril de 2027. Para mayo necesita un certificado renovado. Z18 no indica ningún periodo. Haga confirmar la vigencia. La ausencia de un dato no prueba un vencimiento.

Cree para la repetición una nueva base de conocimiento basada en documentos para P7. Seleccione RAG y Wiki a la vez. Active la creación automática de páginas. Guarde la colección. Añada los tres PDF mediante el botón para añadir documentos y confirme el procesamiento.

Espere a que los documentos estén procesados. El Wiki puede seguir en curso aunque el chat ya encuentre resultados. Abra el Wiki, busque P7 y abra la página con los certificados necesarios. Compruebe en las fuentes la ficha técnica. Las denominaciones y el idioma de las páginas generadas pueden diferir de su ejemplo.

<figure><img src="../../.gitbook/assets/cb-course-wiki-es.png" alt="De la página temática a la ficha técnica de P7"><figcaption><p>De la página temática a la ficha técnica de P7</p></figcaption></figure>

Cámbiese al grafo junto al Wiki. Pase el cursor sobre Demo Nord. ¿Qué páginas están conectadas? Abra la página de P7 y compruebe la fuente enlazada antes de sacar una conclusión.

<figure><img src="../../.gitbook/assets/cb-course-map-es.png" alt="Vínculos entre las páginas del wiki de ejercicios"><figcaption><p>Vínculos entre las páginas del wiki de ejercicios</p></figcaption></figure>

## Transferir la comprobación a un agente

Abra Agentes y cree un agente propio. Seleccione el modo de investigación exhaustiva y el tipo híbrido con Wiki y RAG. Lávelle P7 Check. Complete las instrucciones predefinidas con este encargo de verificación.

> Comprueba en la base de conocimiento seleccionada qué justificantes exige la ficha técnica P7. Indica por cada justificante la fuente, la validez y el siguiente paso. Distingue datos faltantes de justificantes caducados. Solo lectura.

Cámbiese en el agente a la base de conocimiento. Seleccione exclusivamente la colección de ejercicios de P7. Controle las herramientas de lectura y guarde. Para esta comprobación no necesita acceso de escritura ni servicios externos.

<figure><img src="../../.gitbook/assets/cb-course-agent-es.png" alt="Solo está seleccionada la base de conocimiento del ejercicio"><figcaption><p>Solo está seleccionada la base de conocimiento del ejercicio</p></figcaption></figure>

Abra un nuevo chat. Seleccione P7 Check mediante el botón bajo el campo de entrada. Formule la pregunta del ejercicio sin adjuntos. Controle Z17 y Z18 según las fuentes. Si falta un certificado, compruebe primero el acceso del agente y el estado del procesamiento.

## Probar una tarea recurrente

Abra Automatizaciones, cree una nueva tarea y seleccione la configuración manual. Introduzca un nombre. Mencione al agente directamente en el texto de la tarea. Para el ejercicio el mes permanece fijo, para que pueda comparar los resultados.

> Crea una lista de puntos pendientes para mayo de 2027. Encarga a P7 Check. Lee P7, Z17 y Z18. Indica por cada justificante la fuente, la fecha y la consulta. Marca como pendiente una fecha faltante. Sin decisión de autorización, sin cambios, sin envío.

<figure><img src="../../.gitbook/assets/cb-course-task-es.png" alt="Probar una tarea recurrente"><figcaption><p>Probar una tarea recurrente</p></figcaption></figure>

Seleccione en la programación semanal, lunes, 09:00 y la zona horaria del equipo. Compruebe la vista previa. Seleccione en la ejecución solo acceso de lectura y una nueva conversación por ejecución.

<figure><img src="../../.gitbook/assets/cb-course-plan-es.png" alt="Plan semanal con vista previa de las próximas ejecuciones"><figcaption><p>Plan semanal con vista previa de las próximas ejecuciones</p></figcaption></figure>

Guarde la tarea. Una programación nueva puede activarse de inmediato. Abra la tarea y pause el plan para la prueba. Utilice el botón para ejecutar de inmediato y confirme la ejecución manual. Abra después la entrada en el historial y lea la conversación.

En la primera prueba el asistente debía valorar finalmente la vigencia. Esta ejecución falló por la fecha ausente de Z18. En la segunda prueba el encargo consistía en elaborar una lista de preguntas pendientes. La ejecución fue correcta. Con ello la lista está creada y la vigencia de Z18 sigue abierta.

Antes del uso en producción, sustituya el mes del ejercicio por un periodo móvil, por ejemplo los próximos 30 días. Compruebe los permisos de lectura, las notificaciones y la responsabilidad ante consultas. Active la programación solo después de controlar el resultado de la ejecución manual.

## Comparar factura y pedido

Inicie un nuevo chat. Adjunte los tres PDF de la carpeta 03. Compare primero la cantidad y después el precio por unidad.

> Compara los tres PDF. ¿Qué desviación hay entre contrato, pedido y factura para D7? Muestra cantidad, precio y suma neta en una tabla breve con la fuente.

<figure><img src="../../.gitbook/assets/cb-course-bill-es.png" alt="Abra la pregunta con los archivos de ejemplo correspondientes y compruebe las localizaciones."><figcaption><p>Abra la pregunta con los archivos de ejemplo correspondientes y compruebe las localizaciones.</p></figcaption></figure>

20 unidades a 48 euros cuestan 960 euros. La factura indica 52 euros por unidad y por tanto 1.040 euros. Compruebe antes de aprobar si se autorizó una subida de precio de cuatro euros por unidad. Ninguno de los tres archivos acredita un cambio.

## Dónde merece la pena el primer ejercicio fuera de contabilidad

* Recursos humanos y sustituciones · Asegure protocolos de traspaso, descripciones de funciones y casos de excepción anonimizados. Pida al sustituto que resuelva un caso poco frecuente y justifique con el interlocutor responsable. Los expedientes de personal confidenciales permanecen separados.

* Mantenimiento · Vincule protocolos de avería, informes de servicio y listas de repuestos mediante el número de serie. ¿Qué pieza se utilizó realmente en la última avería comparable? Compruebe la variante del modelo antes de pedir el pedido.

* Ventas · Compare la oferta, la nota de reunión, la descripción de las prestaciones y la adenda firmada. ¿Qué prestación especial solo se comentó? Marque las confirmaciones pendientes antes de la conversación con el cliente.

* Obra y dirección de proyecto · Compare el diario de obra, la revisión de planos, la orden de cambio y el protocolo de recepción. ¿Qué cambio afecta a la pieza B7? Registre por separado la orden y la versión ejecutada.

* Calidad · Conecte informes de inspección, reclamaciones, protocolos de medidas y certificados del proveedor mediante artículo y lote. ¿Qué medida se acordó y dónde falta la prueba de eficacia?

* TI y soporte · Reúna informes de incidencias autorizados, notas de versión y manuales de operación. Pregunte por la última solución documentada para la misma versión. Elimine las credenciales de acceso antes de archivar.

* Despacho · Separe los expedientes por mandato y autorización. Compare el escrito, la oferta de la otra parte y la nota interna. ¿Qué ocurrió realmente y qué solo se discutió internamente?

Estos son posibles flujos de trabajo. Antes de la carga, revise el formato, la legibilidad, la aprobación y el acceso. Una conversación solo se convierte en una fuente utilizable mediante un protocolo revisado. Para planos y fotos necesita una descripción legible si la información decisiva no está en texto.

[Despacho y revisión de contratos](industry-templates/legal-and-contracts.md)

Las cuatro carpetas contienen cada una tres archivos PDF. El ejercicio con el contrato de servicios es una propuesta para reproducir. Las dos ejecuciones de automatización se iniciaron manualmente con los originales en alemán.
