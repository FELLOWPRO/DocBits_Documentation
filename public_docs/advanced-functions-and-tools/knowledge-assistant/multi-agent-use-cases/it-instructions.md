# TI · Cambio de versión

**¿Qué instrucción de trabajo debemos revisar tras la actualización?**

**Responsable** · Responsables de producto

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Notas de versión, guías internas, casos de soporte depurados

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Versión y ajuste

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Pasos obsoletos tras la actualización

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-flow.png" alt="Secuencia · TI · Cambio de versión"><figcaption><p>Secuencia · TI · Cambio de versión</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB10-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB10-01.pdf | Nota de versión I1 |
| CB10-02.pdf | Instrucción de trabajo I2 |
| CB10-03.pdf | Ticket de soporte I3 |
| CB10-04.xlsx | Directorio de aplicaciones |
| CB10-05.docx | Norma de redacción |
| CB10-06.csv | Plan de aceptación |
| CB10-07.pdf | Lista de cambios |
| CB10-08.png | Resumen de formación |
| CB10-09.md | Índice de imágenes |
| CB10-10.docx | Traspaso |
| CB10-11.pdf | Nota obsoleta |
| CB10-12.pdf | Comentario pendiente |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué instrucción de trabajo debemos revisar tras la actualización? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-files.png" alt="Inicio rápido en el chat · ¿Qué instrucción de trabajo debemos revisar tras la actualización?"><figcaption><p>Inicio rápido en el chat · ¿Qué instrucción de trabajo debemos revisar tras la actualización?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB10 · TI** · Archivos 01 a 10

**CB10 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-kb.png" alt="CB10 · TI"><figcaption><p>CB10 · TI</p></figcaption></figure>

Antes de la primera carga seleccione RAG Search y Wiki Search. Active la creación automática de páginas, si está disponible. Aplique los siguientes ajustes. Guarde ambas colecciones y cargue los archivos por separado. Espere hasta que el procesamiento esté completo.

## 5. Búsqueda y segmentación

| Búsqueda y segmentación | Regla de revisión |
| --- | --- |
| Knowledge Base Type, RAG Search y Wiki Search | Utilice documentos como fuente. RAG busca pasajes de texto para su pregunta. El wiki resume temas en páginas enlazadas. Verifique en el original qué afirmación es válida. |
| Extraction Granularity y Document kind | Comience con Standard para los documentos mixtos. Pruebe una extracción de wiki más completa si faltan variantes. En las tablas revise las columnas y en los escaneos el texto reconocido. |
| Chunking Strategy | Comience con la segmentación automática. Revise en la vista previa si el identificador y la condición van juntos. Si falta la relación, pruebe una segmentación por encabezados y mayor solapamiento. |
| AI Question Generation | Comience sin esta opción. Pruébelo con términos de búsqueda distintos usando las mismas preguntas. Alarga el procesamiento. |
| Automatic Tagging | Cree primero las etiquetas necesarias. La función automática elige entre etiquetas existentes y requiere otra llamada al modelo. Revise la selección en un borrador. |
| Auto-generate knowledge base description | Deje la opción desactivada para la prueba. La descripción propia define los límites de la colección. Con cambios en curso puede comparar la descripción automática con los perfiles de los documentos. |
| Table Metadata Instructions | Una fila designa un proceso. Los identificadores son texto. Los valores vacíos son desconocidos. Comparar solo con referencia idéntica y la misma unidad. |

**Knowledge Base Description** · CB10 · TI · Cambio de versión. ¿Qué instrucción de trabajo debemos revisar tras la actualización? Identificación del caso · Versión y ajuste.

**Wiki Extraction Focus** · ¿Qué instrucción de trabajo debemos revisar tras la actualización? Determina si el proceso ha cambiado en sí mismo o solo la denominación. Busca el punto afectado en la instrucción.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-wiki.png" alt="Wiki Extraction Focus · Versión y ajuste"><figcaption><p>Wiki Extraction Focus · Versión y ajuste</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué instrucción de trabajo debemos revisar tras la actualización?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**R4 → sustituye el envío inmediato por → envío directo**

```text
Con R4, la opción anterior Envío inmediato ahora se llama Envío directo. La función sigue en el mismo lugar.
El paso 3 de la guía para R3 exige seleccionar Envío inmediato. La guía se creó antes del cambio.
Tras el cambio a R4, el sustituto en el paso 3 ya no encuentra la opción indicada.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Versión y ajuste.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-extract.png" alt="Extraer información propia · Versión y ajuste"><figcaption><p>Extraer información propia · Versión y ajuste</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB10 A · Fuente de datos

```text
CB10 A · Cambio de versión
Liste los ajustes modificados con la denominación anterior y la nueva.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB10 · TI
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-A.png" alt="CB10 A · Fuente de datos · TI"><figcaption><p>CB10 A · Fuente de datos · TI</p></figcaption></figure>

