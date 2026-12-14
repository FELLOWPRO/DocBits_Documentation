# Experto en grafo de conocimiento · Seguir dependencias

Demo Nord suministra P7 y P8, pero solo dejará de suministrar P7 en septiembre. ¿Qué líneas de producción necesitan un sustituto en esa fecha?

## Cómo preparar el ejercicio

[Descargar el paquete de ejercicios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/P7-V57-es.zip)

El ZIP contiene seis PDF ficticios y un archivo CSV. Descomprímalo. Para el primer intento basta K57.pdf. Para comparar los cinco agentes necesita una base de conocimiento de ejercicios propia.

**Archivos** · R57.pdf

1. Abra las bases de conocimiento en Company Brain. Cree una base de conocimiento basada en documentos y llámela P7 Demo · V57. Utilice un área de pruebas con acceso restringido.
2. Abra los ajustes avanzados antes de subir los archivos. Active la búsqueda RAG para fragmentos de texto y, para el ejercicio de wiki, active además la creación automática de páginas wiki. Para las relaciones siga primero la guía del grafo de conocimiento.

## Activar el grafo de conocimiento

¿La entrada falta en el chat? Revise primero la organización y después la base de conocimiento individual. Necesita los permisos de administración adecuados. Si no ve el área de organización, contacte con su administración.

### 1. Habilitar la organización

Abra los ajustes en Company Brain y cambie a Organización. Busque el grafo de conocimiento en Funciones. Compruebe si se encuentra en la organización deseada. El interruptor se aplica a toda la organización.

Si la interfaz muestra textos en inglés, busque **Knowledge graph** en la organización y **Advanced** en la base de conocimiento.

<figure><img src="../../../.gitbook/assets/cb-select-es-setting.png" alt="Habilitar la organización"><figcaption><p>Habilitar la organización</p></figcaption></figure>

Active el interruptor y espere la confirmación. Según la interfaz, el cambio puede tardar hasta 30 segundos. Abra Company Brain de nuevo después y revise la selección de agentes. Un diálogo ya abierto puede seguir mostrando el estado anterior.

Si el agente sigue sin aparecer, abra Bases de conocimiento, espere a que se cargue la lista y pulse Nuevo chat desde allí. Vuelva a comprobar el menú.

### 2. Activar la extracción en la base de conocimiento

Abra los ajustes de la base de conocimiento de ejercicios. Despliegue Avanzado, seleccione Grafo de conocimiento y active la extracción de entidades y relaciones. Las entidades aquí son proveedor, bomba, planta y línea.

<figure><img src="../../../.gitbook/assets/cb-select-es-graph.png" alt="Activar la extracción en la base de conocimiento"><figcaption><p>Activar la extracción en la base de conocimiento</p></figcaption></figure>

### 3. Seleccionar tipos de relación

Introduzca los tres tipos de relación abajo individualmente. Haga clic en la sugerencia después de cada término. Compruebe que tres entradas separadas con una pequeña cruz permanezcan. El texto introducido solo puede desaparecer al salir del campo.

`suministra` · `utiliza` · `opera`

Los tres términos de abajo describen relaciones en el ejemplo. Para sus propios archivos utilice las denominaciones habituales allí. La búsqueda automática de nuevos tipos de relación no es necesaria para este ejercicio.

<figure><img src="../../../.gitbook/assets/cb-select-es-tags.png" alt="Seleccionar tipos de relación"><figcaption><p>Seleccionar tipos de relación</p></figcaption></figure>

### 4. Probar con un texto de ejemplo

Copie el siguiente párrafo de R57 en el campo de texto de ejemplo. Inicie la extracción. Revise la lista de relaciones de izquierda a derecha. Si solo aparece un mensaje de error general, controle primero los tipos de relación seleccionados.

```text
Demo Nord suministra P7. La planta Norte utiliza P7 en la línea L1. La planta Sur utiliza P7 en la línea L2. La planta Oeste utiliza exclusivamente P8 en la línea L3. La conversión afecta a las líneas que utilizan P7. No hay información sobre subproveedores.
```

En la prueba fueron visibles cuatro relaciones. Una de ellas conecta Demo Nord con P7. Las líneas aparecían en el texto. Compruebe si el grafo contiene también la conexión de la planta a la línea. Una laguna en el grafo no implica que haya fallado la extracción.

Guarde los ajustes y añada los archivos. Compruebe en documentos ya existentes si se han generado relaciones. Si es necesario, pruebe un nuevo procesamiento en una copia de ejercicios separada.

En el wiki, la vista de grafo muestra referencias entre páginas. Para la pregunta técnica necesita las relaciones extraídas de los documentos. Pregunte por las fuentes si una conexión solo aparece en el resumen.

Guarde la base de conocimiento. Añada los siete archivos descomprimidos como documentos e inicie el procesamiento. Revise la lista de archivos. Un texto indexable no significa que wiki y grafo estén ya listos.

