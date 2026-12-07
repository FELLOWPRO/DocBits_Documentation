# Gravedad de las reglas

> En esta versión, algunos textos de la interfaz pueden seguir en inglés o contener traducciones incorrectas. La guía explica su significado; las capturas muestran la interfaz sin modificar.

Cada regla de validación tiene una gravedad. Puede cambiar la gravedad de cada regla para su organización. Esta página pertenece a [Validación de facturas electrónicas](./). Solo los administradores de la organización pueden cambiar las gravedades.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-es.png" alt="Tabla de reglas con las etiquetas reales de la interfaz. En esta versión, algunos textos de la interfaz pueden seguir en inglés o contener traducciones incorrectas. La guía explica su significado; las capturas muestran la interfaz sin modificar."><figcaption><p>Tabla de reglas con las etiquetas reales de la interfaz. En esta versión, algunos textos de la interfaz pueden seguir en inglés o contener traducciones incorrectas. La guía explica su significado; las capturas muestran la interfaz sin modificar.</p></figcaption></figure>

La tabla de reglas enumera todas las reglas de validación. Filtre por **Layer** (el grupo de comprobaciones al que pertenece una regla), **Profile** (el perfil de factura electrónica) o **Version**, o busque por código o campo. Para cada regla puede personalizar la **Severity** desde el menú desplegable para ajustarla a la política de su organización. Por ejemplo, bajar una regla de `ERROR` a `WARNING` significa que un hallazgo de esta regla ya no detiene el documento; solo aparece en el informe de validación.

El significado de **FATAL**, **ERROR**, **WARNING** e **INFO** se explica en [Configuración de validación y versiones aceptadas](validation-setup.md#gravedades). Una gravedad modificada también aparece en el [informe de validación](validation-report.md), en la columna **Your organisation**.

{% hint style="warning" %}
Baje la gravedad de una regla solo si está seguro de que el hallazgo es inofensivo para su proceso. Las reglas proceden de los estándares oficiales. Si reduce la gravedad de una regla, se aceptan facturas que incumplen el estándar, lo que puede importar si la factura debe ser jurídicamente válida, por ejemplo a efectos fiscales.
{% endhint %}

Las gravedades que definen los estándares son los valores predeterminados. Las anulaciones que establezca se aplican solo a su organización y cada cambio queda registrado en el [registro de cambios](validation-change-log.md).