### CB10 B · Regla de revisión

```text
CB10 B · Cambio de versión
Busque guías y casos con las denominaciones antiguas. Indique cada paso afectado.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB10 · TI
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-B.png" alt="CB10 B · Regla de revisión · TI"><figcaption><p>CB10 B · Regla de revisión · TI</p></figcaption></figure>

### CB10 C · Contraprueba

```text
CB10 C · Cambio de versión
Determina si el proceso ha cambiado en sí mismo o solo la denominación. Busca el punto afectado en la instrucción. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB10 · TI   @CB10 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-C.png" alt="CB10 C · Contraprueba · TI"><figcaption><p>CB10 C · Contraprueba · TI</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué instrucción de trabajo debemos revisar tras la actualización?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La versión R4 renombra en la nota I1 la opción Envío inmediato a Envío directo. La guía I2 usa en el paso 3 Envío inmediato. El ticket I3 remite al paso 3.
Agente A · Liste los ajustes modificados con la denominación anterior y la nueva.
Agente B · Busque guías y casos con las denominaciones antiguas. Indique cada paso afectado.
Espere a ambos. Conecte los resultados mediante Versión y ajuste. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-10.png" alt="En el chat antes de enviar · Cambio de versión"><figcaption><p>En el chat antes de enviar · Cambio de versión</p></figcaption></figure>

### CB10 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB10 D · Cambio de versión
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Versión y ajuste. CB10 A, CB10 B, CB10 C. ¿Qué instrucción de trabajo debemos revisar tras la actualización?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB10 · TI   @CB10 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-D.png" alt="Agente principal · Versión y ajuste"><figcaption><p>Agente principal · Versión y ajuste</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB10 D · Revisa en las nuevas versiones los términos en las instrucciones y recopila los pasos afectados. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB10-task.png" alt="Revisión periódica · TI"><figcaption><p>Revisión periódica · TI</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Cómo se llama la opción desde R4? | CB10-01.pdf · Con R4, la opción anterior Envío inmediato ahora se llama Envío directo. La función sigue en el mismo lugar. |
| 2. ¿Qué paso contiene la denominación antigua? | CB10-02.pdf · El paso 3 de la guía para R3 exige seleccionar Envío inmediato. La guía se creó antes del cambio. |
| 3. ¿A qué hace referencia el ticket? | CB10-03.pdf · Tras el cambio a R4, el sustituto en el paso 3 ya no encuentra la opción indicada. |
| 4. ¿Quién mantiene la guía? | CB10-04.xlsx · El diálogo de envío está asignado al módulo Pedidos. El responsable es la redacción de producto. |
| 5. ¿Qué debe revisarse además del flujo? | CB10-05.docx · Tras cada cambio de nombre, la redacción revisa además del flujo también los pies de imagen y los términos de búsqueda. |
| 6. ¿Qué debe encontrar la persona de prueba sin ayuda? | CB10-06.csv · Una nueva persona debe encontrar la opción con la guía revisada sin ayuda. La observación se registra en el formulario de prueba. |
| 7. ¿Qué permanece sin cambios según la lista de cambios? | CB10-07.pdf · El cambio está registrado en la tarea U4. El comando de teclado sigue siendo el mismo. |
| 8. ¿Qué guía utiliza el curso introductorio? | CB10-08.png · El curso introductorio hace referencia a I2. La próxima formación comienza el lunes. |
| 9. ¿Qué versión muestra la imagen antigua? | CB10-09.md · La imagen en la sección Envío aún muestra la versión R3. La redacción ha programado un reemplazo. |
| 10. ¿Qué enlace revisa adicionalmente el equipo? | CB10-10.docx · Tras el reemplazo de la guía, abrir también el enlace en el ticket I3. La respuesta de soporte hace referencia a la misma sección. |
| 11. ¿Quién aprobó la nueva guía? | No respaldado en los materiales del ejercicio. |
| 12. ¿Cuántas personas han probado con éxito el nuevo paso? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB10-01.pdf · Nota de versión I1

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB10-11.pdf · Nota obsoleta · En el diálogo no se ha cambiado absolutamente nada. La afirmación procede de una versión preliminar sin revisión final.

**Desviación o evidencia faltante** · CB10-12.pdf · Comentario pendiente · Se ha solicitado la revisión de la guía revisada. El resultado de la prueba aún falta.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

La versión R4 renombra en la nota I1 la opción Envío inmediato a Envío directo. La guía I2 usa en el paso 3 Envío inmediato. El ticket I3 remite al paso 3.

Redacción actualiza el paso 3 y revisa la referencia en el caso de soporte. Pide a una persona nueva que encuentre la opción.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Responsables de producto

**Identificación del caso** · Versión y ajuste

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Pasos obsoletos tras la actualización

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
