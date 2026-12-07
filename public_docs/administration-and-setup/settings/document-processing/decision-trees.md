# Árboles de Decisión

{% embed url="https://youtu.be/omFWSkSjlL0" %}
Cómo crear un árbol de decisión en DocBits (condiciones, políticas, pruebas y exportación)
{% endembed %}

## Descripción general

Un árbol de decisión es una tabla de reglas: describes condiciones sobre los campos del documento (por ejemplo, *Total Amount <= 1000*) y qué debe devolverse cuando se cumplen las condiciones (por ejemplo, un usuario o un grupo). DocBits evalúa las reglas para un documento y devuelve el resultado, de modo que puedes automatizar decisiones de enrutamiento y asignación sin programar scripts. Un uso habitual es elegir el grupo de aprobación de una factura según su importe.

Los árboles de decisión se utilizan desde los flujos de trabajo: una tarjeta de flujo de trabajo puede pedir a un árbol de decisión un usuario o un grupo, por ejemplo para asignar una tarea. Consulta [Workflow](../../../workflow/README.md).

Abre la página desde **Settings → Document Processing → Decision Trees**. Solo los administradores pueden verla.

#### Componentes principales

* **Lista de árboles de decisión**: Es la interfaz principal donde se enumeran todos los árboles de decisión existentes. Cada árbol de decisión puede asociarse a un tipo de documento concreto, como `INVOICE` o `QUOTE`.
* **Diseñador de árboles de decisión**: Esta interfaz permite crear y editar árboles de decisión, donde se pueden definir reglas, operadores y acciones que se ejecutarán cuando se cumplan determinadas condiciones.

## Interfaz del árbol de decisión

#### Lista de árboles de decisión

La lista de árboles de decisión muestra todos los árboles de decisión configurados.

<figure><img src="../../../.gitbook/assets/site-extra-decision-trees-es.png" alt="Lista de árboles de decisión con los registros ocultos. La columna «Last Modified At» sigue en inglés y significa fecha de última modificación; las filas enmascaradas no indican una lista vacía."><figcaption><p>Lista de árboles de decisión con los registros ocultos. La columna «Last Modified At» sigue en inglés y significa fecha de última modificación; las filas enmascaradas no indican una lista vacía.</p></figcaption></figure>

Cada entrada muestra:

| Columna | Descripción |
|--------|-------------|
| **Name** | El nombre del árbol de decisión. Haz clic en él para abrir el Diseñador. |
| **Document Type** | El tipo de documento al que se aplica el árbol (p. ej. `INVOICE`, `QUOTE`). |
| **Last Modified By** | El usuario que editó el árbol por última vez. |
| **Last Modified At** | Marca de tiempo del último cambio. |
| **Actions** | Menú de tres puntos para editar, copiar, exportar o eliminar el árbol. |

#### Crear un árbol de decisión

1. Haz clic en **+ Add Decision Tree** en la esquina superior derecha.
2. Introduce un **Name** y selecciona el **Document Type**.
3. Usa el Diseñador de árboles de decisión (más abajo) para definir condiciones, políticas y resultados.

#### Importar un árbol de decisión

Haz clic en **Import Decision Tree** para cargar un archivo de árbol de decisión exportado previamente (formato JSON). Esto resulta útil para copiar un árbol entre organizaciones o entornos.

## Diseñador de árboles de decisión

El Diseñador de árboles de decisión te permite configurar las reglas que rigen cómo se toman las decisiones.

### **Componentes del Diseñador de árboles de decisión**

