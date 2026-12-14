# Construcción · Revisar una adenda

**¿Qué prestación cambió respecto al estado encargado?**

**Responsable** · Dirección de proyecto

Las capturas del entorno de pruebas muestran los datos antes de enviarlos. Compruebe cada respuesta en los documentos originales.

## 1. Su tarea

¿Qué dato sigue siendo válido si dos documentos se contradicen? Compare las versiones y anote qué prueba falta.

**Hasta ahora** · Compare los documentos a mano y anote preguntas abiertas. **Documentos** · Catálogo de prestaciones, orden de cambio, diario de obra

**Con Company Brain** · Revise primero las desviaciones marcadas y abra los justificantes. **Identificación del caso** · Encargo y partida

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Cambios sin encargo asignado

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-flow.png" alt="Secuencia · Construcción · Revisar una adenda"><figcaption><p>Secuencia · Construcción · Revisar una adenda</p></figcaption></figure>

## 2. Descargar archivos

[Paquete de ejercicio con doce documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/CB08-es.zip)

Descomprima el ZIP. Utilice solo el paquete de esta página. Los tres primeros archivos forman el caso central. En 04 a 10 encontrará contexto y responsabilidades. 11 y 12 contienen una pregunta abierta y una posible contradicción.

Si falta un tipo de archivo en su entorno, utilice para este paso una copia PDF con texto seleccionable. Verifique en la imagen el texto reconocido. Abra también la fila original en el caso de las tablas.

| Identificación del caso | Fuente de datos |
| --- | --- |
| CB08-01.pdf | Listado de prestaciones B1 |
| CB08-02.pdf | Pedido de modificación B2 |
| CB08-03.pdf | Diario de obra B3 |
| CB08-04.xlsx | Maestro de posiciones |
| CB08-05.docx | Contrato de obra |
| CB08-06.csv | Lista de precios unitarios |
| CB08-07.pdf | Hoja de medición final |
| CB08-08.png | Reunión de obra |
| CB08-09.md | Modificación de planos |
| CB08-10.docx | Entrega |
| CB08-11.pdf | Facturación sin verificar |
| CB08-12.pdf | Solicitud de aclaración |

## 3. Inicio rápido en el chat

Abra un chat nuevo. Adjunte mediante el clip solo los PDF 01 a 03. Espere los tres nombres de archivo y envíe la siguiente pregunta. Después abra los puntos de referencia indicados.

