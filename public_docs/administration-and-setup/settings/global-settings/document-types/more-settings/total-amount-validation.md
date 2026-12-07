# Validación del importe total

**Total Amount Validation** (validación del importe total) decide con qué rigor compara DocBits el importe total **calculado** de un documento con el importe total **extraído**. Si ambos difieren más de lo permitido, el campo se marca en rojo en la pantalla de validación. Use el ajuste para aceptar pequeñas diferencias de redondeo o para exigir una coincidencia exacta.

El ajuste se aplica a un tipo de documento cada vez. La tarjeta se muestra solo para estos tipos de documento: **Invoice**, **Order Confirmation**, **Credit Note** y **Customer Orders**.

## Abrir el ajuste

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. En la tarjeta del tipo de documento, seleccione el icono de engranaje (**Más ajustes**).
3. Despliegue **Total Amount Validation**. Su subtítulo dice *Check of the calculated against the extracted total amount*.

## El interruptor de tolerancia

La tarjeta tiene un interruptor, **Allow a tolerance for the total amount**. Tiene tres estados:

| Estado | Efecto |
| --- | --- |
| Nunca guardado para este tipo de documento | La tarjeta muestra una nota indicando que se aplica la tolerancia de redondeo predeterminada de la organización. Es el estado de un tipo de documento antes de que alguien haya usado el interruptor. |
| **Off** (guardado) | Cualquier diferencia entre el total calculado y el extraído marca el campo en rojo, incluso una diferencia de 0,01. |
| **On** | Se aceptan diferencias hasta el máximo que usted establezca. |

Para exigir una coincidencia exacta en un tipo de documento que nunca se ha guardado, active la tolerancia y vuelva a desactivarla.

Cuando el interruptor está activado, aparecen dos campos:

| Campo | Significado |
| --- | --- |
| **Max. difference** | La mayor diferencia aceptada. Introduzca un número igual o mayor que 0. El valor predeterminado es **0.1**. |
| Unidad | **Value** para un importe absoluto, o **%** para un porcentaje del total calculado. Un porcentaje debe estar entre 0 y 100. |

Cada cambio se guarda al realizarlo, con el mensaje *Saved Successfully!*.

{% hint style="info" %}
Una tolerancia hace la comprobación más permisiva. Manténgala tan pequeña como permita su proceso, porque una tolerancia mayor deja pasar inadvertidos errores reales de extracción en el total.
{% endhint %}

## Páginas relacionadas

* [Más ajustes](README.md)
* [Reglas de validación personalizadas](../custom-validation-rules.md)
