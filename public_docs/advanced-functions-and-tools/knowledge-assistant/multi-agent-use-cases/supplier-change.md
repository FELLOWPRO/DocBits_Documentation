# Compras · Cambio de proveedor

**¿Qué componentes deberíamos revisar de nuevo ante un cambio?**

**Responsable** · Compras y dirección de calidad

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Lista de materiales, notificación de cambio, lista de aprobaciones

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Artículo y revisión

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Artículos sin prueba correspondiente

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-flow.png" alt="Secuencia · Compras · Cambio de proveedor"><figcaption><p>Secuencia · Compras · Cambio de proveedor</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB01-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB01-01.pdf | Lista de materiales S1 |
| CB01-02.pdf | Comunicado de modificación S2 |
| CB01-03.pdf | Lista de aprobación S3 |
| CB01-04.xlsx | Maestro de artículos |
| CB01-05.docx | Contrato marco |
| CB01-06.csv | Oferta de precio |
| CB01-07.pdf | Recepción de mercancías |
| CB01-08.png | Instrucción de ensayo |
| CB01-09.md | Plan de entregas |
| CB01-10.docx | Nota de traspaso |
| CB01-11.pdf | Consulta a Südform |
| CB01-12.pdf | Borrador sin verificar |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué componentes deberíamos revisar de nuevo ante un cambio? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-files.png" alt="Inicio rápido en el chat · ¿Qué componentes deberíamos revisar de nuevo ante un cambio?"><figcaption><p>Inicio rápido en el chat · ¿Qué componentes deberíamos revisar de nuevo ante un cambio?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB01 · Compras** · Archivos 01 a 10

**CB01 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-kb.png" alt="CB01 · Compras"><figcaption><p>CB01 · Compras</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Compras · Cambio de proveedor. ¿Qué componentes deberíamos revisar de nuevo ante un cambio? Identificación del caso · Artículo y revisión.

**Wiki Extraction Focus** · ¿Qué componentes deberíamos revisar de nuevo ante un cambio? Busca una autorización con exactamente la misma revisión y el mismo proveedor. ¿Basta la autorización antigua?

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-wiki.png" alt="Wiki Extraction Focus · Artículo y revisión"><figcaption><p>Wiki Extraction Focus · Artículo y revisión</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué componentes deberíamos revisar de nuevo ante un cambio?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**D7/B → sustituye a → D7/A**

```text
El grupo de montaje G4 contiene la junta D7/A. Por conjunto está previsto un elemento.
A partir del lote 41, D7/B sustituye a la junta D7/A anterior en G4. El plano permanece sin cambios.
Revisado y aprobado está exclusivamente el artículo D7 en revisión A. La aprobación corresponde al proveedor anterior Nordwerk.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Artículo y revisión.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-extract.png" alt="Extraer información propia · Artículo y revisión"><figcaption><p>Extraer información propia · Artículo y revisión</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB01 A · Fuente de datos

```text
CB01 A · Cambio de proveedor
Relacione los números de artículo antiguos con los nuevos. Marque las asignaciones sin aclarar.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB01 · Compras
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-A.png" alt="CB01 A · Fuente de datos · Compras"><figcaption><p>CB01 A · Fuente de datos · Compras</p></figcaption></figure>

### CB01 B · Regla de revisión

```text
CB01 B · Cambio de proveedor
Determine a qué número de artículo y revisión corresponde cada aprobación.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB01 · Compras
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-B.png" alt="CB01 B · Regla de revisión · Compras"><figcaption><p>CB01 B · Regla de revisión · Compras</p></figcaption></figure>

### CB01 C · Contraprueba

```text
CB01 C · Cambio de proveedor
Busca una autorización con exactamente la misma revisión y el mismo proveedor. ¿Basta la autorización antigua? Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB01 · Compras   @CB01 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-C.png" alt="CB01 C · Contraprueba · Compras"><figcaption><p>CB01 C · Contraprueba · Compras</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué componentes deberíamos revisar de nuevo ante un cambio?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
La lista de materiales S1 indica D7/A. El cambio S2 sustituye D7/A por D7/B. La aprobación S3 solo menciona D7/A.
Agente A · Relacione los números de artículo antiguos con los nuevos. Marque las asignaciones sin aclarar.
Agente B · Determine a qué número de artículo y revisión corresponde cada aprobación.
Espere a ambos. Conecte los resultados mediante Artículo y revisión. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-1.png" alt="En el chat antes de enviar · Cambio de proveedor"><figcaption><p>En el chat antes de enviar · Cambio de proveedor</p></figcaption></figure>

