---
description: "O XRechnung tem treze versões, de 1.0 a 3.0.2, cada uma em CII e UBL (26 designações de versão e sintaxe), mais entradas separadas de nota de crédito em CII para as três últimas versões. ZUGFeRD inclui perfis antigos e entradas 2.5 em CII e UBL."
---

# Alemanha

Utilize este guia para ver que formatos de e-fatura o DocBits tem configurados para a Alemanha, que versões e sintaxes as entradas abrangem e onde os encontrar nas definições. Indica o que verificar antes de testar uma e-fatura recebida relativa a este país.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

XRechnung tem treze designações de versão, de 1.0 a 3.0.2, cada uma em CII e UBL. ZUGFeRD inclui perfis antigos e entradas 2.5 em CII e UBL.

**Sintaxe:** CII / UBL / PDF + XML

A sintaxe, a versão da publicação e o perfil são escolhas diferentes. Não deduza uma edição Factur-X a partir do marcador partilhado 1p0.

## Formatos e componentes

Todos os formatos da tabela têm configurados os quatro componentes (reconhecimento, Transformation, Preview e Extraction Paths). O tipo de documento é o tipo sob o qual a configuração é consultada. Uma Transformation pode ainda assim classificar uma nota de crédito através de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento guardado.

### XRechnung

O XRechnung é o padrão alemão para faturas eletrónicas dirigidas a entidades públicas e aos seus fornecedores. Baseia-se na EN 16931 e está disponível em duas sintaxes, **CII** e **UBL**. O DocBits tem uma designação de formato para cada versão abaixo nas duas sintaxes (26 designações). Para as versões 3.0, 3.0.1 e 3.0.2, o formato CII tem também uma entrada separada para notas de crédito, num total de 29 designações.

| Versão | O que é | CII | UBL | Nota de crédito CII | Nota prática |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Versão inicial | Sim | Sim | - | Mantida para documentos antigos. |
| 1.1 | Versão inicial | Sim | Sim | - | Mantida para documentos antigos. |
| 1.2 | Versão inicial | Sim | Sim | - | Mantida para documentos antigos. |
| 1.2.1 | Versão inicial | Sim | Sim | - | Mantida para documentos antigos. |
| 1.2.2 | Versão inicial | Sim | Sim | - | Mantida para documentos antigos. |
| 2.0 | Reestruturação importante com regras de validação atualizadas | Sim | Sim | - | Geração anterior. |
| 2.0.1 | Versão de correção de erros da 2.0 | Sim | Sim | - | Geração anterior. |
| 2.1 | Regras de validação Schematron melhoradas | Sim | Sim | - | Geração anterior. |
| 2.2 | Regras de negócio adicionais | Sim | Sim | - | Geração anterior. |
| 2.3 | Alinhamento com o Peppol | Sim | Sim | - | Geração anterior. |
| 3.0 | Geração atual, alinhada com as atualizações mais recentes da EN 16931 | Sim | Sim | Sim | Utilize para novos documentos, a não ser que o seu fornecedor envie uma versão anterior. |
| 3.0.1 | Versão de manutenção da 3.0 (correções, regras de negócio atualizadas e validação Schematron) | Sim | Sim | Sim | Mesma família da 3.0. |
| 3.0.2 | Versão de manutenção da 3.0 (correções, regras de negócio atualizadas e validação Schematron) | Sim | Sim | Sim | Mesma família da 3.0. |

A versão utilizada por um fornecedor está declarada no interior do XML (identificador de personalização). Utilize a versão que consta do ficheiro, e não a que espera, ao procurar a designação de formato correspondente. A designação que procura nas Definições tem a forma `XRECHNUNG <versão> <CII ou UBL>`, por exemplo `XRECHNUNG 3.0.2 UBL`.

O mapeamento de campos e a configuração estão descritos na [visão geral do XRechnung](../xrechnung/README.md) e no [mapeamento de campos do XRechnung](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Pré-visualizações predefinidas

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Pré-visualização predefinida do DocBits de uma fatura XRechnung em sintaxe CII"><figcaption><p>Pré-visualização predefinida do DocBits de uma fatura XRechnung CII (o esquema da pré-visualização é o mesmo para todas as versões).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Pré-visualização predefinida do DocBits de uma fatura XRechnung em sintaxe UBL"><figcaption><p>Pré-visualização predefinida do DocBits de uma fatura XRechnung UBL (o esquema da pré-visualização é o mesmo para todas as versões).</p></figcaption></figure>

### Documentos de encomenda XRechnung

| Formato | Tipo de documento |
| --- | --- |
| `XRECHNUNG ORDER` | Encomenda |
| `XRECHNUNG ORDER RESPONSE` | Confirmação de encomenda |

### ZUGFeRD e outros

| Formato | Tipo de documento |
| --- | --- |
| `EDNA UTILITY CII` | Fatura |
| `ZUGFERD 1.0 BASIC` | Fatura |
| `ZUGFERD 1.0 COMFORT` | Fatura |
| `ZUGFERD 1.0 EXTENDED` | Fatura |
| `ZUGFERD 2.2` | Fatura |
| `ZUGFERD 2.3.2` | Fatura |
| `ZUGFERD 2.4` | Fatura |
| `ZUGFERD 2.5 CII` | Fatura |
| `ZUGFERD 2.5 UBL` | Fatura |

<details>

<summary>Designações de configuração adicionais</summary>

Estas designações têm entradas de configuração, mas não têm uma regra de reconhecimento autónoma. Uma família genérica ou um refinamento da identificação pode selecionar um caminho compatível. A sua presença, por si só, não comprova a deteção automática dessa publicação ou desse perfil.

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

Para as regras sobre os números de versão do Factur-X e do ZUGFeRD, consulte [Factur-X / ZUGFeRD: não inventar uma versão da publicação](README.md#factur-x--zugferd-nao-inventar-uma-versao-da-publicacao).

## Vídeo explicativo

Este vídeo curto percorre a seleção do formato e a configuração para a Alemanha.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/pt.mp4" %}

## Verificar um formato na sua organização

Conserve o XML original (ou o PDF com o XML incorporado) e leia nele a versão ou o perfil declarado. Em seguida, abra **Definições → Processamento de documentos → Tipos de documento → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo testes e ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

<details>

<summary>Páginas de detalhe de cada formato</summary>

* [🇩🇪 XRECHNUNG, todas as versões 1.0 a 3.0.2 (CII e UBL)](germany.md#xrechnung)
* [Visão geral e configuração do ZUGFeRD](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
