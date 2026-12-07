# Expressões regulares (Regex)

Uma expressão regular (regex) descreve um padrão de texto, por exemplo uma palavra como "Gutschrift" ou o formato de um número de encomenda. O DocBits usa expressões regulares em dois lugares: para classificar documentos com o Gestor de Regex e dentro de scripts para ler ou limpar valores.

## Classificar documentos com o Gestor de Regex

O Gestor de Regex classifica um documento procurando um padrão no seu texto. Se o padrão corresponder, o documento recebe o tipo de documento (e, no caso de um padrão de origem, a origem) a que o padrão pertence. Um padrão para "Gutschrift" pode, por exemplo, classificar um documento como nota de crédito.

Trabalha-se com ele ao criar um tipo de documento personalizado: escolha **Regex** em vez de **Auto** no passo de criação. Não existe uma entrada Regex separada nos cartões dos tipos de documento. Os passos estão descritos em [Gestor de Regex](../../../../setup/document-types/regex-manager.md).

## Usar expressões regulares em scripts

Os scripts podem procurar e substituir texto com as funções `re_search`, `re_sub` e `re_findall`, por exemplo para extrair um número de encomenda do texto do documento ou para remover caracteres indesejados de um número de fatura. Consulte [Funções Utilitárias](../script/scripting-in-docbits/utility-functions.md) e [Scripting no DocBits](../script/scripting-in-docbits/README.md).

## Escrever e testar um padrão

1. Anote o que o padrão deve encontrar e reúna exemplos reais, incluindo valores que **não** devem corresponder.
2. Mantenha o padrão o mais simples possível. Use `\d` para um dígito, `\w` para uma letra, dígito ou sublinhado, `\s` para um espaço, `.` para qualquer caractere, `?` para zero ou um, `+` para um ou mais e `*` para qualquer número de repetições. Escape caracteres especiais como `.` com uma barra invertida se pretender o próprio caractere.
3. Seja específico o suficiente para evitar correspondências falsas, por exemplo `Order number:\s*(\d+)` em vez de `\d+`.
4. Teste com documentos de diferentes fornecedores e layouts antes de confiar no padrão. Num ambiente de cliente, teste primeiro numa organização de teste.
5. Documente para que serve o padrão, para que os colegas possam mantê-lo.

Se um padrão corresponder a demasiado, verifique partes gananciosas como `.*` e torne-as mais específicas. Se não corresponder a nada, verifique espaços, quebras de linha e caracteres especiais no texto do documento.