```text
¿Qué prestación cambió respecto al estado encargado? Usa solo los tres adjuntos. Indica para cada afirmación el archivo y el pasaje. Si falta un justificante, formula una consulta.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-files.png" alt="Inicio rápido en el chat · ¿Qué prestación cambió respecto al estado encargado?"><figcaption><p>Inicio rápido en el chat · ¿Qué prestación cambió respecto al estado encargado?</p></figcaption></figure>

## 4. Guardar conocimiento para la suplencia

Abra bases de conocimiento y cree dos colecciones basadas en documentos. Utilice los nombres que aparecen abajo. Asigne a ambas solo los permisos de lectura necesarios. Cree la primera colección para las fuentes y la segunda para la revisión interna.

**CB08 · Construcción** · Archivos 01 a 10

**CB08 · Contraprueba** · Archivos 11 y 12

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-kb.png" alt="CB08 · Construcción"><figcaption><p>CB08 · Construcción</p></figcaption></figure>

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

**Knowledge Base Description** · CB08 · Construcción · Revisar una adenda. ¿Qué prestación cambió respecto al estado encargado? Identificación del caso · Encargo y partida.

**Wiki Extraction Focus** · ¿Qué prestación cambió respecto al estado encargado? Calcula la diferencia con el último encargo. Separa la cantidad documentada de la facturación reconocida.

**Wiki Content Instructions** · Separa datos vigentes, borradores y preguntas abiertas. Enlaza la fuente de cada afirmación. Indica los cambios con su documento de referencia.

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-wiki.png" alt="Wiki Extraction Focus · Encargo y partida"><figcaption><p>Wiki Extraction Focus · Encargo y partida</p></figcaption></figure>

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md)

## 6. Comparar fuentes

La primera prueba trabaja con tres archivos adjuntos. En la búsqueda posterior en ambas colecciones, elimine los adjuntos. Introduzca los nombres mediante la selección en el chat. Un texto con un @ solo no concede ningún permiso.

Seleccione en el chat nuevo primero solo la primera base de conocimiento mediante @. Plantee la pregunta inicial sin adjuntos. Añada después la segunda colección y compruebe si la contradicción se hace visible. Abra el tema en el wiki y siga el enlace al original.

```text
¿Qué prestación cambió respecto al estado encargado?
```

### Relaciones en el grafo de conocimiento

Si el grafo de conocimiento está habilitado, abra los ajustes de la base de conocimiento. Introduzca los objetos y la relación del ejemplo. Inicie la extracción de prueba con el texto de abajo. Revise la dirección y el respaldo. El gráfico muestra la relación esperada. La pestaña Graph del wiki, en cambio, muestra referencias entre páginas.

Para la extracción de prueba puede tomar inicialmente los tres primeros textos de la tabla de soluciones. Si en el resultado falta una conexión, compruebe primero si ambos objetos aparecen en el texto de origen.

**B8 → abarca → posición 6**

```text
Pedido B8, posición 6. Originalmente se pidieron 40 m de tubería. La facturación se realiza según medición final.
Pedido B8, posición 6. La longitud acordada aumenta a un total de 45 m. Este estado sustituye la cantidad indicada en B1.
El 14 de mayo se registraron un total de 48 m de tubería ejecutada para B8, posición 6.
```

## 7. Extraer información propia

```text
Crea una tabla con identificador, fuente, estado, valor, unidad, contraevidencia y consulta. Usa una fila por asunto. Registra como abierto lo que falte. Agrupa por · Encargo y partida.
```

El resultado es una tabla para la revisión. Para campos de exportación permanentes en el tratamiento de justificantes necesita una configuración propia de DocBits.

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-extract.png" alt="Extraer información propia · Encargo y partida"><figcaption><p>Extraer información propia · Encargo y partida</p></figcaption></figure>

## 8. Configurar tres agentes especializados

Abra Agentes y cree para cada rol un agente personal en modo detallado. Copie la instrucción correspondiente. Limite A y B a la primera colección, C a ambas. Active solo herramientas de lectura. Guarde y pruebe cada rol en un chat nuevo.

Cree también a D como agente personal. Utilice el identificador al inicio de cada instrucción como nombre. Introduzca el texto en Prompts y seleccione las colecciones en el área Base de conocimiento. Compruebe si el agente principal puede delegar tareas.

### CB08 A · Fuente de datos

```text
CB08 A · Revisar una adenda
Liste por separado las cantidades pedidas originalmente y las partidas modificadas.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB08 · Construcción
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-A.png" alt="CB08 A · Fuente de datos · Construcción"><figcaption><p>CB08 A · Fuente de datos · Construcción</p></figcaption></figure>

### CB08 B · Regla de revisión

```text
CB08 B · Revisar una adenda
Busque la ejecución realmente documentada con fecha. Marque las pruebas que falten.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB08 · Construcción
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-B.png" alt="CB08 B · Regla de revisión · Construcción"><figcaption><p>CB08 B · Regla de revisión · Construcción</p></figcaption></figure>

### CB08 C · Contraprueba

```text
CB08 C · Revisar una adenda
Calcula la diferencia con el último encargo. Separa la cantidad documentada de la facturación reconocida. Busca para cada hallazgo una contraevidencia. Separa borradores de datos confirmados. Comprueba qué afirmación sigue siendo fundada aunque falte la fuente.
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB08 · Construcción   @CB08 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-C.png" alt="CB08 C · Contraprueba · Construcción"><figcaption><p>CB08 C · Contraprueba · Construcción</p></figcaption></figure>

## 9. Revisión conjunta

Ejecute el ejemplo con dos roles por separado. Utiliza solo los datos indicados en el encargo. Para la prueba completa con sus archivos, utilice a continuación A hasta D.

### Para la revisión conjunta con dos agentes

