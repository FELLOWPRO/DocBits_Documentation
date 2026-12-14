# Logística · Daño en el transporte

**¿En qué punto de entrega está documentada la primera desviación?**

**Responsable** · Equipo de reclamaciones

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Lista de empaque, conocimiento de transporte, acta de recepción, descripciones de imágenes

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Número de envío y momento

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Tiempo hasta el expediente de pruebas completo

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-flow.png" alt="Secuencia · Logística · Daño en el transporte"><figcaption><p>Secuencia · Logística · Daño en el transporte</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB09-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB09-01.pdf | Lista de embalaje P1 |
| CB09-02.pdf | Carta de porte P2 |
| CB09-03.pdf | Recepción de mercancías P3 |
| CB09-04.xlsx | Registro de envíos |
| CB09-05.docx | Orden de transporte |
| CB09-06.csv | Norma de embalaje |
| CB09-07.pdf | Descripción de imagen |
| CB09-08.png | Lista de control |
| CB09-09.md | Notificación de daño |
| CB09-10.docx | Traspaso de turno |
| CB09-11.pdf | Mensaje sin confirmar |
| CB09-12.pdf | Investigación abierta |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿En qué punto de entrega está documentada la primera desviación? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-files.png" alt="Inicio rápido en el chat · ¿En qué punto de entrega está documentada la primera desviación?"><figcaption><p>Inicio rápido en el chat · ¿En qué punto de entrega está documentada la primera desviación?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB09 · Logística** · Archivos 01 a 10

**CB09 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-kb.png" alt="CB09 · Logística"><figcaption><p>CB09 · Logística</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logística · Daño en el transporte. ¿En qué punto de entrega está documentada la primera desviación? Identificación del caso · Número de envío y momento.

**Wiki Extraction Focus** · ¿En qué punto de entrega está documentada la primera desviación? Ordena todos los conteos por hora. Comprueba si el lugar exacto de pérdida puede deducirse de la última cantidad confirmada.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-wiki.png" alt="Wiki Extraction Focus · Número de envío y momento"><figcaption><p>Wiki Extraction Focus · Número de envío y momento</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿En qué punto de entrega está documentada la primera desviación?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**S9 → contiene en la salida → 12 cajas**

```text
El envío S9 se embaló a las 08 h con 12 cajas. La estación de embalaje no notificó daños visibles.
El envío S9 fue recogido a las 09 h con 12 cajas. En la entrega no se anota ninguna diferencia de cantidad.
En destino se contaron a las 14 h un total de 11 cajas para S9. En la recepción de mercancías se registró la diferencia.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Número de envío y momento.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-extract.png" alt="Extraer información propia · Número de envío y momento"><figcaption><p>Extraer información propia · Número de envío y momento</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB09 A · Fuente de datos

```text
CB09 A · Daño en el transporte
Cree una línea de tiempo por número de envío con cantidad y estado.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB09 · Logística
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-A.png" alt="CB09 A · Fuente de datos · Logística"><figcaption><p>CB09 A · Fuente de datos · Logística</p></figcaption></figure>

### CB09 B · Regla de revisión

```text
CB09 B · Daño en el transporte
Compruebe la primera desviación y liste todos los huecos en la cadena de entrega. No deduzca responsabilidades.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB09 · Logística
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-B.png" alt="CB09 B · Regla de revisión · Logística"><figcaption><p>CB09 B · Regla de revisión · Logística</p></figcaption></figure>

### CB09 C · Contraprueba

```text
CB09 C · Daño en el transporte
Ordena todos los conteos por hora. Comprueba si el lugar exacto de pérdida puede deducirse de la última cantidad confirmada. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB09 · Logística   @CB09 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-C.png" alt="CB09 C · Contraprueba · Logística"><figcaption><p>CB09 C · Contraprueba · Logística</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿En qué punto de entrega está documentada la primera desviación?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Envío S9. La lista P1 indica a las 08 h 12 cajas. El conocimiento P2 indica a las 09 h 12. La recepción P3 cuenta a las 14 h 11. Falta un control intermedio.
Agente A · Cree una línea de tiempo por número de envío con cantidad y estado.
Agente B · Compruebe la primera desviación y liste todos los huecos en la cadena de entrega. No deduzca responsabilidades.
Espere a ambos. Conecte los resultados mediante Número de envío y momento. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-9.png" alt="En el chat antes de enviar · Daño en el transporte"><figcaption><p>En el chat antes de enviar · Daño en el transporte</p></figcaption></figure>

