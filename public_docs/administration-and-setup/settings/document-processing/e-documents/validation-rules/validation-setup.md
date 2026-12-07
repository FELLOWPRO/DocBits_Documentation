# Configuración de validación y versiones aceptadas

Esta página explica el asistente de configuración, las versiones de XRechnung aceptadas y los perfiles aceptados de la página [Validación de facturas electrónicas](./). Solo los administradores de la organización pueden cambiar estos ajustes.

## Configuración de validación

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-es-20261104.png" alt="Versiones de XRechnung aceptadas"><figcaption><p>Versiones de XRechnung aceptadas. En esta versión, algunos textos de la interfaz pueden seguir en inglés o contener traducciones incorrectas. La guía explica su significado; las capturas muestran la interfaz sin modificar.</p></figcaption></figure>

La tarjeta **Validation Setup** muestra su perfil de validación actual: el resultado del asistente de configuración, por ejemplo *B2G — Public Sector Receiver* (facturas de proveedores a administraciones públicas). Haga clic en **Edit answers** para volver a ejecutar el asistente. El asistente pregunta por su situación, por ejemplo si recibe facturas como cliente del sector público o como cliente empresarial, y a partir de las respuestas establece el estándar con el que se validan sus facturas.

## Versiones de XRechnung aceptadas

La lista **Accepted XRechnung versions** muestra todas las versiones de XRechnung. Marque las versiones que acepta. Una factura cuya versión no esté marcada se rechaza antes de cualquier otra comprobación, con el código de hallazgo `VAL-VERSION-NOT-ALLOWED`. Si no hay ninguna versión marcada, el filtro está desactivado y se acepta cualquier versión. Cada versión se etiqueta como **current**, **deprecated** o **EOL** junto con su fecha de publicación.

## Perfiles aceptados

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-es-20261104.png" alt="Perfiles de ZUGFeRD y Factur-X aceptados"><figcaption><p>Perfiles de ZUGFeRD y Factur-X aceptados. En esta versión, algunos textos de la interfaz pueden seguir en inglés o contener traducciones incorrectas. La guía explica su significado; las capturas muestran la interfaz sin modificar.</p></figcaption></figure>

Elija qué **perfiles** acepta (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)) mediante **Accept all** / **Clear** y luego **Save**.

Los perfiles describen cuántos datos contiene una factura electrónica, desde el mínimo (BASIC WL) hasta el ampliado (EXTENDED). Acepte los perfiles que sus proveedores envían realmente y que su proceso puede gestionar, y desmarque los demás.

## Gravedades

Cada regla de validación tiene una **gravedad** que decide qué ocurre cuando se activa:

| Gravedad | Efecto |
|----------|--------|
| **FATAL** | El error es tan grave que no es posible continuar con las comprobaciones, por lo que DocBits detiene la etapa de validación actual. El bloqueo del procesamiento también depende de **Blocking** en el tipo de documento. |
| **ERROR** | Un error de validación. Con **Blocking** activado, el documento pasa al estado **Error**. Es distinto de la acción manual **Reject document**. |
| **WARNING** | Aparece en el informe de validación, pero el documento continúa por el flujo con normalidad. |
| **INFO** | Un mensaje informativo en el informe de validación. No bloquea el documento. |

### Qué cambia el asistente

La tarjeta **Validation Setup** abre el mismo asistente con **Edit answers**. El asistente **sustituye todo el conjunto de cambios de gravedad de reglas** de su organización, incluida cada anulación que haya hecho en la [tabla de reglas](validation-rule-severities.md). DocBits le avisa antes de guardar. Revise con atención el paso **Review and apply** y anote antes sus anulaciones si quiere restaurarlas.

Siguiente: [Gravedad de las reglas](validation-rule-severities.md) y [Validación para cada tipo de documento](validation-per-document-type.md).
