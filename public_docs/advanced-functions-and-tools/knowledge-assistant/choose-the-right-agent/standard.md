# Standard · Encontrar una fecha

Está llamando a la planta y necesita la fecha de fin de suministro de P7. Basta una pregunta precisa por un único valor.

## Cómo preparar el ejercicio

[Descargar el paquete de ejercicios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/P7-V57-es.zip)

El ZIP contiene seis PDF ficticios y un archivo CSV. Descomprímalo. Para el primer intento basta K57.pdf. Para comparar los cinco agentes necesita una base de conocimiento de ejercicios propia.

**Archivos** · K57.pdf

1. Abra las bases de conocimiento en Company Brain. Cree una base de conocimiento basada en documentos y llámela P7 Demo · V57. Utilice un área de pruebas con acceso restringido.
2. Abra los ajustes avanzados antes de subir los archivos. Active la búsqueda RAG para fragmentos de texto y, para el ejercicio de wiki, active además la creación automática de páginas wiki. Para las relaciones siga primero la guía del grafo de conocimiento.

Guarde la base de conocimiento. Añada los siete archivos descomprimidos como documentos e inicie el procesamiento. Revise la lista de archivos. Un texto indexable no significa que wiki y grafo estén ya listos.

## Probar en el chat

1. Abra un chat nuevo. Haga clic bajo el campo de entrada en el agente actual y seleccione el nombre de la tabla. Escriba @V57 y seleccione la base de conocimiento en la lista de resultados. Una sola coincidencia de archivo limita la pregunta a ese archivo.
2. Antes de enviar, revise el nombre sobre el campo de entrada. Elimine fuentes ajenas con la cruz. Restrinja el acceso adicionalmente mediante los permisos.
3. Abra K57.pdf mediante el clip o seleccione la base de conocimiento del ejercicio. Formule la pregunta indicando el identificador del documento. Abra la referencia de la fuente junto a la fecha.

Si solo ve archivos individuales, compruebe si se encuentra en la organización correcta y si dispone de permisos de lectura para la base de conocimientos. Seleccione entre los resultados la colección con el icono de carpeta.

```text
¿A qué fecha finaliza según K57 el suministro de P7? Indica la fuente. Responde en español en un máximo de tres frases cortas con fuentes.
```

<figure><img src="../../../.gitbook/assets/cb-select-es-in1.png" alt="Pregunta inicial · Standard"><figcaption><p>Pregunta inicial · Standard</p></figcaption></figure>

## Respuesta de la prueba

La captura muestra una prueba con los originales alemanes de los archivos de ejercicios. En la descarga encontrará la versión en su idioma. Las designaciones de archivo y las cifras se mantienen iguales. La redacción y las localizaciones pueden diferir.

<figure><img src="../../../.gitbook/assets/cb-select-es-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

Abra la fuente citada y compare la respuesta con la solución de control. Si falta un enlace a la fuente, abra el archivo directamente en la base de conocimiento. Una respuesta sola aún no muestra qué herramienta ha utilizado realmente el agente.

### Solución de control

K57 confirma la fecha de fin de suministro de P7 el 30.09.2027. El 15.06.2027 es la fecha de recepción del documento. Esta fuente no dice nada sobre P8.

### Si falta algo

Deje fuera K57 y pregunte por la fecha de recepción del documento. En el contrato solo figura la norma sobre la documentación. No confunda la vigencia del contrato con la recepción de la rescisión.

## Diez preguntas para copiar

La primera pregunta corresponde al test. Las otras nueve preguntas son ejercicios para su propia base de conocimientos. Las referencias a las fuentes en las grabaciones se refieren a los datos de ejemplo.

1. ¿A qué fecha finaliza según K57 el suministro de P7? Indica la fuente.
2. ¿Cuándo se recibió el documento K57?
3. ¿Quién envió la cancelación?
4. ¿Qué bomba se menciona en K57?
5. ¿Según K57, hay ya un proveedor alternativo confirmado?
6. ¿Cuándo finaliza la vigencia del contrato original V57?
7. ¿De qué duración es el plazo de preaviso en V57?
8. ¿Qué productos menciona V57?
9. ¿Quién documenta según V57 la recepción?
10. ¿Cómo se llama el certificado de inspección para P7 según W57?

## Cuándo debería cambiar

En cuanto haya dos fechas sobre la mesa, compare el contrato original y la adenda con el segundo agente.

[Thorough](thorough.md) · [Preguntas al wiki](wiki-questioner.md) · [Analista de datos DocBits](docbits-data-analyst.md) · [Experto en grafo de conocimiento](knowledge-graph-expert.md)

## Seguir trabajando en equipo

Para revisiones recurrentes puede configurar un agente propio con los accesos de lectura necesarios. Pruebe el encargo primero en el chat. Una futura automatización limítemela a un borrador interno y revise el historial antes de cada uso periódico.

### Instrucción para el agente propio

```text
Registre para cada nueva rescisión la fecha de recepción, el producto afectado, la fecha de fin de suministro y la ubicación de la fuente. Marque los datos desconocidos y remítalos al compras para su verificación.
```

[Colaboración de varios agentes](../multi-agent.md) · [Configurar agentes propios](../agents.md) · [Automatizaciones](../automations.md) · [Base de conocimiento y búsqueda](../knowledge-bases-and-search.md)

[Volver a la selección](../choose-the-right-agent.md)
