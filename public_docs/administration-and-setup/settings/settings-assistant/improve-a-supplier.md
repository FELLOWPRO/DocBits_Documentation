---
description: >-
  Encuentre el proveedor cuyos documentos se corrigen con más frecuencia y
  convierta una corrección repetida en una regla probada.
---

# Mejorar un proveedor

Si se corrige una y otra vez el mismo campo del mismo proveedor, una regla puede hacerlo. El Asistente de configuración encuentra estas correcciones, sugiere una regla y la prueba con documentos anteriores antes de que usted la active.

## Antes de empezar

* Es administrador de su organización.
* Hay al menos 10 documentos finalizados del proveedor de los últimos 60 días, y al menos 5 de ellos se corrigieron.

## Abrir la optimización de proveedores

Abra el Asistente de configuración y escriba `/suppliers`, o pregunte, por ejemplo, «¿Qué proveedor causa más correcciones?», y haga clic en **Buscar el proveedor con más correcciones**.

## Ejemplo: siempre falta la condición de pago

### 1. Elegir el proveedor

La lista muestra los proveedores con más correcciones de los últimos 60 días. En el ejemplo, las 12 correcciones pertenecen a _Musterlieferant GmbH_. Haga clic en **Mostrar causas**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-es.png" alt="Correcciones por proveedor con Musterlieferant GmbH, 12 correcciones en 12 documentos"><figcaption><p>El proveedor con más correcciones aparece arriba.</p></figcaption></figure>

### 2. Leer la regla sugerida

El asistente muestra los campos que se corrigen con más frecuencia. Aquí alguien introdujo _30 days net_ como **Payment Terms** en cada factura. Las correcciones siguen un patrón fijo, por eso el asistente sugiere una regla. Solo se aplica a este proveedor.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-es.png" alt="Regla sugerida: establecer Payment Terms en 30 days net, solo para este proveedor, con la prueba con documentos anteriores"><figcaption><p>La regla sugerida y su prueba.</p></figcaption></figure>

Si no hay un patrón fijo, el asistente lo indica y no sugiere nada.

### 3. Revisar la prueba

El asistente aplica la regla a documentos anteriores sin modificarlos y cuenta cuántos quedarían mejor, sin cambios o peor.

**Peor** significa que la regla sustituiría un valor correcto. Mire cada uno de estos documentos y marque **He revisado este documento**. Solo entonces puede activar la regla.

### 4. Activar la regla

Haga clic en **Crear regla y activarla**. Si las reglas estaban desactivadas para este tipo de documento, también se activan. El asistente le indica qué otras reglas empiezan a funcionar por ello.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-es.png" alt="Reglas creadas aquí, con la regla nueva y el botón Deshacer"><figcaption><p>La regla está activa.</p></figcaption></figure>

En **Reglas creadas aquí** verá más tarde con qué frecuencia se corregía el campo antes y desde entonces. Para ello se necesitan al menos 10 documentos finalizados después del inicio.

## Retirar la regla

Haga clic en **Deshacer** junto a la regla. La regla se desactiva. Los documentos ya procesados se quedan como están.

## Si no hay ninguna sugerencia

| Mensaje | Qué significa |
|---|---|
| Documentos finalizados: … | Una regla necesita al menos 10 documentos finalizados del proveedor. Los documentos finalizados hace poco se cuentan algo más tarde. |
| DocBits no lee este proveedor de forma fiable | Una regla no se podría limitar a este proveedor. Compruebe primero el número y el nombre del proveedor. |
| Las correcciones no siguen un patrón fijo | Aun así, puede crear una regla usted mismo con **Abrir reglas**. |

## Páginas relacionadas

* [Asistente de configuración: qué puede hacer el chat](settings-assistant-chat.md)