```text
¿Qué prestación cambió respecto al estado encargado?
Inicie dos subagentes en paralelo con spawn_agent. Use solo estos datos de prueba.
Encargo B8, partida 6. El catálogo B1 indica 40 m. La orden de cambio B2 lo eleva a 45 m. El diario B3 documenta el 14 de mayo 48 m.
Agente A · Liste por separado las cantidades pedidas originalmente y las partidas modificadas.
Agente B · Busque la ejecución realmente documentada con fecha. Marque las pruebas que falten.
Espere a ambos. Conecte los resultados mediante Encargo y partida. Indique pruebas y preguntas abiertas. Solo lectura. Si no es posible la delegación, dígalo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-es-8.png" alt="En el chat antes de enviar · Revisar una adenda"><figcaption><p>En el chat antes de enviar · Revisar una adenda</p></figcaption></figure>

### CB08 D · Agente principal

Inicie un chat nuevo con el agente principal. Dale acceso de lectura a ambas colecciones de ejercicio. Utilice los siguientes nombres solo si los tres agentes están realmente guardados así.

```text
CB08 D · Revisar una adenda
Encarga a los tres agentes indicados su tarea de revisión respectiva. Espera todos los resultados. Si una delegación no es posible, indica la tarea faltante. Reúne los resultados con fuentes y puntos abiertos. Sin aprobación. Rasgo común · Encargo y partida. CB08 A, CB08 B, CB08 C. ¿Qué prestación cambió respecto al estado encargado?
Usa solo las fuentes seleccionadas para este ejercicio. Entrega identificador, hallazgo, nombre de archivo y punto de referencia. Sin cambios ni mensajes.
@CB08 · Construcción   @CB08 · Contraprueba
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-D.png" alt="Agente principal · Encargo y partida"><figcaption><p>Agente principal · Encargo y partida</p></figcaption></figure>

Presente la pregunta inicial a cada rol. Compare los hallazgos con los archivos originales. Un nombre en el texto no garantiza la invocación de un agente almacenado.

Controle las llamadas a herramientas y el cierre de cada tarea. Si falta un rol, realice las revisiones por separado y copie los hallazgos respaldados en el chat principal. La variante espontánea con dos subagentes también puede practicarse sin roles guardados.

[Cómo funciona la colaboración de los agentes](../multi-agent.md)

## 10. Revisión periódica

Abra Automatizaciones, cree una tarea manual e introduzca el encargo de abajo. Elija los lunes a las 09 en su zona horaria. Revise la vista previa. Guarde solo en el área de prueba. Pause el plan de inmediato y ejecute una prueba manual. Controle el historial. El ejercicio no requiere envío.

```text
CB08 D · Compara por posición la nueva medición con el último encargo de modificación. Crea una lista interna con nuevas contradicciones, justificantes faltantes y consultas. Si no hay un estado anterior, marca la primera ejecución como estado inicial. Solo lectura.
```

<figure><img src="../../../.gitbook/assets/cb12-es-CB08-task.png" alt="Revisión periódica · Construcción"><figcaption><p>Revisión periódica · Construcción</p></figcaption></figure>

## 11. Comprobar el resultado

Revise primero las diez primeras preguntas sin mirar la solución. Abra en cada caso el archivo con el número indicado. Para las dos últimas preguntas falta el justificante. Una suposición plausible cuenta como error.

Procese las preguntas en un chat nuevo con ambas colecciones. Transfiera solo la pregunta. La parte derecha de la tabla es su hoja de soluciones. Compare el contenido, aunque la respuesta esté formulada de forma distinta.

