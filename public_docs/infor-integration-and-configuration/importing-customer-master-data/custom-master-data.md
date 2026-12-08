---
description: Configure una plantilla de datos maestros personalizados o un endpoint de API en DocBits.
---

# Datos maestros personalizados

Los datos maestros personalizados le permiten conectar DocBits con uno de sus propios endpoints de API y usar los datos que devuelve como datos maestros —por ejemplo, su propia tabla de proveedores o de artículos— junto con los datos que DocBits mantiene por usted. Antes de empezar, prepare con su administrador de integración la URL de la API, los datos de autenticación y un ejemplo de respuesta.

## Activar los datos maestros personalizados

Los datos maestros personalizados son un módulo. Para activarlo, vaya a **Ajustes → Procesamiento de documentos → Módulo → Document Integration** y active el interruptor **Custom Master Data** en la sección **Document type configuration**.

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-es.png" alt="Página de módulos de los ajustes, sección Document Integration, con el interruptor Custom Master Data"><figcaption><p>El interruptor Custom Master Data en la sección Document Integration</p></figcaption></figure>

Para más información sobre los módulos, véase [Módulo](../../administration-and-setup/settings/document-processing/module/README.md).

## Abrir el diálogo Custom Master Data

Con el módulo activo, vaya a **Ajustes → Procesamiento de documentos → Búsqueda de datos maestros**. En la lista de grupos de datos maestros de la izquierda, haga clic en el icono de **ajustes** junto a **Datos de la API ERP** para abrir el diálogo **Datos maestros personalizados**. El icono más junto a **Importado** sirve para cargas de CSV, no para endpoints de API.

<figure><img src="../../.gitbook/assets/site-extra-master-data-overview-es.png" alt="Página de la Búsqueda de datos maestros con la lista de grupos de datos maestros a la izquierda"><figcaption><p>Búsqueda de datos maestros: el icono de ajustes junto a ERP API Data abre el diálogo Custom Master Data</p></figcaption></figure>

El diálogo enumera sus tablas de datos maestros personalizados con **Nombre**, **Mode**, **Método** y **Tipo De Aplicación**, y ofrece dos formas de añadir una nueva:

- **Crear plantilla**: defina un preajuste reutilizable que podrá elegir al crear endpoints.
- **Crear punto final**: conecte una tabla de datos maestros que DocBits rellena desde su API.

<figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-es.png" alt="Diálogo Datos maestros personalizados con los botones Crear plantilla y Crear punto final y la lista de endpoints existentes"><figcaption><p>El diálogo Datos maestros personalizados con Crear plantilla y Crear punto final</p></figcaption></figure>

Cada conexión existente tiene cuatro acciones de fila:

* **Edit** abre la configuración del endpoint.
* **Trigger Endpoint** ejecuta la llamada a la API de inmediato, sin esperar a la siguiente consulta automática.
* **Clear data** elimina todos los registros del conjunto de datos, incluidos los de otras fuentes, como una carga de CSV. La configuración del endpoint se conserva, de modo que puede volver a activarlo; hasta entonces, las consultas que usan el conjunto de datos no devuelven resultados.
* **Delete** quita la conexión de DocBits. La fuente de datos de su lado no se modifica.

## Crear una plantilla

Haga clic en **Crear plantilla** para definir un preajuste que pueda reutilizar en varios endpoints. Las plantillas se gestionan en la página **Create Preset** (**Ajustes → Búsqueda de datos maestros → Create Preset**).

El primer paso es **Select Preset**: elija si el preajuste debe usar el archivo **ION API** de su organización o **OAUTH2**. Con ION API, en la pantalla siguiente carga el archivo JSON de ION API de la organización; con OAUTH2, introduce las credenciales al configurar el preajuste.

<figure><img src="../../.gitbook/assets/site-extra-custom-master-data-preset-es.png" alt="Página Create Preset con el paso Select Preset que ofrece ION API y OAUTH2"><figcaption><p>Create Preset — Select Preset: ION API u OAUTH2</p></figcaption></figure>

En el paso **Configure Preset**, dé al preajuste un nombre sin espacios, elija el tipo de cuerpo y el método de la solicitud, e introduzca la URL base y la URL de la llamada a la API. El resto de pestañas describen la propia llamada:

- **Params**: parámetros de consulta como pares clave/valor.
- **Headers**: campos de encabezado HTTP como pares clave/valor.
- **Authorization**: el tipo de autenticación y sus datos JSON; el campo de carga acepta un archivo JSON de autenticación.
- **Body**: el cuerpo de la solicitud, que se envía en los métodos que lo usan.

Continúe con **Select Tabledata Path** y **Create Table with Response** como se describe más abajo para un endpoint y termine con **Done**. El preajuste guardado aparece después en el paso **Select Preset** del asistente de endpoints.

## Crear un endpoint

Haga clic en **Crear punto final** para conectar una tabla de datos maestros. El asistente tiene cuatro pasos.

### Paso 1 — Select Preset

Elija el punto de partida: **Blank** para configurarlo todo usted mismo, **ION API** para rellenar previamente la autenticación con el archivo ION API de su organización, **OAUTH2** para rellenar previamente la autenticación OAuth2, o una de sus plantillas guardadas.

<figure><img src="../../.gitbook/assets/site-extra-custom-master-data-template-es.png" alt="Página Create con el paso Select Preset que ofrece Blank, ION API, OAuth2 y plantillas guardadas"><figcaption><p>Create Endpoint — Select Preset: Blank, ION API, OAuth2 o una plantilla guardada</p></figcaption></figure>

### Paso 2 — Configure API Endpoint

Introduzca un **Endpoint Name** sin espacios; este nombre pasa a ser el nombre de su tabla de datos maestros.

Active **Dynamic Lookup Population Based on Document Fields** si la consulta debe depender del documento que se está procesando. DocBits rellena entonces los marcadores de posición de la llamada a la API —en la URL, en los parámetros de consulta o en los encabezados— con valores tomados del documento actual, de modo que la llamada pueda devolver datos que correspondan a ese documento.

Seleccione el **Body Type** y el **Method** de la llamada e introduzca la **Base URL**. Las pestañas siguientes describen la llamada:

- **Params**: parámetros de consulta como pares clave/valor; con el relleno dinámico de la consulta, los valores pueden proceder de campos del documento.
- **Headers**: campos de encabezado HTTP como pares clave/valor, que se añaden con **Add New**.
- **Authorization**: el tipo de autenticación y sus datos JSON. Los tipos disponibles dependen del preajuste seleccionado.
- **Body**: el cuerpo de la solicitud para los métodos que lo envían. **Beautify** da formato al JSON para facilitar su lectura.

Use **Continue** para avanzar; **Back** vuelve al paso anterior sin perder sus entradas.

### Paso 3 — Select Tabledata Path

Introduzca la **ruta JSON**, en notación de puntos, del campo de la respuesta de la API que contiene los datos de la tabla. La página muestra la respuesta de la API junto a los datos extraídos para que pueda comprobar si la ruta selecciona las entradas correctas. Para más información sobre la notación de puntos, véase [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Paso 4 — Create Table with Response

Asigne los valores de la respuesta a las columnas que desea crear: introduzca un nombre para la columna y el valor correspondiente de la respuesta y haga clic en **Add**. Use **Test Extraction** para comprobar que DocBits lee los valores que espera antes de guardar.

Por último, haga clic en **Done** para que se cree y se rellene su nueva tabla de datos maestros.

Para saber cómo encontrar y usar los datos maestros una vez configurados, véase [Búsqueda de datos maestros](../../administration-and-setup/settings/document-processing/master-data-lookup.md).
