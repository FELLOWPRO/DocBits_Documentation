# Criando e Editando Scripts

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
Scripts de documentos do DocBits: automatizar lógica personalizada no fluxo de trabalho dos documentos
{% endembed %}

Crie um script quando quiser que o DocBits aplique a sua própria regra a todos os documentos de um tipo de documento. Os scripts são escritos em Python; o editor não tem seleção de linguagem. Precisa do módulo **Document Script** (caso contrário, falta a ligação **Roteiros**) e de uma conta de administrador (caso contrário, o editor mostra um cartão **Sem acesso**). Esta página explica o editor e mostra um primeiro exemplo funcional. Ativar e desativar scripts, versões e ordem de execução estão descritos em [Ativar e gerir scripts](script-activation-and-management.md).

## Criar um script

1. Abra **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Roteiros** no cartão do tipo de documento.
2. Clique em **Novo**. O editor de scripts abre.
3. Preencha os campos no topo do editor:

| Campo | Significado |
| --- | --- |
| **Nome** | Um nome com significado que descreva o propósito do script. |
| **Tipo de documento** | O tipo de documento a que o script se aplica. |
| **Subtipo de documento** | Opcional. Limita o script a um subtipo de documento. |
| **Acionar em** | Quando o script é executado, por exemplo **After Extraction** ou **Before Validation**. Consulte a lista em [Script](README.md). |
| **Execution order** | Um número inteiro a partir de 0. Entre scripts com o **mesmo gatilho**, os números mais baixos são executados primeiro; os scripts com gatilhos diferentes são executados pela ordem dos passos de processamento, e **All** é executado em último lugar. |

4. Escreva o código. Todos os scripts recebem o documento como `document_data`; as funções disponíveis estão descritas em [Scripting no DocBits](scripting-in-docbits/README.md). Um script novo começa com um modelo. A barra de ferramentas do editor oferece **Formatar**, **Anular alterações não guardadas**, **Guardar**, o chat de IA ([Assistente de IA no editor de scripts](script-ai-assistant.md)) e **Mostrar histórico de versões**.
5. Clique em **Guardar**.

## Um primeiro exemplo

Este script converte símbolos e palavras de moeda em códigos ISO. Defina **Acionar em** como **After Extraction** e o tipo de documento como **Fatura**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

Há mais exemplos nos [scripts de exemplo](scripting-in-docbits/sample-scripts/README.md).

## Antes de confiar num script

Um script ativo é executado em todos os documentos novos do tipo de documento. Depois de guardar, verifique o estado **Ativo/Inativo**, teste o script processando documentos representativos (o editor não tem um botão **Testar**) e mantenha-o inativo até o resultado estar correto. Consulte [Testando Scripts](testing-scripts.md).

Para alterar um script que já está publicado, crie um rascunho a partir do seu histórico de versões; consulte [Ativar e gerir scripts](script-activation-and-management.md).
