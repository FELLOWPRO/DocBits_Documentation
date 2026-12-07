# Primero y adyacentes

Esta política está pensada para cadenas de aprobación basadas en un centro de coste y un solicitante. Devuelve dos resultados: el resultado de la primera regla cuyas condiciones son verdaderas y el resultado de una segunda regla vinculada a la primera a través del **solicitante** (**requisitioner**).

Cómo funciona:

1. Las reglas se comprueban de arriba abajo. La primera regla cuyas condiciones son todas verdaderas proporciona el primer resultado, normalmente un usuario.
2. DocBits busca entonces una regla que tenga una condición sobre el campo **requisitioner** cuyo valor sea el usuario devuelto por la primera regla y cuyas demás condiciones también sean verdaderas. Su resultado pasa a ser el segundo resultado, por ejemplo el siguiente aprobador de la cadena.
3. Si en el paso 1 no coincide ninguna regla, el árbol de decisión informa de que no se han encontrado condiciones coincidentes para el centro de coste y el usuario.

Como la política depende de los campos **requisitioner** y de centro de coste, úsela solo para árboles de cadenas de aprobadores de este tipo. Para cualquier otra decisión, use [En primer lugar](first-policy.md), [Regla Orden](rule-order-policy.md) u otra política.

Para obtener la primera coincidencia y, simplemente, la regla situada directamente debajo, use en su lugar la política **First & Next**.