### CB09 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB09 D · Daño en el transporte
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Número de envío y momento. CB09 A, CB09 B, CB09 C. ¿En qué punto de entrega está documentada la primera desviación?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB09 · Logística   @CB09 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-D.png" alt="Agente principal · Número de envío y momento"><figcaption><p>Agente principal · Número de envío y momento</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB09 D · Notifica nuevas diferencias de cantidad por envío y el último conteo completo. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB09-task.png" alt="Revisión periódica · Logística"><figcaption><p>Revisión periódica · Logística</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Cuántas cajas indica la estación de embalaje? | CB09-01.pdf · El envío S9 se embaló a las 08 h con 12 cajas. La estación de embalaje no notificó daños visibles. |
| 2. ¿Cuándo fue recogido S9 por la empresa de transporte? | CB09-02.pdf · El envío S9 fue recogido a las 09 h con 12 cajas. En la entrega no se anota ninguna diferencia de cantidad. |
| 3. ¿Cuántas cajas se contaron en destino? | CB09-03.pdf · En destino se contaron a las 14 h un total de 11 cajas para S9. En la recepción de mercancías se registró la diferencia. |
| 4. ¿Qué pedido corresponde a S9? | CB09-04.xlsx · El envío S9 va del almacén este al almacén oeste. La referencia del pedido es K21. |
| 5. ¿Qué depósito está previsto para el transbordo? | CB09-05.docx · Para S9 está previsto un transbordo en el depósito centro. El justificante de entrega debe asignarse al expediente. |
| 6. ¿Qué se considera unidad de conteo? | CB09-06.csv · Una caja equivale a una unidad de conteo. Las paletas se registran por separado. |
| 7. ¿Qué lado de la paleta falta en la foto? | CB09-07.pdf · La foto de la estación de embalaje muestra cajas cerradas. El reverso de la paleta no es visible. Un conteo completo no es posible a partir de la imagen. |
| 8. ¿Qué justificante falta entre la salida y la llegada? | CB09-08.png · Los documentos P1, P2 y P3 están disponibles. Falta el justificante intermedio del depósito. |
| 9. ¿Con qué motivo se abrió el proceso de verificación? | CB09-09.md · La recepción de mercancías abrió a las 14 h un proceso de verificación por la diferencia de cantidad. No está documentado ningún daño en el contenido. |
| 10. ¿Qué instancia debe contactar logística? | CB09-10.docx · Logística debe solicitar el justificante de entrega en el depósito. La hora de la constatación debe separarse del momento de la pérdida. |
| 11. ¿A qué hora se perdió realmente la caja? | No respaldado en los materiales del ejercicio. |
| 12. ¿Quién causó la pérdida? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB09-02.pdf · Carta de porte P2

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB09-11.pdf · Mensaje sin confirmar · Supuestamente falta una caja desde la salida. El mensaje no contiene ninguna prueba de conteo.

**Desviación o evidencia faltante** · CB09-12.pdf · Investigación abierta · La investigación sobre el envío S9 está en curso. En los documentos falta la asignación de responsabilidades.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

Envío S9. La lista P1 indica a las 08 h 12 cajas. El conocimiento P2 indica a las 09 h 12. La recepción P3 cuenta a las 14 h 11. Falta un control intermedio.

El primer registro que acredita la falta de una caja es el de las 14 h. Logística solicita el comprobante de entrega. No se sabe cuándo se perdió la caja.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Equipo de reclamaciones

**Identificación del caso** · Número de envío y momento

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Tiempo hasta el expediente de pruebas completo

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
