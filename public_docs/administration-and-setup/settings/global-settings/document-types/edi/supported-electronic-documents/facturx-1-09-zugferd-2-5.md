---
description: Suporte a documentos eletrônicos FACTURX 1.09 - ZUGFERD 2.5 no DocBits
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**Antes de confiar neste formato.** O marcador XML 1p0 e Factur-X XMP Version 1.0 não identificam uma edição da publicação. Mantenha a designação genérica quando a edição for desconhecida. Visão geral do país: [França](france.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | França / Alemanha |
| **Tipos de documento** | Fatura, nota de crédito (verificar o mapeamento efetivo) |
| **Formato** | CII (PDF/A-3 incorporado) |
| **Padrão** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **Baseado em** | EN 16931 |

ZUGFeRD 2.5 e Factur-X 1.09 são edições equivalentes. O formato híbrido incorpora XML CII D22B num PDF/A-3; UBL não é a sua sintaxe XML. Consulte a [referência da edição FeRD](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english).

A norma define os perfis MINIMUM, BASIC WL, BASIC, EN16931 e EXTENDED. Um nome de perfil no catálogo não comprova a deteção automática nem a cobertura completa dos campos. MINIMUM e BASIC WL podem omitir informações de linhas necessárias à sua integração.

Existe uma [edição posterior, Factur-X 1.09.2 / ZUGFeRD 2.5.2](https://fnfe-mpe.org/factur-x/factur-x_en/), que tem de ser identificada separadamente; um identificador de família como `1p0`, por si só, não basta.

## Onde encontrar

Abra **Definições → Processamento de documentos → Tipos de documento**, selecione o tipo de documento e abra **E-Doc**. Aí vê os três passos que o DocBits executa para este formato (Transformation, Extraction paths, Preview). Consulte [Documentos eletrónicos e configuração EDI](../README.md).

## O que o DocBits oferece

O DocBits tem uma configuração para `FACTURX 1.09 - ZUGFERD 2.5` para faturas:

| Componente | Configuração |
| --- | --- |
| Pré-visualização | `PREVIEW` (XSLT) |
| Extração de campos | `EXTRACTION_PATHS` (JSON) |
| Transformação | `TRANSFORMATION` (XSLT) |

Estas entradas confirmam a configuração disponível, não o processamento bem-sucedido de cada ficheiro ou perfil. Verifique a origem Default ou Custom efetiva e a versão ativa na sua organização. A retrocompatibilidade da norma não garante resultados de extração ou transformação inalterados. Teste separadamente faturas e notas de crédito representativas, os campos obrigatórios e a exportação para o ERP; a validação legal e os requisitos da rede de transmissão exigem a sua própria aceitação.

## Relacionado

* [ZUGFeRD 2.5](zugferd-2-5.md)
* [Configuração do ZUGFeRD](../zugferd/configuration.md)
* [Mapeamento de campos do ZUGFeRD](../zugferd/README.md)
* [Documentos eletrónicos suportados](./)
