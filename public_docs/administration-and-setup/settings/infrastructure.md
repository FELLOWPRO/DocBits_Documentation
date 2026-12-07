# Infraestructura

La página **Infrastructure** ofrece a los administradores una vista de solo lectura de dónde se ejecuta cada parte de la plataforma (EU o US), cómo recorre un documento DocBits y si el procesamiento está en buen estado. Aquí no se configura nada; las únicas acciones son enlaces a las páginas donde se cambia algo (**Activate**, **Edit**) y botones **Refresh** o **Retry**.

> **Acceso:** Infrastructure es una página solo para administradores. Abra **Ajustes → Organización y acceso → Infrastructure**.

La página tiene seis pestañas. **Document flow** se abre por defecto. Cada pestaña se puede abrir directamente mediante un enlace, de modo que otras páginas de ajustes pueden llevarle al lugar correcto.

| Pestaña | Responde a |
|-----|---------|
| **Document flow** | ¿Cómo recorre un documento DocBits y qué pasos opcionales están activos para su organización? |
| **Import channels** | ¿Qué carpetas FTP y buzones de correo electrónico aportan documentos a su organización? |
| **Search index** | ¿Está activo el índice de búsqueda y cuántos de sus documentos están indexados? |
| **Architecture** | ¿Dónde se ejecuta cada componente y están sanos los críticos? (Antes se llamaba **Topology**.) |
| **Processing** | ¿Se ejecutan los pasos del procesamiento de documentos y se acumula trabajo? |
| **Scheduled Tasks** | ¿Se ejecutan a tiempo las tareas recurrentes en segundo plano? |

## Document flow

La pestaña **Document flow** muestra un diagrama estático del camino que sigue un documento. No está animado.

* **Entrada:** **Email inbox**, **FTP folder** y **Web upload**. Email y FTP muestran un contador como «2 of 3 active» o «not set up», además de una insignia de región; al hacer clic en ellos se abre **Import channels**. Web upload siempre está activado.
* **Etapas:** API, OCR, Extraction, PO Matching, Auto Accounting y Export.
* **Almacenes de datos:** una barra situada debajo muestra **Database** y **File storage**.

PO Matching y Auto Accounting son opcionales. Cada uno lleva una insignia **Active** o **Inactive**. Una etapa inactiva aparece en gris y ofrece un enlace **Activate**: para PO Matching lleva a **Document Types**, para Auto Accounting a los ajustes del módulo **Order & Finance**.

## Import channels

La pestaña **Import channels** enumera las fuentes que alimentan su organización. Use el conmutador de la parte superior para mostrar **FTP folder** o **Email inbox**. El botón **Edit** abre los ajustes de importación, donde se cambian.

* **FTP folder:** un aviso de región indica si el destino FTP se ejecuta en la región de su organización y nombra el host de destino. Debajo, cada fuente muestra su tipo y la URL del servidor, una insignia **Active** o **Inactive**, el directorio de importación, el directorio de archivo, si se incluyen subcarpetas y una región alternativa si se ha establecido. Las credenciales nunca se muestran.
* **Email inbox:** cada buzón muestra su dirección, protocolo, carpeta, si es un buzón compartido y una insignia **Active** o **Inactive**.

Si no hay nada configurado, la pestaña lo indica. Si la carga falla, use **Retry**.

## Search index

La pestaña **Search index** muestra hasta qué punto están indexados sus documentos para la búsqueda.

* Si el módulo de búsqueda de texto completo está desactivado, un aviso indica que no está activo y ofrece **Activate**, que lleva a los ajustes del módulo **Dashboards & Analytics**.
* En caso contrario, la pestaña muestra el camino desde la base de datos hasta el índice de búsqueda con insignias de región y tres barras de cobertura: **slim**, **text** y **vector**. Cada barra compara los documentos indexados con los documentos de la base de datos y muestra un porcentaje. La barra vector indica **off** cuando la búsqueda vectorial no está habilitada para su organización.
* Aparece una indicación cuando la base de datos y el índice de búsqueda se ejecutan en regiones distintas. Use **Retry** si la carga falla.

## Architecture

La pestaña **Architecture** dibuja la plataforma como carriles de tarjetas de componentes: Edge / Web, Core API, Import, Background Services, Modules, Data y Authentication. Las flechas muestran las conexiones entre las tarjetas. No hay conmutador de vista ni control de reproducción o «live»; el diagrama es una instantánea tomada al abrir la pestaña.

