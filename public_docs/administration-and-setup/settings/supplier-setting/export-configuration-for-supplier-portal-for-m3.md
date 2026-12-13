# Configuração de exportação do portal de fornecedores

<figure><img src="../../../.gitbook/assets/prior-t014-pt.png" alt="Configuração de exportação do portal de fornecedores."><figcaption><p>Configuração de exportação do portal de fornecedores.</p></figcaption></figure>

## Visão geral

Quando um fornecedor se regista ou altera os seus dados no portal de fornecedores, o DocBits pode criar ou atualizar o fornecedor no seu sistema ERP. A **configuração de exportação** define como: que programa ERP é chamado, que campo do portal vai para que campo do ERP e que valores fixos ou calculados são acrescentados. A configuração é um arquivo JSON, por isso é normalmente preparada por um consultor de integração ou por um administrador do DocBits que conheça tanto os campos do portal como os campos do ERP. Os exemplos desta página usam as interfaces do Infor ERP (programa `CRS620MI`).

Abra-a em **Configurações → Configurações do fornecedor → Configuração de exportação**. A página está disponível para administradores.

## Carregar ou alterar a configuração

1. Abra **Configuração de exportação**.
2. No painel da esquerda, as seções **ION-Mapping File**, **IDM Mapping File** e **Supplier Details Mapping** têm cada uma um campo **URL**. As duas primeiras permitem também carregar um arquivo de mapeamento. Se um arquivo já foi carregado antes, um botão **Download** permite recuperá-lo.
3. A própria configuração JSON é mostrada no editor à direita. Edite-a aí ou substitua-a pelo modelo padrão.
4. Selecione **Salvar** para aplicar a configuração.

Outros botões no editor:

* **Usar modelo padrão** substitui o conteúdo atual pelo modelo de configuração padrão fornecido pelo DocBits. Use-o deliberadamente, porque as suas próprias alterações no editor são substituídas.
* **Format** reformata o JSON para o tornar mais fácil de ler.

{% hint style="warning" %}
A configuração controla o que é escrito no seu sistema ERP. Teste as alterações primeiro com um fornecedor de teste num ambiente que não seja de produção e guarde uma cópia da configuração funcional antes de a alterar.
{% endhint %}

## Estrutura do arquivo de configuração

O arquivo é uma lista JSON. Cada entrada é um mapeamento para um programa ERP e define as ações a executar, os campos a mapear e eventuais condições.

| Chave | Significado | Exemplo |
| --- | --- | --- |
| `program` | O programa ERP ao qual o mapeamento se aplica. | `"program": "CRS620MI"` |
| `actions` | As ações ERP usadas para adicionar e para atualizar um registo. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | A lista de mapeamentos de campos. | Ver abaixo. |
| `loop_on` | Repete o mapeamento para cada item de uma lista nos dados do portal, por exemplo cada endereço ou referência de contacto. | `"loop_on": "address_details"` |

### Entradas de mapeamento de campos

| Chave | Significado |
| --- | --- |
| `erp_field_name` | O nome do campo no sistema ERP. |
| `value_field_name` | O nome do campo correspondente no portal de fornecedores. |
| `main_value_field` | Um campo do registo principal do fornecedor, usado dentro de um ciclo. |
| `value` | Um valor fixo, usado quando não existe campo no portal. |
| `if_conditions` | Condições opcionais que alteram o valor consoante um campo do portal. |
| `value_field_calculated` | Um valor calculado em tempo de execução, por exemplo `now()` para a data atual. |
| `mapping_field_name` e `mapping_list` | Traduzem um valor do portal para um valor ERP usando uma lista. |

Exemplos:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Um valor fixo que muda consoante o grupo de fornecedores (`SUTY` é `0`, mas `5` para o grupo `FRT`):

```json
{
    "erp_field_name": "SUTY",
    "value": "0",
    "if_conditions": [{
        "field_name": "supplier_group",
        "field_value": "FRT",
        "then_value": "5"
    }]
}
```

Um valor calculado:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Um valor traduzido através de uma lista:

```json
{
    "erp_field_name": "RFID",
    "mapping_field_name": "reference_type",
    "mapping_list": {
        "10": "PURCHASING",
        "15": "DLVRY PHN#",
        "20": "COA",
        "25": "QA",
        "30": "FINANCE",
        "35": "SALES"
    }
}
```

