# Sello de aprobación

El sello de aprobación marca un documento como aprobado. Cuando la opción está activada y un revisor aprueba un documento, DocBits coloca en la página del documento un sello que muestra el nombre del aprobador y la fecha y la hora de la aprobación. Quien abra el documento, o el PDF del documento que genera su flujo de trabajo, puede ver quién lo liberó y cuándo sin abrir el historial de aprobaciones.

El sello se añade una vez por documento: si el documento ya lleva un sello de aprobación, una nueva aprobación no añade un segundo sello. Es un extra opcional del [flujo de aprobación](README.md) y es independiente de **Segunda aprobación** y del [Historial de aprobaciones](approval-history.md); activar uno no activa los demás.

## Activar el sello

1. Abra **Ajustes → Procesamiento de Documentos → Tipos de Documento**.
2. En la tarjeta del tipo de documento, por ejemplo **Factura**, seleccione el **icono de engranaje** para abrir **Más ajustes**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-es-20261031.png" alt="Tarjeta Factura de la interfaz española actual con Activar, Extracción y el engranaje de Más ajustes"><figcaption><p>El engranaje de la tarjeta del tipo de documento abre Más ajustes.</p></figcaption></figure>

3. Despliegue **Aprobación y rechazo** y active **Sello de aprobación**. El interruptor está junto a **Aprobar antes de la exportación**, **Segunda aprobación** e **Historial de aprobaciones**. El ajuste se guarda en cuanto cambia el interruptor y se aplica solo a este tipo de documento.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-es-20261031.png" alt="Sección española actual Aprobación y rechazo de Factura con Sello de aprobación desactivado y las demás opciones del flujo"><figcaption><p>La tarjeta Aprobación y rechazo. Aquí Sello de aprobación aparece desactivado.</p></figcaption></figure>

El sello se coloca cuando se aprueba un documento, por lo que solo aparece en los documentos que pasan por una etapa de aprobación.

## Qué comprobar

* Apruebe un documento de prueba de este tipo con una cuenta autorizada, vuelva a abrirlo y compruebe que el sello muestra el nombre y la fecha esperados.
* Si su proceso descarga o exporta el documento como PDF, compruebe también ese archivo, porque el PDF que usa su flujo de trabajo decide si el sello es visible en él.
* Si falta el sello, compruebe el tipo de documento, el estado de aprobación del documento y el interruptor.

{% hint style="info" %}
El sello contiene el nombre del usuario que aprueba. Téngalo en cuenta antes de compartir documentos aprobados con terceros.
{% endhint %}
