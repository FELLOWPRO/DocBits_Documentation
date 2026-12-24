---
description: >-
  Transfiera tipos de documento, ajustes de campos y reglas de una organización
  de prueba a otra, con comparación, simulación e informe.
---

# Llevar la configuración a otra organización

Ha configurado y probado todo en una organización de prueba. El Asistente de configuración se lleva estos ajustes en un archivo, los compara con la organización de destino y transfiere solo lo que usted selecciona.

## Antes de empezar

* Es administrador en ambas organizaciones.

## Qué se transfiere

| Se transfiere | No se transfiere |
|---|---|
| Tipos de documento | Credenciales y destinos de exportación |
| Ajustes de campos y columnas de tabla existentes | Campos nuevos y columnas de tabla nuevas |
| Reglas, y si las reglas están activadas o desactivadas | Usuarios, grupos e inicio de sesión único |
| | Documentos y plantillas de diseño |
| | Ajustes de búsqueda (lookup) y ajustes para proveedores concretos |
| | Eliminaciones: lo que falta en el origen permanece en el destino |

## Ejemplo: de la organización de prueba a la organización productiva

### 1. Descargar el archivo

En la organización de prueba, abra el Asistente de configuración, escriba `/transport` y haga clic en **Descargar archivo**. La primera línea muestra dónde está.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-es.png" alt="Transporte en Muster GmbH Test con el botón Descargar archivo"><figcaption><p>La organización de origen.</p></figcaption></figure>

### 2. Comprobar la dirección

Cambie a la organización de destino, abra la misma página y haga clic en **Elegir archivo de transporte**. El asistente muestra el origen y el destino. Haga clic en **Sí, comparar** si la dirección es correcta.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-es.png" alt="Pregunta si la dirección es correcta, de Muster GmbH Test a Muster GmbH Live"><figcaption><p>Nada cambia antes de que usted confirme.</p></figcaption></figure>

### 3. Seleccionar las diferencias

La lista muestra solo lo que es diferente. **Nuevo** todavía no existe en el destino, **Modificado** tiene otros valores y **Más reciente aquí** se modificó en el destino más tarde que en el origen. **Más reciente aquí** no está marcado, para que no se sobrescriba por error nada más reciente. Abra una entrada para comparar los valores.

Marque lo que quiera transferir, hasta 200 entradas a la vez. Si una entrada es solo para pruebas, elija **Solo datos de prueba** y se omitirá. Una entrada que no se puede transferir muestra el motivo, por ejemplo que un campo no existe en el destino.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-es.png" alt="Diferencias entre las dos organizaciones con el estado de cada ajuste"><figcaption><p>Las diferencias entre las dos organizaciones.</p></figcaption></figure>

### 4. Iniciar la simulación

Haga clic en **Iniciar simulación**. El asistente enumera lo que se creará y modificará. Le avisa si se sobrescribe algo más reciente, si empiezan a funcionar reglas que ya existen en el destino o si una regla transferida no tiene efecto porque allí las reglas están desactivadas.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-es.png" alt="Resultado de la simulación con los ajustes que se crearán y modificarán"><figcaption><p>La simulación no cambia nada.</p></figcaption></figure>

### 5. Transferir

Haga clic en **Transferir ahora**. En producción confirma primero la organización de destino. El asistente vuelve a leer cada ajuste y muestra cuántos son correctos.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-es.png" alt="Transferencia terminada con el número de ajustes comprobados y los botones Deshacer transferencia y Informe (PDF)"><figcaption><p>La transferencia con su informe.</p></figcaption></figure>

**Informe (PDF)** contiene origen, destino, fecha, decisiones y resultados, por ejemplo para su documentación de cambios.

## Deshacer una transferencia

Haga clic en **Deshacer transferencia**. Un ajuste que alguien haya cambiado desde entonces se conserva, y el asistente lo indica.

## Páginas relacionadas

* [Asistente de configuración: qué puede hacer el chat](settings-assistant-chat.md)
