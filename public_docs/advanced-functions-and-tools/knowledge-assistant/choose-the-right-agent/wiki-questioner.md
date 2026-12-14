# Preguntas al wiki · Comprender un proceso

Una nueva compañera asume compras. Todavía no conoce los nombres de los archivos y quiere entender quién prepara un cambio y quién lo confirma.

## Cómo preparar el ejercicio

[Descargar el paquete de ejercicios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/P7-V57-es.zip)

El ZIP contiene seis PDF ficticios y un archivo CSV. Descomprímalo. Para el primer intento basta K57.pdf. Para comparar los cinco agentes necesita una base de conocimiento de ejercicios propia.

**Archivos** · W57.pdf

1. Abra las bases de conocimiento en Company Brain. Cree una base de conocimiento basada en documentos y llámela P7 Demo · V57. Utilice un área de pruebas con acceso restringido.
2. Abra los ajustes avanzados antes de subir los archivos. Active la búsqueda RAG para fragmentos de texto y, para el ejercicio de wiki, active además la creación automática de páginas wiki. Para las relaciones siga primero la guía del grafo de conocimiento.

<figure><img src="../../../.gitbook/assets/cb-select-es-index.png" alt="Base de conocimiento y búsqueda"><figcaption><p>Base de conocimiento y búsqueda</p></figcaption></figure>

Guarde la base de conocimiento. Añada los siete archivos descomprimidos como documentos e inicie el procesamiento. Revise la lista de archivos. Un texto indexable no significa que wiki y grafo estén ya listos.

## Probar en el chat

1. Abra un chat nuevo. Haga clic bajo el campo de entrada en el agente actual y seleccione el nombre de la tabla. Escriba @V57 y seleccione la base de conocimiento en la lista de resultados. Una sola coincidencia de archivo limita la pregunta a ese archivo.
2. Antes de enviar, revise el nombre sobre el campo de entrada. Elimine fuentes ajenas con la cruz. Restrinja el acceso adicionalmente mediante los permisos.
3. Abra la pestaña Wiki en la base de conocimiento. Espere a que se generen las páginas. Comience en el chat con la pregunta de proceso. Siga un enlace temático hasta la instrucción de trabajo W57.

**Preguntas al wiki** ↔ Wiki-Fragen

Si solo ve archivos individuales, compruebe si se encuentra en la organización correcta y si dispone de permisos de lectura para la base de conocimientos. Seleccione entre los resultados la colección con el icono de carpeta.

```text
¿Cómo se realiza el cambio de proveedor para P7? Muestra las responsabilidades y enlaza las páginas del wiki. Responde en español en un máximo de tres frases cortas con fuentes.
```

<figure><img src="../../../.gitbook/assets/cb-select-es-in3.png" alt="Pregunta inicial · Preguntas al wiki"><figcaption><p>Pregunta inicial · Preguntas al wiki</p></figcaption></figure>

## Respuesta de la prueba

La captura muestra una prueba con los originales alemanes de los archivos de ejercicios. En la descarga encontrará la versión en su idioma. Las designaciones de archivo y las cifras se mantienen iguales. La redacción y las localizaciones pueden diferir.

<figure><img src="../../../.gitbook/assets/cb-select-es-out3.png" alt="Preguntas al wiki · W57.pdf"><figcaption><p>Preguntas al wiki · W57.pdf</p></figcaption></figure>

Abra la fuente citada y compare la respuesta con la solución de control. Si falta un enlace a la fuente, abra el archivo directamente en la base de conocimiento. Una respuesta sola aún no muestra qué herramienta ha utilizado realmente el agente.

### Solución de control

Compras registra la rescisión y determina las plantas. El equipo de calidad verifica Z17 y Z18. Si falta una fecha, la solicita por escrito. Solo después de la verificación, la dirección de planta confirma el cambio.

### Si falta algo

Verifique sin W57 si la responsabilidad de la confirmación queda abierta. Si faltan páginas del wiki, verifique la indexación, la generación automática y el estado de procesamiento. Para una cita exacta lea W57 en el original.

## Diez preguntas para copiar

La primera pregunta corresponde al test. Las otras nueve preguntas son ejercicios para su propia base de conocimientos. Las referencias a las fuentes en las grabaciones se refieren a los datos de ejemplo.

1. ¿Cómo se realiza el cambio de proveedor para P7? Muestra las responsabilidades y enlaza las páginas del wiki.
2. ¿Qué pasos realiza Compras tras la recepción de una cancelación?
3. ¿Qué pruebas verifica el assurance de calidad?
4. ¿Quién confirma la conversión?
5. ¿Cómo actúa el equipo cuando falta una fecha?
6. ¿Por qué no basta un borrador para la conversión?
7. ¿Dónde encuentro la instrucción de trabajo original para el traspaso?
8. ¿Qué artículos debería leer primero una nueva compañera?
9. ¿Qué debería saber el sustituto sobre P7 y P8?
10. ¿Qué puntos para la incorporación siguen pendientes en el wiki?

## Cuándo debería cambiar

Utilice la búsqueda de documentos para la redacción exacta. Si quiere saber qué línea de la planta está afectada, verifique las relaciones en el grafo de conocimiento.

[Standard](standard.md) · [Thorough](thorough.md) · [Analista de datos DocBits](docbits-data-analyst.md) · [Experto en grafo de conocimiento](knowledge-graph-expert.md)

## Seguir trabajando en equipo

Para revisiones recurrentes puede configurar un agente propio con los accesos de lectura necesarios. Pruebe el encargo primero en el chat. Una futura automatización limítemela a un borrador interno y revise el historial antes de cada uso periódico.

### Instrucción para el agente propio

```text
Use las páginas aprobadas del wiki para crear una lista de comprobación para quien asuma la tarea. Indique la tarea, el rol responsable y la fuente original. Señale las evidencias faltantes y las instrucciones obsoletas.
```

[Colaboración de varios agentes](../multi-agent.md) · [Configurar agentes propios](../agents.md) · [Automatizaciones](../automations.md) · [Base de conocimiento y búsqueda](../knowledge-bases-and-search.md)

[Volver a la selección](../choose-the-right-agent.md)