## O que faz o exemplo completo abaixo

| Mapeamento | Ações ERP | Dados do portal usados |
| --- | --- | --- |
| Fornecedor | `AddSupplier`, `UpdSupplier` | Número de fornecedor (`SUNO`), nome (`SUNM`), país (`CSCD`), número fiscal (`TINO`), mais valores fixos e condicionais. |
| Endereços (`loop_on: address_details`) | `AddAddress` para adicionar e atualizar | Número de fornecedor, endereço (`ADR1`), cidade (`TOWN`), código postal (`PONO`); a data de início é calculada com `now()`. |
| Referências (`loop_on: reference_details`) | `AddSupplierRef` para adicionar e atualizar | Número de fornecedor, tipo de referência, nome, telefone e e-mail; o tipo de referência é traduzido através de uma lista. |

## Exemplo completo

```json
[{
    "program": "CRS620MI",
    "actions": {
        "add": "AddSupplier",
        "update": "UpdSupplier"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "value_field_name": "supplier_number"
    }, {
        "erp_field_name": "SUNM",
        "value_field_name": "name"
    }, {
        "erp_field_name": "SUTY",
        "value": "0",
        "if_conditions": [{
            "field_name": "supplier_group",
            "field_value": "FRT",
            "then_value": "5"
        }]
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }, {
        "erp_field_name": "DTFM",
        "value_field_name": "date_format"
    }, {
        "erp_field_name": "ORTY",
        "value": "F20"
    }, {
        "erp_field_name": "DT4T",
        "value": "1"
    }, {
        "erp_field_name": "DTCD",
        "value": "2"
    }, {
        "erp_field_name": "CUCD",
        "value_field_name": "currency"
    }, {
        "erp_field_name": "TINO",
        "value_field_name": "tax_id"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "supplier_phone"
    }, {
        "erp_field_name": "CRTP",
        "value": "1"
    }, {
        "erp_field_name": "ATPR",
        "value": "1"
    }, {
        "erp_field_name": "SUCL",
        "value_field_name": "supplier_group"
    }, {
        "erp_field_name": "LNCD",
        "value_field_name": "language"
    }, {
        "erp_field_name": "CONO",
        "value": "100"
    }, {
        "erp_field_name": "TEDL",
        "value": "FOB"
    }, {
        "erp_field_name": "TEPY",
        "value_field_name": "payment_term"
    }, {
        "erp_field_name": "TEPA",
        "value": "001"
    }, {
        "erp_field_name": "PYME",
        "value": "CRP"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "address_details",
    "actions": {
        "add": "AddAddress",
        "update": "AddAddress"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "ADTE",
        "value_field_name": "address_type"
    }, {
        "erp_field_name": "ADID",
        "value_field_name": "address_type",
        "if_conditions": [{
            "field_name": "address_type",
            "field_value": "10",
            "then_value": ""
        }]
    }, {
        "erp_field_name": "STDT",
        "value_field_calculated": "now()"
    }, {
        "erp_field_name": "ADR1",
        "value_field_name": "address"
    }, {
        "erp_field_name": "TOWN",
        "value_field_name": "city"
    }, {
        "erp_field_name": "ECAR",
        "value_field_name": "state"
    }, {
        "erp_field_name": "PONO",
        "value_field_name": "postal_code"
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "reference_details",
    "actions": {
        "add": "AddSupplierRef",
        "update": "AddSupplierRef"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "RFTY",
        "value_field_name": "reference_type"
    }, {
        "erp_field_name": "RFID",
        "mapping_field_name": "reference_type",
        "mapping_list": {
            "10": "PURCHASING",
            "15": "DLVRY PHN#",
            "20": "COA",
            "25": "QA",
            "30": "FINANCE",
            "35": "SALES"
        }
    }, {
        "erp_field_name": "YRE1",
        "value_field_name": "reference_name"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "telephone_no"
    }, {
        "erp_field_name": "EMAL",
        "value_field_name": "email_address"
    }]
}]
```

**Guias relacionados** · [Configuração do Fornecedor](README.md)
