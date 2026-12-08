# Verificación de impuestos de Vertex

La verificación de impuestos de Vertex compara el impuesto que un proveedor cobró en una factura con el impuesto que Vertex calcula para las mismas líneas. DocBits solicita el cálculo a Vertex, muestra ambos importes al usuario y detiene el documento cuando el impuesto del proveedor es demasiado alto.

## Cómo funciona

1. El documento llega al punto de activación. Lo eliges en los ajustes de Vertex Tax: **Antes de la exportación** (por defecto) o **Antes de la aprobación**.
2. DocBits envía las líneas de la factura a Vertex y recibe el impuesto calculado.
3. DocBits escribe el resultado en el documento: el **Monto del impuesto de vértice** y la **Tasa impositiva de Vertex** por línea, y los totales de cabecera **Impuesto del vendedor** (el impuesto cobrado en la factura), **Impuesto sobre el vértice**, el subtotal y la **Diferencia**.
4. DocBits compara el impuesto del proveedor con el impuesto de Vertex:

| Situación | Resultado |
| --------- | --------- |
| El impuesto del proveedor es superior al impuesto de Vertex en **más del umbral de varianza** | El documento se rechaza. Su estado pasa a **Impuesto de vértice rechazado**. |
| El impuesto del proveedor es superior, pero **dentro del umbral** | El documento se acepta. |
| El impuesto del proveedor es igual al impuesto de Vertex | El documento se acepta. |
| El impuesto del proveedor es **inferior** al impuesto de Vertex | El documento se acepta y el importe que falta se devenga. |

El mensaje de resultado indica los importes, por ejemplo: *Rejected: vendor tax $380.00 exceeds Vertex calculated tax $140.00 by $240.00 (171.4%), above configured threshold of $25.00.*

Los usuarios abren el resultado desde el icono de Vertex en la fila del documento en el panel. La pantalla **Verificación de impuestos de Vertex** muestra un banner (**La verificación falló.** con el mensaje, o **Verificación exitosa**), los campos del diseño que creaste y las tablas de Vertex con el impuesto por línea.

La pantalla gestiona además los dos botones de diseño que hacen avanzar o devuelven el documento:

* Un botón **Aprobar** inicia la liberación normal: el documento pasa a aprobación cuando esta está activada para el tipo de documento; en caso contrario, se exporta.
* Un botón **Reiniciar workflow** devuelve el documento a validación. Las tareas de aprobación abiertas del documento se rechazan y se abre la pantalla de validación de campos, de modo que un usuario puede corregir la factura antes de que se vuelva a comprobar.

Cuál de los dos botones ve un usuario depende del diseño que hayas creado para el tipo de documento.

{% hint style="info" %}
La verificación solo se ejecuta para los tipos de documento que tienen una configuración de exportación de tipo **Vertex**. Sin ella, el documento continúa sin verificación.
{% endhint %}

## Configurar la integración

Abre **Ajustes** → **Integraciones con terceros** → **Impuesto Vertex** (grupo **Sistema y administración** de la barra lateral). También puedes hacer clic en **Impuesto de vértice abierto** en la tarjeta **Integración fiscal de Vertex** de **Ajustes** → **Módulo** → **Pedido y Finanzas**; esa tarjeta solo muestra este enlace y no contiene ningún ajuste propio.

1. Activa **Integración fiscal de Vertex**. La función requiere la suscripción de impuestos de Vertex.
2. Introduce la **URL base** de tu punto final de token de Vertex, tu **ID de cliente** y tu **Secreto del cliente**.
3. Haz clic en **Conexión de prueba** y luego en **Guardar**.
4. Define la tolerancia y el disparador:
   * **Tipo de variación:** **Cantidad fija** o **Porcentaje** (en la interfaz: **Fixed Amount** o **Percent**).
   * **Umbral de varianza:** La desviación que todavía se acepta. El valor por defecto es un importe fijo de 25. En modo porcentaje, introduce el valor como decimal, por ejemplo 0.05 para el 5 %.
   * **Variance Mode:** Decide qué desviaciones pueden rechazarse. El valor predeterminado solo rechaza un impuesto del proveedor **superior** al impuesto de Vertex (cobros excesivos); un impuesto del proveedor inferior se acepta y el importe que falta se devenga. La alternativa, **Reject over- and under-charges**, aplica el umbral en ambos sentidos, de modo que también se rechaza un impuesto del proveedor demasiado bajo. Elígela solo si tu equipo fiscal también quiere detectar cobros insuficientes.
   * **Disparador de verificación:** **Antes de la exportación** o **Antes de la aprobación**. Con **Antes de la aprobación**, la comprobación se ejecuta mientras se procesa el documento, antes de que pase a la aprobación. Si la propia comprobación falla, el documento obtiene el estado **Error de exportación**.

Después, agrega una configuración de exportación de tipo **Vertex** para el tipo de documento (**Ajustes** → **Exportar**). Utiliza un archivo de mapeo TOML.

<figure><img src="../../../../../.gitbook/assets/vertex-third-party-integration-20261207-es.png" alt="La página Integraciones con terceros con la tarjeta Impuesto Vertex, que muestra su estado y el nombre del host, y la tarjeta Agregar integración. El nombre del host es un valor de ejemplo."><figcaption><p>La conexión con Vertex se guarda en <strong>Ajustes → Integraciones con terceros</strong> (el nombre del host es un valor de ejemplo).</p></figcaption></figure>

## Diseñar el formulario de verificación

Los campos que ven los usuarios en la pantalla de verificación se diseñan por tipo de documento.

1. Abre **Ajustes** → **Procesamiento de documentos** → **Tipos de documentos**, selecciona el tipo de documento y haz clic en el icono de engranaje (**Más ajustes**).
2. Abre la tarjeta **Verificación de impuestos de Vertex** y haz clic en **Verificación de impuestos de Design Vertex**.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-es.png" alt="La tarjeta Verificación de impuestos de Vertex en los ajustes del tipo de documento"><figcaption><p>La tarjeta Verificación de impuestos de Vertex.</p></figcaption></figure>

El Creador de diseño se abre con el tipo de diseño **Verificación de impuestos de Vertex**. Arrastra grupos y campos al formulario, por ejemplo **Detalles de la factura** con número de factura, fecha y fecha de entrega. El **Panel de tablas de vértices** muestra la comparación de impuestos y las partidas con el impuesto de Vertex por línea. Forma parte del diseño.

<figure><img src="../../../../../.gitbook/assets/vertex-layout-builder-es.png" alt="El Creador de diseño para el diseño Verificación de impuestos de Vertex con un grupo y el Panel de tablas de vértices"><figcaption><p>Un diseño de Verificación de impuestos de Vertex con el grupo Detalles de la factura y el Panel de tablas de vértices.</p></figcaption></figure>

Para saber cómo funciona el Creador de diseño, consulta el [Gestor de Diseño](../layout-manager/README.md).
