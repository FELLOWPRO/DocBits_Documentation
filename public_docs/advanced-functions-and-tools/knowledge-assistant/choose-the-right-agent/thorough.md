# Thorough · Comparar varios documentos

El contrato vence en diciembre, el documento indica septiembre. Verifique en varios pasos qué norma se aplica a qué producto.

## Cómo preparar el ejercicio

[Descargar el paquete de ejercicios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/P7-V57-es.zip)

El ZIP contiene seis PDF ficticios y un archivo CSV. Descomprímalo. Para el primer intento basta K57.pdf. Para comparar los cinco agentes necesita una base de conocimiento de ejercicios propia.

**Archivos** · V57.pdf · N57.pdf · K57.pdf

1. Abra las bases de conocimiento en Company Brain. Cree una base de conocimiento basada en documentos y llámela P7 Demo · V57. Utilice un área de pruebas con acceso restringido.
2. Abra los ajustes avanzados antes de subir los archivos. Active la búsqueda RAG para fragmentos de texto y, para el ejercicio de wiki, active además la creación automática de páginas wiki. Para las relaciones siga primero la guía del grafo de conocimiento.

Guarde la base de conocimiento. Añada los siete archivos descomprimidos como documentos e inicie el procesamiento. Revise la lista de archivos. Un texto indexable no significa que wiki y grafo estén ya listos.

## Probar en el chat

1. Abra un chat nuevo. Haga clic bajo el campo de entrada en el agente actual y seleccione el nombre de la tabla. Escriba @V57 y seleccione la base de conocimiento en la lista de resultados. Una sola coincidencia de archivo limita la pregunta a ese archivo.
2. Antes de enviar, revise el nombre sobre el campo de entrada. Elimine fuentes ajenas con la cruz. Restrinja el acceso adicionalmente mediante los permisos.
3. Utilice toda la base de conocimiento del ejercicio o adjunte V57, N57 y K57. Exija una conclusión por producto. Abra las llamadas a herramientas y compare los pasajes citados.

Si solo ve archivos individuales, compruebe si se encuentra en la organización correcta y si dispone de permisos de lectura para la base de conocimientos. Seleccione entre los resultados la colección con el icono de carpeta.

```text
Compara V57, N57 y K57. ¿Cuándo finaliza el suministro de P7 y P8? Justifica ambas fechas. Responde en español en un máximo de tres frases cortas con fuentes.
```

<figure><img src="../../../.gitbook/assets/cb-select-es-in2.png" alt="Pregunta inicial · Thorough"><figcaption><p>Pregunta inicial · Thorough</p></figcaption></figure>

## Respuesta de la prueba

La captura muestra una prueba con los originales alemanes de los archivos de ejercicios. En la descarga encontrará la versión en su idioma. Las designaciones de archivo y las cifras se mantienen iguales. La redacción y las localizaciones pueden diferir.

<figure><img src="../../../.gitbook/assets/cb-select-es-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Abra la fuente citada y compare la respuesta con la solución de control. Si falta un enlace a la fuente, abra el archivo directamente en la base de conocimiento. Una respuesta sola aún no muestra qué herramienta ha utilizado realmente el agente.

### Solución de control

V57 indica el 31.12.2027. N57 adelanta el final solo para P7 al 30.09.2027. K57 confirma esa fecha. P8 sigue en el 31.12.2027. Compras necesita antes un sustituto para P7.

### Si falta algo

Elimine N57 de la copia de prueba. K57 indica la fecha de fin de suministro, pero no explica el cambio respecto a V57. Una buena respuesta señala este vacío.

## Diez preguntas para copiar

La primera pregunta corresponde al test. Las otras nueve preguntas son ejercicios para su propia base de conocimientos. Las referencias a las fuentes en las grabaciones se refieren a los datos de ejemplo.

1. Compara V57, N57 y K57. ¿Cuándo finaliza el suministro de P7 y P8? Justifica ambas fechas.
2. ¿Qué dato de V57 queda sustituido para P7 por N57?
3. ¿Se contradicen K57 y N57 respecto al fin del suministro?
4. ¿Qué conclusión sobre P8 permite únicamente K57?
5. ¿Qué datos acreditan la recepción y el fin del suministro?
6. ¿Qué documento debería abrir para verificar la vigencia de P8?
7. ¿Ha modificado la adenda los precios? Justifica tu afirmación.
8. ¿Se nombra un proveedor alternativo y está aprobado para P7?
9. ¿Qué se puede decir sin la adenda sobre la desviación del contrato?
10. Crea una lista de traspaso con norma original, cambio, prueba y pregunta pendiente.

## Cuándo debería cambiar

Para una única ubicación de la fuente basta el primer agente. Si necesita el valor de los pedidos afectados, utilice el agente de tablas.

[Standard](standard.md) · [Preguntas al wiki](wiki-questioner.md) · [Analista de datos DocBits](docbits-data-analyst.md) · [Experto en grafo de conocimiento](knowledge-graph-expert.md)

## Seguir trabajando en equipo

Para revisiones recurrentes puede configurar un agente propio con los accesos de lectura necesarios. Pruebe el encargo primero en el chat. Una futura automatización limítemela a un borrador interno y revise el historial antes de cada uso periódico.

### Instrucción para el agente propio

```text
Compare en cada nueva versión del contrato producto, fecha, excepción y fuentes. Separe la norma de la desviación. Prepare una lista de preguntas abiertas para compras.
```

[Colaboración de varios agentes](../multi-agent.md) · [Configurar agentes propios](../agents.md) · [Automatizaciones](../automations.md) · [Base de conocimiento y búsqueda](../knowledge-bases-and-search.md)

[Volver a la selección](../choose-the-right-agent.md)