## Probar en el chat

1. Abra un chat nuevo. Haga clic bajo el campo de entrada en el agente actual y seleccione el nombre de la tabla. Escriba @V57 y seleccione la base de conocimiento en la lista de resultados. Una sola coincidencia de archivo limita la pregunta a ese archivo.
2. Antes de enviar, revise el nombre sobre el campo de entrada. Elimine fuentes ajenas con la cruz. Restrinja el acceso adicionalmente mediante los permisos.
3. Configure la extracción como se describe abajo. Pregunte por el camino del proveedor al producto, de ahí a la planta y a la línea. Abra R57 y verifique cada conexión por separado.

**Experto en grafo de conocimiento** ↔ Wissensgraph-Experte

Si solo ve archivos individuales, compruebe si se encuentra en la organización correcta y si dispone de permisos de lectura para la base de conocimientos. Seleccione entre los resultados la colección con el icono de carpeta.

```text
¿Qué plantas y líneas están vinculadas a Demo Nord a través de P7? Muestra las relaciones con fuentes. Responde en español en un máximo de tres frases cortas con fuentes.
```

<figure><img src="../../../.gitbook/assets/cb-select-es-in5.png" alt="Pregunta inicial · Experto en grafo de conocimiento"><figcaption><p>Pregunta inicial · Experto en grafo de conocimiento</p></figcaption></figure>

## Respuesta de la prueba

La captura muestra una prueba con los originales alemanes de los archivos de ejercicios. En la descarga encontrará la versión en su idioma. Las designaciones de archivo y las cifras se mantienen iguales. La redacción y las localizaciones pueden diferir.

<figure><img src="../../../.gitbook/assets/cb-select-es-out5.png" alt="Experto en grafo de conocimiento · R57.pdf"><figcaption><p>Experto en grafo de conocimiento · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-es-proof.png" alt="Verificar llamadas a herramientas"><figcaption><p>Verificar llamadas a herramientas</p></figcaption></figure>

Abra la fuente citada y compare la respuesta con la solución de control. Si falta un enlace a la fuente, abra el archivo directamente en la base de conocimiento. Una respuesta sola aún no muestra qué herramienta ha utilizado realmente el agente.

### Solución de control

Demo Nord suministra P7. La planta Norte usa P7 en L1 y la planta Sur en L2. La planta Oeste usa P8 en L3. El proveedor común por sí solo aún no convierte L3 en una línea afectada.

### Si falta algo

Sin R57 faltan los datos sobre las líneas. Una búsqueda de texto puede dar una respuesta aunque en el grafo falte una arista. Verifique las llamadas a herramientas y la lista de relaciones antes de considerar una conexión como extraída.

## Diez preguntas para copiar

La primera pregunta corresponde al test. Las otras nueve preguntas son ejercicios para su propia base de conocimientos. Las referencias a las fuentes en las grabaciones se refieren a los datos de ejemplo.

1. ¿Qué plantas y líneas están vinculadas a Demo Nord a través de P7? Muestra las relaciones con fuentes.
2. ¿Qué productos suministra Demo Nord según las fuentes?
3. ¿Qué línea de la planta Norte utiliza P7?
4. ¿Qué bomba se emplea en L2?
5. ¿Por qué L3 no pertenece a la conversión de P7?
6. ¿Qué plantas dependen del mismo tipo de bomba?
7. ¿Qué pruebas están vinculadas a P7?
8. ¿Qué relación existe entre Demo Nord y la planta Oeste?
9. ¿Para qué relaciones falta una prueba sobre subproveedores?
10. ¿A qué líneas debería dirigirse Compras en caso de una avería de P7?

## Cuándo debería cambiar

Para el cálculo del valor del pedido utilice el agente de tablas. Para normas o responsabilidades abra el wiki.

[Standard](standard.md) · [Thorough](thorough.md) · [Preguntas al wiki](wiki-questioner.md) · [Analista de datos DocBits](docbits-data-analyst.md)

## Seguir trabajando en equipo

Para revisiones recurrentes puede configurar un agente propio con los accesos de lectura necesarios. Pruebe el encargo primero en el chat. Una futura automatización limítemela a un borrador interno y revise el historial antes de cada uso periódico.

### Instrucción para el agente propio

```text
Determine para cada notificación del proveedor los productos, plantas y líneas afectados. Indique la fuente de cada conexión. Señale las conexiones indirectas y las evidencias faltantes para la dirección de planta.
```

[Colaboración de varios agentes](../multi-agent.md) · [Configurar agentes propios](../agents.md) · [Automatizaciones](../automations.md) · [Base de conocimiento y búsqueda](../knowledge-bases-and-search.md)

[Volver a la selección](../choose-the-right-agent.md)
