# Validação do valor total

A **Total Amount Validation** (validação do valor total) decide com que rigor o DocBits compara o valor total **calculado** de um documento com o valor total **extraído**. Se os dois diferirem mais do que o permitido, o campo é marcado a vermelho no ecrã de validação. Utilize a definição para aceitar pequenas diferenças de arredondamento ou para exigir uma correspondência exata.

A definição aplica-se a um tipo de documento de cada vez. O cartão só é mostrado para estes tipos de documento: **Invoice**, **Order Confirmation**, **Credit Note** e **Customer Orders**.

## Abrir a definição

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, selecione o ícone de engrenagem (**Mais configurações**).
3. Expanda **Total Amount Validation**. O seu subtítulo diz *Check of the calculated against the extracted total amount*.

## O interruptor de tolerância

O cartão tem um interruptor, **Allow a tolerance for the total amount**. Tem três estados:

| Estado | Efeito |
| --- | --- |
| Nunca guardado para este tipo de documento | O cartão mostra uma nota de que se aplica a tolerância de arredondamento predefinida da organização. Este é o estado de um tipo de documento antes de alguém ter utilizado o interruptor. |
| **Desativado** (guardado) | Qualquer diferença entre o total calculado e o extraído marca o campo a vermelho, mesmo uma diferença de 0,01. |
| **Ativado** | São aceites diferenças até ao máximo que definir. |

Para exigir uma correspondência exata num tipo de documento que nunca foi guardado, ative a tolerância e desative-a de novo.

Quando o interruptor está ativado, aparecem dois campos:

| Campo | Significado |
| --- | --- |
| **Max. difference** | A maior diferença aceite. Introduza um número igual ou superior a 0. O valor predefinido é **0.1**. |
| Unidade | **Value** para um montante absoluto, ou **%** para uma percentagem do total calculado. Uma percentagem tem de estar entre 0 e 100. |

Cada alteração é guardada no momento em que a faz, com a mensagem *Saved Successfully!*.

{% hint style="info" %}
Uma tolerância torna a verificação mais permissiva. Mantenha-a tão pequena quanto o seu processo permitir, porque uma tolerância maior deixa passar despercebidos erros reais de extração no total.
{% endhint %}

## Páginas relacionadas

* [Mais Configurações](README.md)
* [Regras de Validação Personalizadas](../custom-validation-rules.md)
