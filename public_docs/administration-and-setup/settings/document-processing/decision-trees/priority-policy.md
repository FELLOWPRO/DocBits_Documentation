# Prioridad

Al elegir esta opción puedes establecer prioridades para cada regla. Cuanto menor sea el número seleccionado, mayor será la prioridad (es decir, la prioridad 1 tiene la prioridad más alta). Las reglas se evalúan según su orden de prioridad. Se aplicará la regla coincidente de mayor prioridad.

**Ejemplo:**

<table><thead><tr><th width="137">Regla</th><th width="110">Prioridad</th><th width="268">Condición</th><th>Grupo devuelto</th></tr></thead><tbody><tr><td>1</td><td>5</td><td>Total Amount &#x3C;= 1000</td><td>GROUP_1</td></tr><tr><td>2</td><td>4</td><td>Total Amount &#x3C;= 2000</td><td>GROUP_2</td></tr><tr><td>3</td><td>3</td><td>Total Amount &#x3C;= 3000</td><td>GROUP_3</td></tr><tr><td>4</td><td>2</td><td>Total Amount &#x3C;= 4000</td><td>GROUP_4</td></tr><tr><td>5</td><td>1</td><td>Total Amount &#x3C;= 5000</td><td>GROUP_5</td></tr></tbody></table>

Si el importe total es **1500**, las reglas evaluadas serán:

* **Regla 1**: Total Amount <= 1000 (no coincide)
* **Regla 2**: Total Amount <= 2000 (coincide)
* **Regla 3**: Total Amount <= 3000 (coincide)
* **Regla 4**: Total Amount <= 4000 (coincide)
* **Regla 5**: Total Amount <= 5000 (coincide)

Varias reglas coinciden con este importe y DocBits aplica la regla coincidente con la prioridad más alta. La **Regla 5** tiene la prioridad 1, por lo que el árbol de decisión devuelve **GROUP_5**.

**Guías relacionadas** · [Árboles de Decisión](README.md) · [P1: Seguir la tabla de decisión hasta la asignación](../../../workflow/workflow-learning-path/decision-table-routing.md)