Un aviso encima del diagrama resume la comprobación de regiones:

* **Verde**: todos los componentes se ejecutan en la región de su organización y el aviso indica esa región (por ejemplo **EU**). No se muestra mientras haya un aviso de advertencia.
* **Rojo**: un componente crítico se ejecuta fuera de la región de su organización («A component is in the WRONG region»).
* **Ámbar**: **Cross-region (non-blocking)** nombra componentes no críticos que están en otra región. Es una diferencia de región, no un fallo.

Cada tarjeta muestra el nombre del componente y una insignia de región, con el host en un tooltip. Los componentes críticos (Database, Cache/Queue y Search Store) muestran además un punto de estado: verde con la latencia en milisegundos cuando el componente responde, rojo cuando no lo hace.

| Insignia | Significado |
|-------|---------|
| **EU ✓** / **US ✓** | El componente se ejecuta en la región de su organización. |
| **SHARED** | Un componente global, como la CDN, que no tiene una región única. Es lo esperado. |
| **EU ⓘ** / **US ⓘ** | El componente se ejecuta en otra región y se informa como aviso. |
| **EU ⚠** / **US ⚠** | El componente se ejecuta en otra región y se informa como error. Consúltelo con el soporte. |
| **N/A** | No se conoce la región de este componente. |

### Módulos opcionales

Las tarjetas de Full-Text Search, DocFlow, Auto-Accounting y DocNet llevan una insignia **Active** o **Inactive**. Un módulo inactivo ofrece **Activate**, que lleva a los ajustes del módulo: **Dashboards & Analytics** para Full-Text Search, **Document Integration** para DocFlow y DocNet, y **Order & Finance** para Auto-Accounting. PO Matching aparece solo en la pestaña **Document flow**.

## Processing

La pestaña **Processing** muestra cuándo se ejecutó por última vez cada paso del procesamiento de documentos de su organización. **Refresh** vuelve a cargar las cifras.

| Columna | Descripción |
|--------|-------------|
| **Process** | El paso de procesamiento: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction y PO Match. Un paso solo aparece cuando tiene datos. |
| **Last run** | Cuánto tiempo hace que se ejecutó el paso por última vez. Pase el cursor por encima para ver la marca de tiempo exacta. **Never run yet** significa que ningún documento ha llegado todavía a este paso. |
| **Status** | Una o varias insignias (véase más abajo). |

Las insignias de estado son señales independientes y los números cuentan tareas:

* Insignia roja **Errors (N)**: `N` tareas han fallado en este paso durante las últimas 24 horas.
* Insignia ámbar **In progress (N)**: `N` tareas están abiertas (pendientes o iniciadas), sea cual sea su antigüedad. Se incluyen las tareas atascadas desde hace mucho tiempo, por lo que un número persistentemente alto merece investigarse.
* Insignia verde **OK**: no hay errores en las últimas 24 horas ni tareas abiertas.

Como los errores y las tareas abiertas se cuentan por separado, un paso puede mostrar ambas insignias a la vez.

## Scheduled Tasks

La pestaña **Scheduled Tasks** enumera las tareas recurrentes en segundo plano que mantienen DocBits en funcionamiento, por ejemplo actualizaciones de caché, alertas de estado, tiempos de espera de documentos y sincronizaciones salientes. Estas tareas pertenecen a toda la instancia de DocBits, no a su organización, por lo que la lista es la misma para todas las organizaciones de esa instancia. **Refresh** vuelve a cargar las cifras.

| Columna | Descripción |
|--------|-------------|
| **Task** | El nombre de la tarea programada, con los separadores sustituidos por espacios. |
| **Last run** | Cuánto tiempo hace que se ejecutó por última vez. Pase el cursor por encima para ver la marca de tiempo exacta. **Never run yet** significa que aún no se ha ejecutado. |
| **Status** | Estado de la programación (véase más abajo). |

| Estado | Significado |
|--------|---------|
| **On schedule** (verde) | La tarea se ejecuta en el intervalo previsto. |
| **Delayed** (rojo) | La siguiente ejecución está atrasada. Investíguelo o consúltelo con el soporte. |
| **Unknown** (gris) | No se ha podido determinar el estado de la programación. |
