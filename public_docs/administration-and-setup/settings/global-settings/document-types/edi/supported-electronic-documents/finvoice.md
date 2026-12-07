---
description: Suporte para documentos eletrónicos Finvoice (1.3, 2.0, 2.01 e 3.0) no DocBits
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Antes de confiar neste formato.** Verifique a versão de origem antes de escolher um mapeamento. A designação TEAPPSXML não indica uma edição. Visão geral do país: [Finlândia](finland.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Finlândia |
| **Tipos de documento** | Fatura, nota de crédito (consulte as versões) |
| **Formato** | XML (envelope SOAP até à versão 2.01) |
| **Padrão** | Finvoice 1.3, 2.0, 2.01, 3.0 |

O Finvoice é o padrão finlandês de faturação eletrónica, mantido pela Finance Finland. Define um formato XML estruturado para a faturação entre os bancos finlandeses e os seus clientes empresariais. O DocBits suporta quatro versões. Partilham uma pré-visualização e o mesmo conjunto de componentes, por isso são descritas nesta página.

## Versões

| Versão | O que é | Tipos de documento | Formato |
| --- | --- | --- | --- |
| Finvoice 1.3 | Uma versão anterior. Utiliza um envelope de mensagem SOAP. | Fatura | XML (envelope SOAP) |
| Finvoice 2.0 | Melhor suporte para condições de pagamento, detalhes de entrega e comunicação do IVA da UE. Mantém o modelo de transporte baseado em SOAP utilizado pelas redes bancárias finlandesas. | Fatura, nota de crédito | XML (envelope SOAP) |
| Finvoice 2.01 | Uma versão de manutenção que corrigiu problemas de esquema da 2.0 e acrescentou referências a anexos e cenários de faturação iniciada pelo comprador. | Fatura, nota de crédito | XML (envelope SOAP) |
| Finvoice 3.0 | Introduz o alinhamento com a Norma Europeia EN 16931, mantendo a retrocompatibilidade com a infraestrutura bancária finlandesa. Suporta a faturação nacional e transfronteiriça. | Fatura, nota de crédito | XML |

Verifique a versão declarada no seu ficheiro antes de escolher um mapeamento.

## Onde encontrar

Abra **Definições → Processamento de documentos → Tipos de documento**, selecione o tipo de documento e abra **E-Doc**. Aí vê os três passos que o DocBits executa para este formato (Transformation, Extraction paths, Preview). Consulte [Documentos eletrónicos e configuração EDI](../README.md).

## O que o DocBits oferece

| Componente | Estado |
| --- | --- |
| Pré-visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

Estes são os passos que o DocBits disponibiliza para este formato. Não certificam uma assinatura digital nem a aceitação por uma autoridade fiscal ou por uma rede. Teste ficheiros representativos dos seus próprios parceiros comerciais antes de entrar em produção.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Pré-visualização de uma fatura Finvoice no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura finlandesa Finvoice</p></figcaption></figure>

## Relacionado

* [Finlândia](finland.md)
* [Documentos eletrónicos suportados](./)