### CB01 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB01 D · Cambio de proveedor
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Artículo y revisión. CB01 A, CB01 B, CB01 C. ¿Qué componentes deberíamos revisar de nuevo ante un cambio?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB01 · Compras   @CB01 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-D.png" alt="Agente principal · Artículo y revisión"><figcaption><p>Agente principal · Artículo y revisión</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB01 D · Revisa la autorización con cada nueva revisión y lista los artículos sin verificar. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB01-task.png" alt="Revisión periódica · Compras"><figcaption><p>Revisión periódica · Compras</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Qué revisión figura en la lista de materiales original? | CB01-01.pdf · El grupo de montaje G4 contiene la junta D7/A. Por conjunto está previsto un elemento. |
| 2. ¿A partir de qué lote está previsto D7/B? | CB01-02.pdf · A partir del lote 41, D7/B sustituye a la junta D7/A anterior en G4. El plano permanece sin cambios. |
| 3. ¿Qué revisión cubre la aprobación documentada? | CB01-03.pdf · Revisado y aprobado está exclusivamente el artículo D7 en revisión A. La aprobación corresponde al proveedor anterior Nordwerk. |
| 4. ¿Para qué sirve la letra detrás de la barra? | CB01-04.xlsx · La junta D7 pertenece al grupo de mercancías 04. La letra después de la barra oblicua indica la revisión. |
| 5. ¿Quién confirma la revisión? | CB01-05.docx · El nuevo proveedor Südform comunica por escrito los cambios antes de la primera entrega. El departamento de calidad confirma la revisión por cada revisión. |
| 6. ¿Qué cantidad mínima se aplica al precio ofrecido? | CB01-06.csv · Südform ofrece D7/B a partir de 200 unidades a 46 EUR por unidad. El plazo de entrega es de 15 días laborables. |
| 7. ¿Qué estado tiene la entrega de muestra? | CB01-07.pdf · En la entrega de muestra M8 llegaron cinco piezas con la designación D7/B. La entrega está bloqueada. |
| 8. ¿Qué informe exige el procedimiento de laboratorio? | CB01-08.png · Para cada nueva revisión el laboratorio de ensayo debe elaborar un informe de material. Una sola comparación dimensional no es suficiente. |
| 9. ¿Para qué línea está destinado el primer lote modificado? | CB01-09.md · El lote 41 está planificado para la línea 3. Antes de la puesta a disposición, compras verifica la nota de bloqueo. |
| 10. ¿Qué nombre coloquial utiliza compras? | CB01-10.docx · En compras el artículo se denomina habitualmente anillo 7. En las consultas al laboratorio siempre se debe indicar la revisión completa. |
| 11. ¿Cuándo llegó el informe de material solicitado? | No respaldado en los materiales del ejercicio. |
| 12. ¿Quién firmó la aprobación en serie de D7/B? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB01-03.pdf · Lista de aprobación S3

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB01-11.pdf · Consulta a Südform · Rogamos envíen el informe de material para D7/B. La recepción de mercancías espera una confirmación por escrito.

**Desviación o evidencia faltante** · CB01-12.pdf · Borrador sin verificar · Propuesta para el informe mensual. Todas las variantes de D7 están aprobadas. Este texto es un borrador sin firma.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

La lista de materiales S1 indica D7/A. El cambio S2 sustituye D7/A por D7/B. La aprobación S3 solo menciona D7/A.

Falta la aprobación para D7/B. Compras consulta la nueva revisión antes de pedir.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Compras y dirección de calidad

**Identificación del caso** · Artículo y revisión

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Artículos sin prueba correspondiente

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
