# Exemplos de fatura eletrônica

[Validar faturas eletrónicas com as regras da KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

Esta página mostra o aspecto de uma fatura eletrônica depois de o DocBits processá-la e exportá-la para os sistemas de destino: o sistema de gerenciamento de documentos (IDM), o Infor ERP / SAP e o Infor M3. Cada formato abaixo tem um arquivo de exemplo de entrada que você pode baixar e capturas de tela do resultado. As capturas de tela são exemplos históricos dos sistemas externos; o idioma e o layout da interface deles podem diferir da sua instalação, e os seus próprios campos dependem da sua configuração de exportação. Para o mapeamento de campos dos formatos XRechnung CII, consulte a [visão geral do XRechnung](../xrechnung/README.md).

{% embed url="https://youtu.be/li8KjWO18eU" %}
Tutorial de faturação eletrônica do DocBits: processar XRechnung e ZUGFeRD/Factur-X, validar dados e automatizar fluxos de trabalho
{% endembed %}

| Formato | Sintaxe | Arquivo de exemplo | Capturas de tela da exportação |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | não disponível | abaixo nesta página |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | abaixo nesta página |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | abaixo nesta página |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | abaixo nesta página |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | abaixo nesta página |
| FacturX | CII (PDF com XML incorporado) | `extended.xml`, `Basic.xml` | abaixo nesta página |


## XRechnung 1.2 e 2.0

Arquivo de exemplo do **XRechnung UBL 1.2**:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Como o arquivo é exportado (1.2)](xrechnung-1.2.md)

Arquivo de exemplo do **XRechnung UBL 2.0**:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Como o arquivo é exportado (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

Não há arquivo de exemplo disponível para esta versão.

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Visualização do documento no Infor IDM com a aba Atributos mostrando os campos da fatura, os dados do fornecedor e a pré-visualização em PDF de uma fatura de exemplo"><figcaption><p>Visualização do documento no Infor IDM com a aba Atributos mostrando os campos da fatura, os dados do fornecedor e a pré-visualização em PDF de uma fatura de exemplo</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Formulário de fatura de compra recebida no Infor para uma fatura de exemplo, com dados gerais, datas, valores e uma aba de linhas de imposto"><figcaption><p>Formulário de fatura de compra recebida no Infor para uma fatura de exemplo, com dados gerais, datas, valores e uma aba de linhas de imposto</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Lista de faturas de fornecedor APS450 mostrando a fatura de exemplo exportada com o valor de 1514,87 EUR"><figcaption><p>Lista de faturas de fornecedor APS450 mostrando a fatura de exemplo exportada com o valor de 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Arquivo de exemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Visualização do documento no Infor IDM da fatura exportada, com pré-visualização em PDF e aba Atributos mostrando número da fatura, datas e totais"><figcaption><p>Visualização do documento no Infor IDM da fatura exportada, com pré-visualização em PDF e aba Atributos mostrando número da fatura, datas e totais</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Fatura de compra recebida no Infor ERP / SAP com dados da fatura, valores e a aba Tax Lines by External Invoice"><figcaption><p>Fatura de compra recebida no Infor ERP / SAP com dados da fatura, valores e a aba Tax Lines by External Invoice</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Linha da lista de faturas de fornecedor no Infor M3 para um fornecedor de exemplo com o valor de 357,00 EUR"><figcaption><p>Linha da lista de faturas de fornecedor no Infor M3 para um fornecedor de exemplo com o valor de 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Arquivo de exemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="Documento no IDM com a aba de atributos mostrando número da fatura, datas, pedido de compra, valores líquido, de imposto e total e um fornecedor de exemplo ao lado da pré-visualização da fatura"><figcaption><p>Documento no IDM com a aba de atributos mostrando número da fatura, datas, pedido de compra, valores líquido, de imposto e total e um fornecedor de exemplo ao lado da pré-visualização da fatura</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Fatura de compra recebida no Infor ERP / SAP com dados da fatura, datas, valores de 8.980,00 EUR e uma linha de imposto para o código de imposto 004"><figcaption><p>Fatura de compra recebida no Infor ERP / SAP com dados da fatura, datas, valores de 8.980,00 EUR e uma linha de imposto para o código de imposto 004</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Linha da lista de faturas de fornecedor no Infor M3 para uma fatura de exemplo de um fornecedor de exemplo, valor de 10686,20 EUR, tipo 20-Supplier invoice"><figcaption><p>Linha da lista de faturas de fornecedor no Infor M3 para uma fatura de exemplo de um fornecedor de exemplo, valor de 10686,20 EUR, tipo 20-Supplier invoice</p></figcaption></figure>

## XRechnung 3.0

Arquivo de exemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="Visualização do documento no IDM com o PDF da fatura renderizado e a aba Atributos mostrando número da fatura, datas, valores e moeda"><figcaption><p>Visualização do documento no IDM com o PDF da fatura renderizado e a aba Atributos mostrando número da fatura, datas, valores e moeda</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Fatura de compra recebida no Infor ERP / SAP com dados da fatura, valores e uma linha de imposto para a Alemanha"><figcaption><p>Fatura de compra recebida no Infor ERP / SAP com dados da fatura, valores e uma linha de imposto para a Alemanha</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Linha da lista de faturas de fornecedor no Infor M3 com número da fatura do fornecedor, beneficiário, nome do fornecedor, valor em EUR e datas"><figcaption><p>Linha da lista de faturas de fornecedor no Infor M3 com número da fatura do fornecedor, beneficiário, nome do fornecedor, valor em EUR e datas</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Arquivo de exemplo:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Atributos do documento no Infor de uma fatura de exemplo mostrando os valores extraídos pelo DocBits"><figcaption><p>Atributos do documento no Infor de uma fatura de exemplo mostrando os valores extraídos pelo DocBits</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Fatura de compra recebida no Infor ERP / SAP com dados da fatura, valores e uma linha de imposto"><figcaption><p>Fatura de compra recebida no Infor ERP / SAP com dados da fatura, valores e uma linha de imposto</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Linha da grade do Infor para uma fatura de exemplo com valor, nome do fornecedor e ID de correlação"><figcaption><p>Linha da grade do Infor para uma fatura de exemplo com valor, nome do fornecedor e ID de correlação</p></figcaption></figure>

## FacturX

Arquivos de exemplo: perfil Extended e Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="Exportação IDM FacturX Extended"><figcaption><p>Exportação IDM FacturX Extended</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="Exportação Infor ERP / SAP FacturX Extended"><figcaption><p>Exportação Infor ERP / SAP FacturX Extended</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="Exportação Infor M3 FacturX Extended"><figcaption><p>Exportação Infor M3 FacturX Extended</p></figcaption></figure>

### Basic

**Exportações para o sistema de gerenciamento de documentos (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="Exportação IDM FacturX Basic"><figcaption><p>Exportação IDM FacturX Basic</p></figcaption></figure>

**Exportado para o Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="Exportação Infor ERP / SAP FacturX Basic"><figcaption><p>Exportação Infor ERP / SAP FacturX Basic</p></figcaption></figure>

**Exportado para o Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="Exportação Infor M3 FacturX Basic"><figcaption><p>Exportação Infor M3 FacturX Basic</p></figcaption></figure>
