# Cualquier

Pueden coincidir varias reglas, pero solo si todas devuelven el mismo resultado. Si las reglas coincidentes devuelven resultados distintos, el árbol de decisión no da ningún resultado e informa de que dos o más líneas coincidentes dieron salidas diferentes. Use esta política cuando las reglas solapadas sean aceptables siempre que coincidan en el resultado.

**Ejemplo:**

| Regla | Condición            | Grupo devuelto |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Si el importe total es **2500**, las reglas evaluadas serán:

* **Regla 1**: Total Amount <= 1000 (no coincide)
* **Regla 2**: Total Amount <= 2000 (no coincide)
* **Regla 3**: Total Amount <= 3000 (coincide)
* **Regla 4**: Total Amount <= 4000 (coincide)
* **Regla 5**: Total Amount <= 5000 (coincide)

Para que **Cualquier** se aplique, todas las reglas coincidentes deben devolver el mismo **Return Group**. Dado que los grupos no coinciden entre las distintas reglas, **Cualquier** no devuelve ningún resultado (el árbol informa de un error).

**Ejemplo en el que la política tiene éxito:**

| Regla | Condición            | Grupo devuelto |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

Si el importe total es **800**, coinciden las reglas 1 y 2. Ambas devuelven **GROUP_A**, por lo que el resultado es **GROUP_A**. La regla 3 no coincide, porque solo cuentan las reglas cuyas condiciones son verdaderas.

**Guías relacionadas** · [Árboles de Decisión](README.md) · [P1: Seguir la tabla de decisión hasta la asignación](../../../workflow/workflow-learning-path/decision-table-routing.md)
