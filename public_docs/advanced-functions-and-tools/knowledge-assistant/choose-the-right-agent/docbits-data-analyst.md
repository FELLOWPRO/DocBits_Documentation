# Analista de datos DocBits · Calcular con tablas

Compras necesita un importe para los pedidos afectados. Las líneas de P8 y los pedidos cancelados distorsionarían la suma.

## Cómo preparar el ejercicio

[Descargar el paquete de ejercicios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/es/public_docs/.gitbook/assets/P7-V57-es.zip)

El ZIP contiene seis PDF ficticios y un archivo CSV. Descomprímalo. Para el primer intento basta K57.pdf. Para comparar los cinco agentes necesita una base de conocimiento de ejercicios propia.

**Archivos** · B57.csv · B57.pdf

1. Abra las bases de conocimiento en Company Brain. Cree una base de conocimiento basada en documentos y llámela P7 Demo · V57. Utilice un área de pruebas con acceso restringido.
2. Abra los ajustes avanzados antes de subir los archivos. Active la búsqueda RAG para fragmentos de texto y, para el ejercicio de wiki, active además la creación automática de páginas wiki. Para las relaciones siga primero la guía del grafo de conocimiento.

Guarde la base de conocimiento. Añada los siete archivos descomprimidos como documentos e inicie el procesamiento. Revise la lista de archivos. Un texto indexable no significa que wiki y grafo estén ya listos.

## Probar en el chat

1. Abra un chat nuevo. Haga clic bajo el campo de entrada en el agente actual y seleccione el nombre de la tabla. Escriba @V57 y seleccione la base de conocimiento en la lista de resultados. Una sola coincidencia de archivo limita la pregunta a ese archivo.
2. Antes de enviar, revise el nombre sobre el campo de entrada. Elimine fuentes ajenas con la cruz. Restrinja el acceso adicionalmente mediante los permisos.
3. Seleccione la base de conocimiento con B57.csv. Lea la regla de cálculo en B57.pdf. Pregunte por producto, estado, cantidad y precio unitario. Indique las líneas utilizadas y compare la suma con la tabla original.

**Analista de datos DocBits** ↔ DocBits Datenanalyst

Si solo ve archivos individuales, compruebe si se encuentra en la organización correcta y si dispone de permisos de lectura para la base de conocimientos. Seleccione entre los resultados la colección con el icono de carpeta.

```text
¿Cuál es el valor neto confirmado para P7 por planta y en total? Multiplica cantidad por precio unitario y excluye las anulaciones. Responde en español en un máximo de tres frases cortas con fuentes.
```

<figure><img src="../../../.gitbook/assets/cb-select-es-in4.png" alt="Pregunta inicial · Analista de datos DocBits"><figcaption><p>Pregunta inicial · Analista de datos DocBits</p></figcaption></figure>

## Respuesta de la prueba

La captura muestra una prueba con los originales alemanes de los archivos de ejercicios. En la descarga encontrará la versión en su idioma. Las designaciones de archivo y las cifras se mantienen iguales. La redacción y las localizaciones pueden diferir.

<figure><img src="../../../.gitbook/assets/cb-select-es-out4.png" alt="Analista de datos DocBits · B57.csv · B57.pdf"><figcaption><p>Analista de datos DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Abra la fuente citada y compare la respuesta con la solución de control. Si falta un enlace a la fuente, abra el archivo directamente en la base de conocimiento. Una respuesta sola aún no muestra qué herramienta ha utilizado realmente el agente.

### Solución de control

Para P7, B01 y B02 en la planta Norte suman 1900 EUR. B03 en la planta Sur da 1200 EUR. El valor neto confirmado es 3100 EUR. B04 está cancelado y B05 pertenece a P8. El importe es un valor de pedido, no una previsión de sobrecostes.

El archivo CSV no indica la moneda. B57.pdf confirma que los precios unitarios están en euros.

Solo los pedidos confirmados de P7 cuentan para el valor neto afectado. La columna cantidad contiene unidades. El precio unitario está indicado en EUR. Las líneas canceladas no se contabilizan.

| Pedido | Planta | Producto | Estado | Cantidad | Precio unitario (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Norte | P7 | Confirmado | 10 | 120 |
| B02 | Norte | P7 | Confirmado | 5 | 140 |
| B03 | Sur | P7 | Confirmado | 8 | 150 |
| B04 | Norte | P7 | Cancelado | 3 | 120 |
| B05 | Oeste | P8 | Confirmado | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### Si falta algo

Si la tabla no se encuentra, verifique la importación del archivo CSV o Excel y los nombres de las columnas. B57.pdf por sí solo no contiene importes. Ante una desviación, controle el estado, el producto y el formato de los números.

## Diez preguntas para copiar

La primera pregunta corresponde al test. Las otras nueve preguntas son ejercicios para su propia base de conocimientos. Las referencias a las fuentes en las grabaciones se refieren a los datos de ejemplo.

1. ¿Cuál es el valor neto confirmado para P7 por planta y en total? Multiplica cantidad por precio unitario y excluye las anulaciones.
2. ¿Cuántos pedidos confirmados para P7 contiene la tabla?
3. ¿Cuántas unidades de P7 están confirmadas por planta?
4. ¿Cuál es el valor del pedido anulado?
5. ¿Qué filas has utilizado para el valor confirmado de P7?
6. ¿Cuál es el valor neto confirmado de P8?
7. ¿Cuál es la diferencia entre los valores confirmados de P7 y P8?
8. ¿Qué proporción del valor confirmado de P7 corresponde a la planta Sur?
9. ¿Cuál sería el resultado para P7 si se incluyera erróneamente la anulación?
10. ¿Coinciden las sumas de las plantas con el valor total de todos los pedidos confirmados?

## Cuándo debería cambiar

Si quiere saber si el pedido se registra en la adenda, cambie a la comparación de contratos. Para la relación entre pedido y línea necesita además una evidencia de uso.

[Standard](standard.md) · [Thorough](thorough.md) · [Preguntas al wiki](wiki-questioner.md) · [Experto en grafo de conocimiento](knowledge-graph-expert.md)

## Seguir trabajando en equipo

Para revisiones recurrentes puede configurar un agente propio con los accesos de lectura necesarios. Pruebe el encargo primero en el chat. Una futura automatización limítemela a un borrador interno y revise el historial antes de cada uso periódico.

### Instrucción para el agente propio

```text
Calcule para cada nueva lista de pedidos los valores netos confirmados por producto y planta. Indique los filtros, las líneas utilizadas y una suma de control. Presente las líneas incompletas para su verificación.
```

[Colaboración de varios agentes](../multi-agent.md) · [Configurar agentes propios](../agents.md) · [Automatizaciones](../automations.md) · [Base de conocimiento y búsqueda](../knowledge-bases-and-search.md)

[Volver a la selección](../choose-the-right-agent.md)