* **Select Decision Tree Policy**: Elige cómo se combinan varias reglas coincidentes en un único resultado. Es obligatorio; un árbol no se puede guardar sin una política. Consulta [Política del árbol de decisión](#política-del-árbol-de-decisión).
* **Reglas**: Cada regla es una fila. Consta de condiciones y un resultado.
* **Select Source**: Este menú desplegable te permite especificar el campo de origen que se evaluará.
* **Select Operator**: Define el operador lógico (p. ej. `<=`, `>=`, `=`, `!=`) que se aplicará al campo de origen.
* **Result**: Define el resultado que se devuelve cuando se cumplen todas las condiciones de la fila. Para cada columna de resultado eliges un **Return Type**:

| Return Type | Qué devuelve la regla |
| --- | --- |
| **Return Value** | Un valor fijo que escribes. |
| **Return User** | Un usuario. Si se devuelven varios usuarios, solo se asigna el primero. |
| **Return Group** | Un grupo. |
| **Priority** | Un número de prioridad, utilizado por la política Priority. |
| **Return Document Field** | El valor de un campo de documento seleccionado. |
| **Set Document Field** | Escribe un valor en un campo de documento seleccionado. |

* **Add New Row**: Te permite añadir reglas adicionales al árbol de decisión.

### Ejemplo de configuración de un árbol de decisión

Este árbol de decisión evalúa el campo **Total Amount** y lo asigna a distintos grupos según condiciones predefinidas. Cada regla compara el importe total con un valor específico y, según qué condición sea verdadera, se devuelve el **Group** correspondiente.

| Regla | Condición | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

Este árbol de decisión evalúa dos condiciones clave para determinar qué grupo debe asignarse: **Total Amount** y **Warehouse Status**. El árbol utiliza umbrales basados en el importe total para definir qué grupo se devuelve, con la distinción adicional de si el almacén está designado como "Warehouse Main", "Warehouse Sub" o "Not Warehouse Main".

<figure><img src="../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Ejemplo de árbol de decisión con estado de almacén"><figcaption></figcaption></figure>

Cómo se combinan varias reglas coincidentes depende de la política que elijas (véase más abajo). Ten en cuenta que, con el ejemplo anterior, un importe de 800 coincide con las tres reglas, por lo que la política decide qué grupo se devuelve.

## Política del árbol de decisión

La política del árbol de decisión define cómo se procesan varias reglas dentro de un árbol de decisión. Elige la política en **Select Decision Tree Policy**, en la parte superior del diseñador.

| Si quieres... | Usa |
| --- | --- |
| Asegurarte de que solo pueda coincidir una regla y tratar cualquier otro caso como un error | [Único](decision-trees/unique-policy.md) |
| Tomar la primera regla coincidente empezando por arriba | [En primer lugar](decision-trees/first-policy.md) |
| Dar a cada regla una prioridad y tomar la mejor | [Prioridad](decision-trees/priority-policy.md) |
| Sumar los valores de todas las reglas coincidentes | [Recaudar (Suma)](decision-trees/collect-sum-policy.md) |
| Obtener el valor más pequeño o más grande, o el número de reglas coincidentes | [Recoger (Min/Max/Recuento)](decision-trees/collect-min-max-count-policy.md) |
| Obtener los resultados de todas las reglas coincidentes como lista, en el orden de las reglas | [Regla Orden](decision-trees/rule-order-policy.md) |
| Aceptar varias reglas coincidentes solo si todas devuelven el mismo resultado | [Cualquier](decision-trees/any-policy.md) |
| Encontrar una cadena de dos aprobadores a través del solicitante | [Primero y adyacentes](decision-trees/first-and-adjacent-policy.md) |

Puedes elegir entre estas políticas:

* [Único](decision-trees/unique-policy.md)
* [En primer lugar](decision-trees/first-policy.md)
* [Prioridad](decision-trees/priority-policy.md)
* [Recaudar (Suma)](decision-trees/collect-sum-policy.md)
* [Recoger (Min/Max/Recuento)](decision-trees/collect-min-max-count-policy.md)
* [Regla Orden](decision-trees/rule-order-policy.md)
* [Cualquier](decision-trees/any-policy.md)
* [Primero y adyacentes](decision-trees/first-and-adjacent-policy.md)
* **First & Next**: devuelve el resultado de la primera regla coincidente y el resultado de la regla situada directamente debajo.

## **Probar el árbol de decisión**

**Descripción general:**
El diseñador de árboles de decisión incluye una función de prueba para validar la lógica de las reglas configuradas. Esta función permite a los usuarios probar el árbol de decisión proporcionando valores de entrada específicos para los campos seleccionados.

**Pasos para usar la función de prueba:**

1.  **Localiza el botón de prueba:**

    * En el diseñador de árboles de decisión, busca el botón **Test**.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_button.png" alt="Botón de prueba del árbol de decisión" width="563"><figcaption></figcaption></figure>
2.  **Abre la ventana emergente de prueba:**

    * Haz clic en el botón **Test**.
    * Aparecerá una ventana emergente con campos de entrada que se corresponden con los criterios utilizados en el árbol de decisión.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_popup.png" alt="Ventana emergente de prueba del árbol de decisión" width="421"><figcaption></figcaption></figure>
3. **Proporciona valores de entrada:**
   *   Introduce valores en los campos de entrada para simular un escenario real.

       <figure><img src="../../../.gitbook/assets/decision_tree_test_input.png" alt="Entrada de prueba del árbol de decisión" width="428"><figcaption></figcaption></figure>
4.  **Evalúa los resultados:**

    * Tras introducir los datos de entrada, el árbol los procesa según la política elegida.
    * El sistema resalta la regla o reglas que coinciden con los datos de entrada proporcionados.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_result.png" alt="Resultado de prueba del árbol de decisión" width="563"><figcaption></figcaption></figure>
5. **Revisa los comentarios cuando no haya coincidencia:**
   * Si no se resalta ninguna regla, el sistema mostrará comentarios que explican por qué no coincidió ninguna regla.
   * Usa estos comentarios para ajustar los datos de entrada o revisar la configuración del árbol en busca de posibles problemas.

## Exportar y guardar

* **Save**: Guarda la configuración actual del árbol de decisión.
* **Export**: Te permite exportar la configuración del árbol de decisión, que después puede importarse en otro entorno o utilizarse con fines de copia de seguridad.

## Casos de uso

* **Flujos de aprobación**: enruta las facturas a distintos aprobadores según umbrales de importe (por ejemplo, los importes superiores a 10.000 requieren la aprobación de un gerente).
* **Reglas de validación**: valida automáticamente los valores de los campos y marca los documentos que no cumplen los criterios configurados.
* **Asignación secuencial**: asigna documentos a los usuarios en un orden específico según las condiciones.
