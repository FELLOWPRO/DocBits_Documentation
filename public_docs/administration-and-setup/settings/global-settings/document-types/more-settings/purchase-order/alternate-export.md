# Exportación alternativa

## Resumen

Una **exportación alternativa** añade una segunda opción de exportación al menú desplegable de exportación de la pantalla de conciliación de pedidos de compra. La opción aparece solo mientras el documento se encuentra en un estado que usted elija y exporta con una configuración de exportación que usted elija. Úsela cuando los documentos de un estado determinado necesiten una exportación distinta de la estándar, por ejemplo un destino diferente o un mapeo de campos distinto para los documentos que están aprobados y pendientes de exportación.

La configuración se encuentra en la sección **Configuración de exportación** del tipo de documento, no en la sección Orden de compra. Esta página explica cómo configurarla.

## Pasos de activación

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. Busque la tarjeta del tipo de documento y haga clic en su icono de engranaje (**Más ajustes**).

<figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-es.png" alt="Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción."><figcaption><p>Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración. No se modificó ningún interruptor Activar o Extracción.</p></figcaption></figure>

3. Abra la sección **Configuración de exportación** y active **Exportación alternativa**.

    <figure><img src="../../../../../../.gitbook/assets/po-settings-alternate-export-20261103-es.png" alt="Configuración de exportación del tipo de documento Factura con Exportación alternativa activada, el estado y la configuración de exportación"><figcaption><p>El interruptor <strong>Exportación alternativa</strong> en <strong>Configuración de exportación</strong>. Al activarlo aparecen <strong>Estado</strong> y <strong>Configuración de exportación</strong>. No se ejecutó ninguna exportación.</p></figcaption></figure>

## Cómo configurarla

Una vez activado el ajuste, puede elegir un estado de documento y asignar una configuración de exportación predefinida.

* **Estado** — el estado del documento en el que se ofrece la opción de exportación adicional.
* **Configuración de exportación** — la configuración de exportación que utiliza esta opción.

Para crear o modificar configuraciones de exportación, consulte [Exportación](../../../../document-processing/export/README.md).

Elija uno de los estados siguientes. Estados como **Validated, pending export** o **Approved pending export** son opciones habituales, porque en ellos el documento está listo para salir de DocBits:

* Classified
* Pending confirmation
* Pending Approval
* Pending second approval
* Validated, pending export
* Approved pending export
* Rejected
* Finished
* Exported
* On hold
* Workflow
* Error
* In Review

Tras la configuración, la opción de exportación adicional aparece entre las opciones de exportación de la pantalla de conciliación de pedidos de compra. Utiliza la configuración de exportación indicada y se ofrece solo mientras el documento se encuentra en el estado definido.
