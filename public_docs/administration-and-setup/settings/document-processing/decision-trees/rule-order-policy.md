# Regla Orden

Esta política comprueba todas las reglas y devuelve los resultados de **todas** las reglas que coinciden, como una lista en el orden en que las reglas aparecen en el árbol de decisión. A diferencia de la [política En primer lugar](first-policy.md), no se detiene en la primera coincidencia.

Úsela cuando un documento pueda cumplir legítimamente varios resultados a la vez, por ejemplo cuando quiera reunir todos los grupos que se aplican y dejar que un paso posterior decida cómo usar la lista.

**Ejemplo:**

| Regla | Condición            | Grupo devuelto |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Dado que el valor de entrada es **Total Amount = 2500**, la evaluación de las reglas sería:

* **Regla 1**: Total Amount <= 1000 (no coincide)
* **Regla 2**: Total Amount <= 2000 (no coincide)
* **Regla 3**: Total Amount <= 3000 (coincide)
* **Regla 4**: Total Amount <= 4000 (coincide)
* **Regla 5**: Total Amount <= 5000 (coincide)

Con **Regla Orden**, se devuelven todas las reglas coincidentes en el orden en que están enumeradas:

* **Regla 3**: GROUP_3
* **Regla 4**: GROUP_4
* **Regla 5**: GROUP_5

**Resultado**: **GROUP_3**, **GROUP_4**, **GROUP_5**

Si no coincide ninguna regla, no se devuelve ningún resultado.
