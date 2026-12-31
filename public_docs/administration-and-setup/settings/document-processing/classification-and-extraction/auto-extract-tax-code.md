# Extrair automaticamente o código de imposto

Quando esta definição está ativa, o DocBits preenche automaticamente o campo do código de imposto no ecrã de validação, para que os revisores não tenham de o escolher em cada fatura. O código é derivado do tipo de documento (fatura de custos ou fatura de encomenda), de a fatura mostrar ou não um montante de imposto, da percentagem de imposto e do país do fornecedor em comparação com o país da sua empresa.

## Pré-requisitos

* Está configurado um **campo de código de imposto** para o tipo de documento. Sem ele, não há nada para preencher.
* Os seus códigos de imposto no ERP correspondem aos códigos da tabela abaixo. A tabela mostra os códigos que a lógica automática usa; confirme-os com a sua própria configuração antes de confiar no resultado.

## Onde ativar

1. Acesse **Configurações → Processamento de documentos → Classificação e extração**.
2. Na aba **Geral**, expanda **Extração** e ative **Extração automática do código tributário**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1-pt.png" alt="Seção Extração com a opção de extração automática do código tributário desativada"><figcaption><p>Ative a opção Extração automática do código tributário para que o DocBits preencha o código na tela de validação.</p></figcaption></figure>

## Como o código de imposto é determinado

* **Fatura de custos** é uma fatura sem número de PO. **Fatura de encomenda** é uma fatura com número de PO.
* O país do fornecedor é obtido dos dois primeiros carateres do NIF/ID fiscal ou do país da morada do fornecedor.
* «País da empresa» é o país da sua própria empresa; «país da UE» e «país fora da UE» são verificados com a tabela de países do ERP.
* O valor de texto («LD», «ED», «ID», «IG») é combinado com a percentagem de imposto, arredondada para o maior montante absoluto da fatura.

| Tipo de fatura | Montante de imposto na fatura | País do fornecedor | Código de imposto | Valor de texto |
| --- | --- | --- | --- | --- |
| Fatura de custos | Sim | País da empresa | NAGDH | LD + % |
| Fatura de custos | Não | País da empresa | NAGD0 | LD + % |
| Fatura de custos | Não | Outro país da UE | EUDH | ED 0 % |
| Fatura de custos | Não | País fora da UE | IMGD | ID 0 % |
| Fatura de encomenda | Sim | País da empresa | NAHGH | IG + % |
| Fatura de encomenda | Não | País da empresa | NAHG0 | IG + % |
| Fatura de encomenda | Sim | Outro país da UE | EUGH | ED 0 % |
| Fatura de encomenda | Sim | País fora da UE | IMHG | IG 0 % |

{% hint style="info" %}
Os códigos acima são os que a lógica automática usa. Aqui não se descreve se podem ser alterados por organização; contacte o suporte se o seu ERP usar outros códigos de imposto.
{% endhint %}

Os revisores ainda podem alterar o código de imposto no ecrã de validação antes de aprovar um documento.

**Guias relacionados** · [Classificação e extração](README.md)
