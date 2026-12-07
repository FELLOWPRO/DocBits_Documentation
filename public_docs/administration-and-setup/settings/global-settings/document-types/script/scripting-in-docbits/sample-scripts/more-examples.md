# Formatar e Combinar Campos

Dois exemplos curtos para valores de campos que têm de seguir um formato fixo. Ambos usam o gatilho `AFTER_FORMATTING`; consulte [Scripts de Exemplo](README.md#triggers) para ver onde é selecionado. Os nomes dos campos são exemplos; substitua-os pelos campos do seu tipo de documento.

## Preencher números de referência com zeros à esquerda

**Objetivo:** Alguns sistemas externos ou autoridades esperam números de referência de comprimento fixo, por exemplo 10 caracteres. O script preenche à esquerda com zeros os números mais curtos, por exemplo `12345` passa a `0000012345`. Aplica-se a um tipo de documento com um campo `reference_number`, como um certificado de exportação.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Pad to a minimum length of 10 characters
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Um campo vazio fica inalterado. Confirme o comprimento exigido com o sistema recetor antes de usar o script.

## Construir um número de fatura estendido

**Objetivo:** Combina o número da fatura e o número da ordem de compra num único identificador, por exemplo `INV-1001-PO-77`, para facilitar o rastreio dos documentos. O resultado é escrito no campo `invoice_extended_number`, que é criado se não existir.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Join the parts that are present, separated by a hyphen
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Se faltar uma parte, é usada apenas a parte disponível. Se faltarem as duas, o campo não é alterado.

## Funções utilizadas

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Ler o valor de um campo
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Escrever o valor de um campo, cria o campo se necessário
