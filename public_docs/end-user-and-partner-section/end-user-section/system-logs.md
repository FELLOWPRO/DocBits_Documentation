# Registros del sistema

Si un documento no aparece tras la importación o falla una exportación, busca su número en **Registros Del Sistema**. Compara los mensajes anteriores y posteriores a la incidencia. Podrás identificar el servicio afectado, la hora y si el fallo se repite con otros documentos.

## Acceso y pestañas

Con [permisos de administración](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md), abre `/system-logs` en tu entorno de DocBits o localiza **Registros Del Sistema** en la [búsqueda rápida global](global-quick-search.md). Si no tienes acceso, [crea un ticket de soporte](technical-support-in-docbits/create-a-ticket.md). Para recopilar datos de la sesión actual del navegador, usa el [recopilador de depuración](debug-collector.md).

Las pestañas conservan sus nombres en inglés. Empieza por **Log Entries**.

| Pestaña | Función |
| --- | --- |
| **System Overview** | Ejemplos de disponibilidad del sistema y procesamiento de documentos |
| **Performance Metrics** | Gráficos previstos por organización y proveedor para detectar cuellos de botella |
| **Error Analysis** | Agrupación prevista de errores recurrentes por frecuencia |
| **Real-time Monitoring** | Vista prevista de las nuevas entradas en tiempo real |
| **Service Health** | Indicadores previstos del estado de cada servicio |
| **Log Entries** | Búsqueda, lectura y exportación de mensajes |

<figure><img src="../../.gitbook/assets/system-logs-overview-es.png" alt="Pestaña System Overview con el indicador HEALTHY en los registros del sistema"><figcaption><p>HEALTHY es un valor fijo de demostración. Investiga el incidente en Log Entries.</p></figcaption></figure>

## Localizar una operación

1. Selecciona **Fecha de inicio** y **Fecha final** con los iconos de calendario. Al abrir la página se consultan los últimos siete días.
2. En **Nivel de registro**, selecciona por ejemplo **ERROR**. Elige el componente en **Servicio**. La consulta inicial usa `doc2-api` aunque el campo esté vacío.
3. Introduce el número de documento o el identificador de lote en **Buscar texto**. Pulsa **Applicar filtros**, tal como aparece en pantalla. **Borrar** restablece los últimos siete días y quita los filtros sin eliminar los registros.

<figure><img src="../../.gitbook/assets/system-logs-filters-es.png" alt="Filtros de fecha, nivel, servicio y texto con cinco tarjetas y las columnas de la tabla"><figcaption><p>Se han ocultado las cifras. Selecciona Errores para ver solo las entradas de ese nivel.</p></figcaption></figure>

## Interpretar los recuentos y los mensajes

Las tarjetas **Registros totales**, **Errores**, **Advertencia**, **Información** y **Depurar** tienen en cuenta el servicio y el texto de búsqueda. Siempre abarcan siete días, aunque cambies las fechas de la lista. Selecciona una tarjeta para filtrar por nivel o el total para quitar ese filtro.

En **Vista de tabla**, abre una fila para leer la marca de tiempo, el nivel, el servicio y el mensaje completo. Usa las flechas para recorrer las entradas y **×** para cerrar los detalles. Debajo de la tabla puedes cambiar de página y ajustar la cantidad de entradas por página.

## Exportar registros para soporte

Cambia a **Vista en bruto** para ver las mismas entradas como texto. Pulsa **Exportar registros** para solicitar un archivo de texto con los datos filtrados.

<figure><img src="../../.gitbook/assets/system-logs-raw-es.png" alt="Botón de exportación junto al selector de vista de tabla y vista en bruto"><figcaption><p>La opción de exportación aparece en la vista en bruto.</p></figcaption></figure>

Antes de adjuntar el archivo, comprueba el intervalo y los mensajes incluidos. Retira los datos confidenciales. Si la lista no se carga, indica en el ticket la hora, el servicio y el mensaje de error que aparece en pantalla.
