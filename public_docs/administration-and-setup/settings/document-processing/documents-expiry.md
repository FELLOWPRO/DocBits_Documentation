# Caducidad de documentos

**Documents Expiry** controla durante cuánto tiempo conserva DocBits sus documentos. Transcurrido el período que elija, DocBits elimina los documentos automáticamente. Los ajustes se aplican a toda la organización y solo los administradores pueden cambiarlos. Utilícelo para cumplir sus propias normas de conservación y los requisitos de protección de datos, y para mantener bajo control la cantidad de datos almacenados.

{% hint style="warning" %}
La eliminación se produce automáticamente y se aplica a todos los documentos más antiguos que el período elegido. También se aplica **con carácter retroactivo**: al guardar un período, los documentos que ya son más antiguos que ese período se eliminan en la siguiente ejecución de la limpieza, que sigue en pocos minutos y no da ningún aviso previo. Con **Delete document after**, esto incluye los documentos que todavía están en proceso, por ejemplo en revisión, en aprobación o a la espera de exportación.

Los documentos eliminados se marcan como eliminados (eliminación lógica). La aplicación no ofrece ninguna forma de restaurarlos. Acuerde los períodos con los departamentos que necesitan los documentos y asegúrese de que la copia exportada en su ERP o archivo esté completa antes de que caduquen los documentos.
{% endhint %}

## Dónde encontrarlo

**Settings → Document Processing → Documents Expiry**. La página se titula **General Document Settings** y contiene una tarjeta plegable, **Documents Expiry**, que está abierta de forma predeterminada. Solo está disponible para los administradores.

No hay botón **Save**. Al cambiar una lista desplegable, el valor se guarda de inmediato y se muestra el mensaje *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/documents-expiry-full-20261207-es.png" alt="La página Configuración general de documentos con la tarjeta Caducidad de documentos y sus dos ajustes Eliminar documento después de y Eliminar documento terminado después de"><figcaption><p>Los dos ajustes de conservación de Documents Expiry.</p></figcaption></figure>

## Los dos ajustes

| Ajuste | Se aplica a |
| --- | --- |
| **Delete document after** | Los documentos en general, en cualquier estado. |
| **Delete finished document after** | Los documentos terminados: los que tienen el estado clasificado, error, error de exportación, validación de factura electrónica fallida o finalizado. Los documentos con el estado **exportado** **no** están cubiertos por este ajuste. |

Ambos períodos se cuentan desde la **carga** del documento, no desde su último cambio ni desde su finalización. Los dos ajustes son independientes entre sí: si ambos están definidos, un documento terminado se elimina en cuanto es más antiguo que el más corto de los dos períodos.

Utilice el segundo ajuste si los documentos terminados deben eliminarse antes que los documentos que todavía están en proceso. Para cada ajuste, elija un período en la lista desplegable:

<figure><img src="../../../.gitbook/assets/documents-expiry-dropdown-20261207-es.png" alt="El desplegable abierto de Eliminar documento terminado después de con las entradas Defecto, 48 horas, 1 Semana, 2 Semanas y 4 Semanas"><figcaption><p>Los períodos de conservación disponibles.</p></figcaption></figure>

| Opción | Significado |
| --- | --- |
| *(vacío)* | Este ajuste no elimina automáticamente. |
| **Default** | Este ajuste no elimina automáticamente. |
| **48 Hours** | Los documentos se eliminan transcurridas 48 horas. |
| **1 Week** | Los documentos se eliminan transcurrida una semana. |
| **2 Weeks** | Los documentos se eliminan transcurridas dos semanas. |
| **4 Weeks** | Los documentos se eliminan transcurridas cuatro semanas. |

## Qué debe tener en cuenta

* **Exportar no es conservar.** Una exportación correcta no significa que el documento ya se haya eliminado en DocBits. Eliminar un documento en DocBits no elimina la copia de su ERP o archivo.
* **Las copias de seguridad tienen su propio calendario.** Eliminar un documento en DocBits no elimina las copias de seguridad en ese mismo momento. Caducan cuando termina el período de conservación de la copia de seguridad correspondiente.
* **Otros datos siguen otras reglas.** Los archivos temporales de OCR, los registros y las copias de seguridad no se controlan con este ajuste. La página [Almacenamiento, conservación y eliminación de datos](../../../security/data-storage-and-retention.md) explica las diferencias.
* **El período más corto es de 48 horas.** La lista desplegable no ofrece ningún período más corto.
* **Compruebe los valores efectivos.** **Default** y la opción vacía no eliminan nada por sí solos. Elija uno de los períodos si quiere que se eliminen documentos.
* **Pruebe primero.** Elija primero un período largo y acórtelo solo cuando esté seguro de que nadie necesita ya los documentos.
