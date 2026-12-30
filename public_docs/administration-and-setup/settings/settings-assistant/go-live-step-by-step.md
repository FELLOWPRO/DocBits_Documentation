---
description: >-
  Ponga en producción un tipo de documento: compruebe la configuración, siga un
  documento de prueba por DocBits y confirme que ha llegado al ERP.
---

# Go-live paso a paso

Antes de poner en producción un tipo de documento, cuenta una pregunta: ¿llega de verdad un documento al ERP? El Asistente de configuración comprueba su configuración, sigue un documento de prueba por DocBits y le permite confirmar la llegada.

## Antes de empezar

* Es administrador de su organización.
* El tipo de documento está activo.
* Tiene un documento de prueba que después puede eliminar en el ERP.

{% hint style="warning" %}
El documento de prueba se exporta realmente a los destinos activos del tipo de documento.
{% endhint %}

## Abrir el go-live

Abra el Asistente de configuración y escriba `/golive`, o pregunte, por ejemplo, «¿Qué falta antes de poder empezar en producción?», y haga clic en **Go-live paso a paso**.

El asistente muestra seis pasos. Puede parar en cualquier momento. Todos los administradores de la organización ven el mismo estado.

## Ejemplo: poner en producción las facturas

### 1. Comprobar la configuración

Elija el tipo de documento **Factura**. El asistente comprueba por sí mismo los cuatro primeros pasos:

| Paso | Qué se comprueba |
|---|---|
| **Tipo de documento con campos** | El tipo de documento está activo y tiene campos. |
| **Canal de importación** | Funciona un buzón o una conexión FTP. Este paso es opcional, porque también puede subir documentos. |
| **Conexión ERP** | La última prueba de la conexión con Infor. El paso no es necesario si ninguna exportación la usa. |
| **Exportación** | Al menos una exportación está activa y tiene los archivos que necesita. |

Si falta algo, haga clic en **Abrir configuración** en ese paso.

### 2. Seguir un documento de prueba

Suba un documento de prueba o elija uno de los últimos documentos. El asistente muestra dónde está: se está leyendo, espera a una persona, va de camino al destino o ya se ha exportado. Haga clic en **Comprobar de nuevo** para ver el estado actual.

Si el documento espera a una persona, haga clic en **Abrir documento**, revise los valores y libérelo.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-es.png" alt="Go-live con los seis pasos para el tipo de documento Factura, el documento de prueba espera a una persona"><figcaption><p>La configuración está comprobada, el documento de prueba espera a una persona.</p></figcaption></figure>

Si el documento se detiene, el asistente indica el motivo, por ejemplo un campo obligatorio vacío o una exportación fallida. Para las exportaciones fallidas, consulte [Rescatar exportaciones fallidas](rescue-failed-exports.md).

### 3. Confirmar la llegada al ERP

DocBits sabe lo que ha enviado, pero no lo que el ERP ha contabilizado. Busque el documento en el ERP, introduzca su número si lo desea y haga clic en **Sí, está en el ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-es.png" alt="Todos los pasos están hechos, la primera factura ha llegado al ERP con el número 4500012345"><figcaption><p>La primera factura ha llegado. Las facturas pueden pasar a producción.</p></figcaption></figure>

Si el documento no está en el ERP, corrija la causa allí o en los ajustes de exportación. Después suba o elija otro documento de prueba en el paso 5.

Si ha confirmado el documento equivocado, haga clic en **Retirar la confirmación**.

## Si el documento no avanza

| Qué ve | Qué hacer |
|---|---|
| No ha ocurrido nada durante más de 15 minutos | Abra el documento o vuelva a iniciarlo desde el panel. |
| DocBits asignó otro tipo de documento | Elija un documento del tipo correcto. |
| No se ha encontrado ningún destino de exportación activo para este documento | Compruebe si la exportación del tipo de documento está activa. |

## Páginas relacionadas

* [Rescatar exportaciones fallidas](rescue-failed-exports.md)
* [Asistente de configuración: qué puede hacer el chat](settings-assistant-chat.md)
