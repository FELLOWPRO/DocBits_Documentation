# Códigos do relatório de validação

Procure o código no relatório e abra a linha indicada no XML. Resolva primeiro os erros de leitura, que podem impedir outras verificações.

[Relatório de validação](validation-report.md)

## Ficheiro e XML em anexo

| Código | Como proceder |
| --- | --- |
| `PDF-UNREADABLE` | Abra o PDF original. Se estiver danificado, peça outra cópia. |
| `PDFA-NOT-A3` | Verifique a versão PDF/A. Se necessário, peça uma nova exportação em PDF/A-3. |
| `FX-AF-MISSING` | Peça ao fornecedor que volte a gerar o PDF com o XML da fatura incorporado. |
| `XML-PARSE` | Verifique a linha e a coluna indicadas. Peça a correção de etiquetas XML inválidas. |
| `XSD-VALIDATION-ERROR` | A estrutura não respeita o esquema. Comunique ao fornecedor o nome do elemento e o caminho XML. |

## Versão e verificações efetuadas

| Código | Como proceder |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Compare a versão declarada com as versões aceites para o tipo de documento. |
| `VAL-PROFILE-NOT-ALLOWED` | Confirme o perfil ZUGFeRD ou Factur-X com o administrador. |
| `VAL-VERSION-NO-BUNDLE` | Faltam as regras desta versão. O DocBits não verificou o esquema nem as regras de negócio. Pode acontecer com XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | Não há regras para o formato indicado. Esta ocorrência por si só não bloqueia a fatura. Consulte o administrador. |
| `VAL-RULES-NOT-CHECKED` | Não foram aplicadas regras de negócio. Indique ao administrador o formato, o perfil e a hora da verificação. |

## Identificação e montantes

| Código | Como proceder |
| --- | --- |
| `BR-CO-26` | Peça um identificador do vendedor no XML (BT-29, BT-30 ou BT-31). |
| `BR-DE-15` | Falta a referência do comprador (BT-10). Indique ao fornecedor o valor acordado. |
| `VAL-BUYER-REFERENCE-MISSING` | A organização exige a referência para este formato. Reveja a opção no assistente. |
| `VAL-AMOUNT-SUM-MISMATCH` | Compare o total com a soma calculada e a tolerância de arredondamento. |

## Dados bancários e IVA

| Código | Como proceder |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | Os dígitos de controlo não coincidem. Peça ao fornecedor que confirme o IBAN. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Compare o prefixo do IBAN com a restrição de país. |
| `VAL-BIC-MISSING` | Falta o BIC exigido para a transferência. Confirme o meio de pagamento. |
| `VAL-BIC-INVALID` | Peça ao fornecedor que verifique o formato do BIC. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Verifique se aceita a autoliquidação (`AE`). |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Reveja a opção para transmissões intracomunitárias (`K`). |

Se alterou uma definição, reinicie o processamento. Se o fornecedor corrigiu a fatura, processe o novo ficheiro como um documento separado.

[Próximo passo e rejeitar um documento](validation-next-step-and-reject.md)