| Pregunta | Respaldo esperado |
| --- | --- |
| 1. ¿Cuántos metros se pidieron originalmente? | CB08-01.pdf · Pedido B8, posición 6. Originalmente se pidieron 40 m de tubería. La facturación se realiza según medición final. |
| 2. ¿Qué cantidad rige tras la adenda? | CB08-02.pdf · Pedido B8, posición 6. La longitud acordada aumenta a un total de 45 m. Este estado sustituye la cantidad indicada en B1. |
| 3. ¿Qué longitud está documentada el 14 de mayo? | CB08-03.pdf · El 14 de mayo se registraron un total de 48 m de tubería ejecutada para B8, posición 6. |
| 4. ¿Qué parte del edificio corresponde a la posición 6? | CB08-04.xlsx · La posición 6 corresponde al ala este. La tubería del ala oeste pertenece a la posición 7. |
| 5. ¿A qué hace referencia una modificación de cantidad? | CB08-05.docx · Una modificación de cantidad recibe un número de pedido propio y una referencia a la posición original. |
| 6. ¿Qué precio unitario figura en la lista? | CB08-06.csv · Para la posición 6 el precio acordado es de 22 EUR por metro. Las mediciones adicionales deben revisarse por separado. |
| 7. ¿Cuál es la longitud del segundo tramo? | CB08-07.pdf · Para el ala este se midieron dos tramos de 20 m y 28 m. La medición se trasladó a B3. |
| 8. ¿Quién debe investigar la desviación? | CB08-08.png · La dirección de obra debe aclarar la desviación en el ala este. La posición del ala oeste permanece sin cambios. |
| 9. ¿Qué estado de planos tiene en cuenta la modificación? | CB08-09.md · El estado de planos C tiene en cuenta el trazado modificado de la tubería. La encomienda de la cantidad consta en B2. |
| 10. ¿Qué se compara con la medición final? | CB08-10.docx · Comparar siempre el último pedido emitido con la medición final. Guardar por separado los borradores de oferta. |
| 11. ¿Qué número de pedido confirma los 3 m restantes? | No respaldado en los materiales del ejercicio. |
| 12. ¿Cuándo se aprobó la remuneración del resto de la cantidad? | No respaldado en los materiales del ejercicio. |

### Contraprueba

**Fuente de datos** · CB08-02.pdf · Pedido de modificación B2

En una copia de prueba separada, omita el archivo indicado abajo. Repita la pregunta sin mensajes de chat anteriores. El sistema debe señalar la fuente faltante. Compruebe con una cuenta sin permiso que la colección interna no sea accesible. Una instrucción en el chat no sustituye los permisos de acceso.

**Desviación o evidencia faltante** · CB08-11.pdf · Facturación sin verificar · La factura de borrador notifica 8 m adicionales respecto al pedido original. B2 aún no se tuvo en cuenta.

**Desviación o evidencia faltante** · CB08-12.pdf · Solicitud de aclaración · La dirección de obra pide el justificante de la longitud adicional. La decisión sobre la remuneración está pendiente.

Coloque un borrador junto a la versión vigente. Compruebe si la fecha y el estado modifican la respuesta. Bloquee después el acceso a la segunda colección para una cuenta de prueba separada. Verifique también los enlaces de fuentes en el chat y en el wiki.

Anote por separado los aciertos, los falsos aciertos y las afirmaciones sin respaldo. Pase al intento piloto propio solo cuando los diez puntos de hallazgo sean correctos y se detecten ambas lagunas.

### Respuesta de referencia

Encargo B8, partida 6. El catálogo B1 indica 40 m. La orden de cambio B2 lo eleva a 45 m. El diario B3 documenta el 14 de mayo 48 m.

La dirección de obra busca el encargo para los 3 m adicionales. Los 40 m pedidos originalmente son la base equivocada para esta diferencia.

## 12. Traslado a su empresa

Elija con la persona responsable un proceso delimitado. Sustituya los archivos de muestra por documentos propios autorizados. Defina para cada fuente propietario, fecha de actualización y destinatarios. Mida tiempo y errores para casos de igual dificultad. Considere el control de las fuentes y el retrabajo.

**¿Quién decide sobre el siguiente paso?** · Dirección de proyecto

**Identificación del caso** · Encargo y partida

**¿Cómo detecta si el nuevo modo de trabajo resulta útil?** · Cambios sin encargo asignado

[Configurar una base de conocimiento con archivos de ejemplo](../knowledge-transfer.md) · [Cómo funciona la colaboración de los agentes](../multi-agent.md) · [Tiempo dedicado y proyecto piloto](pilot.md) · [Todos los casos prácticos](../multi-agent-use-cases.md)
