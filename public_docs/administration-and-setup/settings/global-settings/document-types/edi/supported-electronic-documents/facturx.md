---
description: Suporte a documentos eletrônicos FACTURX no DocBits
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Antes de confiar neste formato.** O marcador XML 1p0 e Factur-X XMP Version 1.0 não identificam uma edição da publicação. Mantenha a designação genérica quando a edição for desconhecida. Visão geral do país: [França](france.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | França / Alemanha |
| **Tipos de documento** | Fatura, nota de crédito |
| **Formato** | CII (PDF/A-3 incorporado) |
| **Padrão** | Factur-X |
| **Baseado em** | EN 16931 |

O Factur-X é o formato híbrido francês de e-fatura, equivalente ao ZUGFeRD alemão: um ficheiro PDF/A-3 com os dados da fatura incorporados como XML CII. Um Guideline ID CII harmonizado pode identificar uma família e um perfil, embora várias edições partilhem o mesmo marcador 1p0. Factur-X XMP Version 1.0 é um marcador de esquema, não uma edição da publicação como 1.08 ou 1.09. O XMP do ZUGFeRD pode declarar a sua versão. Se não existirem metadados fiáveis, mantenha o resultado da família genérica e confirme o ficheiro original com o remetente.

## Versões

| Versão | O que é |
| --- | --- |
| Factur-X (genérico) | Utilize quando a edição não puder ser identificada a partir do ficheiro. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Edições equivalentes, publicadas em 2020. A primeira versão publicada em conjunto, que estabeleceu a interoperabilidade entre os ecossistemas de e-faturação francês e alemão. Perfis: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Edições equivalentes, publicadas em novembro de 2024. Correções e atualizações das regras de negócio, validação Schematron melhorada e alinhamento com a especificação CII D22B. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Edições equivalentes. Tem uma página própria com a lista de perfis e notas de teste. |

## Onde encontrar

Abra **Definições → Processamento de documentos → Tipos de documento**, selecione o tipo de documento e abra **E-Doc**. Aí vê os três passos que o DocBits executa para este formato (Transformation, Extraction paths, Preview). Consulte [Documentos eletrónicos e configuração EDI](../README.md).

## O que o DocBits oferece

| Componente | Status |
| --- | --- |
| Visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

Estes são os passos que o DocBits disponibiliza para este formato. Não certificam uma assinatura digital nem a aceitação por uma autoridade fiscal ou por uma rede. Teste ficheiros representativos dos seus próprios parceiros comerciais antes de entrar em produção.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Visualização de fatura Factur-X no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Factur-X da França</p></figcaption></figure>

## Relacionado

* [França](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [Configuração do ZUGFeRD](../zugferd/)
* [Documentos eletrónicos suportados](./)
