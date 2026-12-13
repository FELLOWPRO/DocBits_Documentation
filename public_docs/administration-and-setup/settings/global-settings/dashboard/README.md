# Panel

## Descripción general

Los ajustes del Panel permiten a los administradores controlar cómo se comporta el panel de DocBits para la organización: cuándo se borran los filtros, quién puede asignar o reiniciar documentos, qué filtros de estado se ofrecen y durante cuánto tiempo siguen visibles los pedidos entregados. Los cambios afectan a todos los usuarios de la organización, así que acuérdelos con las personas que trabajan a diario con el panel.

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-general-history-action-en-20261101.png" alt="Controles generales del Panel para restablecer filtros, actualización automática y exportación del panel, seguidos de los permisos de acción y los controles de documentos"><figcaption><p><em>Imagen · inglés</em> — Las secciones General y Acción de los ajustes del Panel.</p></figcaption></figure>

## Acceso a los ajustes del Panel

Para acceder a los ajustes del panel, navegue a:\
**Ajustes → Sistema y Administración → Panel**

Expanda una sección para revisar sus controles. Los ajustes se guardan al cambiar un interruptor, una selección o un valor numérico; **Aplicar** guarda la selección de estados personalizada.

## **General**

* **Restablecer filtros**: tres interruptores (**Después de la carga del documento**, **Después del reinicio del documento**, **Después de la exportación de documentos**) deciden cuándo se borran los filtros que un usuario ha establecido en el panel. Los tres están desactivados de forma predeterminada, por lo que los filtros permanecen como los dejó el usuario. Active uno si los usuarios deben volver a ver la lista completa después de ese paso.
* **Datos del panel**:
  * **Actualización automática del panel de control al actualizar los documentos**: un interruptor que controla si el panel recarga automáticamente sus datos cuando se actualizan los documentos. Cuando está activado, los cambios en los documentos —por ejemplo, un cambio de estado realizado por otro usuario— se recogen automáticamente, de modo que la lista siempre muestra el estado actual sin necesidad de actualizar manualmente.
  * **Exportar datos del cuadro de mandos**: esta función añade un nuevo botón **Exportar** a la barra de herramientas del panel, que permite exportar la vista actual del panel como archivo **.csv** o **.xlsx**. Para una guía paso a paso, consulte [Exportar datos del panel](../../document-processing/module/export-dashboard-data.md).

## **Historial de exportaciones**

En el **Historial de exportaciones** verá una tabla con todas las exportaciones anteriores junto con información clave de cada solicitud.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-es.png" alt="Tabla del historial de exportaciones con chips de filtro en una sola línea"><figcaption><p>Filas del historial de exportaciones con chips de filtro y contadores +N para los filtros adicionales. Las direcciones de los destinatarios están ocultas.</p></figcaption></figure>

Se incluyen los siguientes detalles:

* **Correo electrónico**: la dirección de correo electrónico del destinatario registrada para la exportación.
* **Estado**: el estado actual de la exportación (Pendiente, Completado o Fallido).
* **Solicitado en**: la fecha y hora en que se inició la exportación.
* **Completado en**: la fecha y hora en que se completó la exportación.
* **Formato**: el formato de archivo utilizado para la exportación (CSV, XLSX).
* **Filtros utilizados**: hasta tres filtros activos aparecen como chips en una sola línea. Si se aplicaron más filtros, un chip **+N** indica cuántos más hay. Pase el puntero sobre la celda de filtros para ver la lista completa en una información emergente. Se omiten los filtros con el valor **None**.

{% hint style="info" %}
Para exportar los datos del panel, la opción **Exportar datos del cuadro de mandos** de la sección [General](./#general) debe estar activa.
{% endhint %}

## **Acción**

* **Asignar a**: define quién puede asignar documentos. El valor predeterminado es **Solo para Admin**.
  * **Solo para Admin**: solo los usuarios administradores pueden asignar documentos, independientemente de los permisos otorgados a los usuarios no administradores.
  * **Todos los usuarios**: todos los usuarios que han recibido los [permisos](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) necesarios pueden asignar documentos.
* **Reiniciar**: define quién puede reiniciar documentos. El valor predeterminado es **Solo Admin y Asignado**.
  * **Solo para Admin**: solo los usuarios con privilegios de administrador pueden reiniciar documentos, independientemente de los permisos otorgados a los usuarios no administradores.
  * **Solo Admin y Asignado**: solo los usuarios con privilegios de administrador y el usuario asignado pueden reiniciar el documento.
  * **Todos los usuarios**: todos los usuarios que han recibido los [permisos](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) necesarios pueden reiniciar documentos.
  * Qué descarta un reinicio y cuándo se ofrece la entrada se describe en [Acciones de fila](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#reiniciar).

* **Acceso de entrada pendiente (días)**: define cuántos días puede abrir el documento en modo de solo lectura la persona a la que se le pidió una entrada en el flujo de actividad; después, el enlace deja de funcionar. El valor predeterminado es 14 días y el acceso también termina en cuanto el documento avanza. Consulte [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Regresar a Validación (Documentos Exportados)**: un interruptor que permite devolver a validación los documentos exportados, por ejemplo para corregir un valor después de la exportación. Está desactivado de forma predeterminada.
* **Bloquear documentos terminados**: el texto de ayuda explica que, una vez bloqueados, los documentos terminados solo se pueden archivar o pasar a un estado de error. Los flujos de trabajo que deben continuar tras la exportación utilizan el estado **Exportado**.
* **Mantener las exportaciones fallidas como error hasta que se repitan** (*Keep failed exports as error until repeated*): para una configuración de exportación inactiva iniciada por un flujo de trabajo, mantiene el **error de exportación** hasta que esa configuración vuelva a exportar correctamente. Reiniciar la exportación por sí solo no elimina el fallo, como explica el texto de ayuda del control.

## **Filtros**

**Estilo de filtro de estado** controla qué filtros de estado ofrece el panel: **Todos**, **Estático** (una lista predefinida más corta) o **A medida** (los estados que usted elige y guarda con **Aplicar**). Los pasos se describen en [Filtro de estado del panel](status-filter.md).

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-filters-advance-shipment-en-20261101.png" alt="Filtros del Panel con el estilo personalizado, la selección de estados y Aplicar, seguidos de la visibilidad de los pedidos entregados"><figcaption><p><em>Imagen · inglés</em> — La sección Filtros y el ajuste del cuadro de mandos de envíos anticipados.</p></figcaption></figure>

## Cuadro de mandos de envíos anticipados

* **Visibilidad de los pedidos entregados**: el número de días que los pedidos entregados permanecen visibles en el cuadro de mandos de envíos anticipados. Introduzca un número entero de días. Este ajuste solo es relevante si su organización utiliza el cuadro de mandos de envíos anticipados.
