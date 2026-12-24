---
description: >-
  Vea por qué no se exportaron los documentos, resuelva la causa una sola vez y
  envíe de nuevo los documentos sin enviar ninguno dos veces.
---

# Rescatar exportaciones fallidas

Cuando un destino de exportación cambia o no está disponible, muchos documentos fallan por el mismo motivo. El Asistente de configuración los agrupa por causa para que usted la resuelva una sola vez. Después envía un documento como prueba y solo entonces los demás.

## Antes de empezar

* Es administrador de su organización.
* Puede buscar documentos en su ERP. Con algunas causas, solo el ERP sabe si un documento ha llegado.

## Abrir el rescate de exportaciones

Abra el Asistente de configuración y escriba `/export`, o pregunte, por ejemplo, «¿Por qué fallaron mis exportaciones anoche?», y haga clic en **Rescatar exportaciones fallidas** debajo de la respuesta.

## Ejemplo: la dirección del destino es incorrecta

En una empresa de demostración, 12 facturas no se exportaron al destino _ERP invoices_.

### 1. Ver las causas

El asistente muestra las exportaciones fallidas del periodo **Desde anoche**. Puede cambiar a las últimas 24 horas o a los últimos 7 días. En el ejemplo, las 12 facturas tienen una sola causa: **No se ha encontrado el destino**. Debajo aparece el mensaje del destino.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-es.png" alt="Rescate de exportaciones con 12 documentos no exportados y una causa: No se ha encontrado el destino"><figcaption><p>Doce documentos, una causa.</p></figcaption></figure>

### 2. Resolver la causa

Haga clic en **Ver esta causa**. El asistente le indica qué debe comprobar. Aquí es la dirección del destino: haga clic en **Abrir los ajustes de exportación**, corrija la dirección y guarde.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-es.png" alt="Detalles de la causa con el consejo de comprobar la dirección, el botón Abrir los ajustes de exportación y la lista de documentos"><figcaption><p>El consejo depende de la causa.</p></figcaption></figure>

### 3. Enviar un documento como prueba

Haga clic en **Preparar la lista** y después en **Enviar un documento como prueba**. Los demás documentos esperan. Si el documento de prueba falla, no se ha enviado nada más.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-es.png" alt="Lista después de la prueba: hay documentos enviados y los demás esperan"><figcaption><p>La prueba se ha enviado, los demás documentos esperan.</p></figcaption></figure>

### 4. Enviar los demás

Haga clic en **Enviar los … restantes**. Verá el resultado de cada documento y podrá hacer una pausa en cualquier momento. Después de tres errores seguidos, el asistente se detiene por sí solo. Cuando se hayan enviado todos los documentos, leerá **Finalizado. Ya no queda nada en espera.**

## Por qué algunos documentos se deben buscar en el ERP

Si el destino rechazó claramente un documento, no llegó nada y se puede enviar de nuevo. En todos los demás casos, una parte o todo el documento puede estar ya en el ERP. Si se envía de nuevo, podría contabilizarse dos veces.

El asistente retiene estos documentos. Busque cada uno en el ERP y marque **… no está en el ERP** solo si de verdad falta.

{% hint style="warning" %}
No marque nunca un documento que no haya buscado. DocBits sabe lo que ha enviado, pero no lo que el ERP ha contabilizado.
{% endhint %}

## Las causas

| Causa | Qué hacer |
|---|---|
| **El destino ha rechazado los datos** | Lea el mensaje y corrija la asignación o el campo del documento. |
| **Error al iniciar sesión en el destino** | Renueve las credenciales en los ajustes de exportación. |
| **No se ha encontrado el destino** | Compruebe la dirección o la carpeta en los ajustes de exportación. |
| **Es posible que el documento ya esté en el ERP** | Búsquelo en el ERP. Si está allí, no lo envíe de nuevo. |
| **El destino no ha respondido** | Es posible que el documento haya llegado. Mire primero en el ERP. |
| **El ERP ha notificado un error** | Es posible que una parte se haya contabilizado. Mire primero en el ERP. |

## Información útil

* Una lista admite hasta 200 documentos. Después, cargue de nuevo las causas para los demás.
* Una lista preparada es válida durante dos horas.
* Un documento que se haya exportado o modificado entretanto se omite.

## Páginas relacionadas

* [Asistente de configuración: qué puede hacer el chat](settings-assistant-chat.md)
* [Go-live paso a paso](go-live-step-by-step.md)
