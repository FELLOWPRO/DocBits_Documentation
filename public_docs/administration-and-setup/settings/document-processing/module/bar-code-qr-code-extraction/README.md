# Extração de códigos de barras / QR

{% hint style="info" %}
**Relacionado:** Para ler manualmente um valor de código de barras/QR durante a validação de um documento e atribuí-lo a um campo, consulte [Atribuição por código de barras](../barcode-assignment.md).
{% endhint %}

## **Visão geral**

Este módulo extrai informações de **códigos de barras e códigos QR** incorporados em documentos durante o processamento. Um único interruptor ativa a extração para os dois tipos de código. Os valores extraídos podem ser usados para correspondência, validação e exportação, para atribuir um valor a um campo e para dividir digitalizações de várias páginas em documentos separados.

## Como habilitar a Extração de códigos de barras / QR

Para ativar a funcionalidade, siga estes passos:

1. **Abra Configurações**:
   * No painel, vá para **Configurações**.
   * Selecione **Processamento de documentos** (grupo **Processamento de documentos** da barra lateral), depois **Módulo** e abra **Integração de documentos**.
2. **Ative a funcionalidade**:
   * No cartão **Tipo de documento**, localize a opção **Bar-Code/QR Code extraction**.
   *   Mova o interruptor para ativá-la. O campo **Select** aparece então; escolha os tipos de código que o DocBits deve ler.\
       \


       <figure><img src="../../../../../.gitbook/assets/image (445).png" alt=""><figcaption></figcaption></figure>

## **Tipos de código suportados**

O DocBits suporta a extração dos seguintes tipos de código:

* **QR-CODE**
* **EAN-2**, **EAN-5**, **EAN-8**, **EAN-13**
* **UPC-A**, **UPC-E**
* **ISBN-10**, **ISBN-13**
* **COMPOSITE**
* **I25**&#x20;
* **DATABAR**, **DATABAR-EXP**
* **CODABAR**
* **CODE-39**, **CODE-93**, **CODE-128**
* **PDF-417**
* **SQ-CODE**

## Padrões de QR codes de pagamento

Além da decodificação genérica de QR, o DocBits reconhece **sete padrões distintos de QR codes de pagamento** e extrai automaticamente seus campos de pagamento para a resposta da API do documento. Cada padrão inclui seu próprio prefixo de campo (p. ex. `swissqr_*`, `girocode_*`), de modo que os valores ficam disponíveis para matching, validação e exportação sem decodificação manual.

| # | Padrão | Região | Prefixo de campo | Uso típico |
|---|--------|--------|------------------|------------|
| 1 | [Swiss QR Bill](swiss-qr-code.md) | Suíça | `swissqr_*` | Toda fatura suíça desde 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | Pagamentos SEPA |
| 3 | [SPAYD / SPD](spayd.md) | CZ, parcialmente SK | `spayd_*` | Padrão da Associação Bancária Tcheca |
| 4 | [PagoPA](pagopa.md) | IT (administração pública) | `pagopa_*` | Obrigatório em faturas da PA italiana |
| 5 | [URIs de pagamento cripto](crypto-uris.md) | Global (cripto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK e outros | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Arábia Saudita | `zatca_*` | Obrigatório em toda fatura do KSA |

**A detecção é automática.** Cada string QR decodificada é inspecionada pelo seu prefixo mágico (p. ex. `SPC\n0200` para Swiss QR Bill v2.0 ou `PAGOPA|002|` para PagoPA); apenas padrões reconhecidos são analisados em campos estruturados.

## Atribuição por código de barras

A Atribuição por código de barras permite que os validadores atribuam um valor de código de barras extraído a um campo do documento, como Número do PO ou Número da fatura, durante a validação dos campos. Tem o seu próprio interruptor em **Settings → Document Processing → Module**. Consulte [Atribuição por código de barras](../barcode-assignment.md).

## Dividir documentos por código de barras / QR

Pode dividir um documento de várias páginas em documentos separados sempre que uma página tiver um código de barras correspondente.

1. Vá para **Settings → Document Processing → Classification and Extraction**.
2. Localize a opção **Document Splitting**.
3. Em **Split**, selecione **Split by Barcode / QR Code**.
4. Em **Barcode Type**, escolha um ou mais dos tipos de código suportados listados acima.
5. Em **Barcode Pattern**, defina o padrão que aciona uma divisão. Pode ser uma string fixa ou uma expressão regular, por exemplo `^INV\d{6}$` para corresponder a códigos de barras como `INV123456`.

Durante o processamento, cada página que contém um código de barras correspondente inicia um **novo documento**.
