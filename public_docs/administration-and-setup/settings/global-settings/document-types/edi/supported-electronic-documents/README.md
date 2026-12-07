---
description: "Identifique a família eDocs, a sintaxe, a versão e o perfil configurados antes de testar o processamento de documentos."
---

# Formatos, versões e guias por país para eDocs

As faturas eletrónicas chegam em muitos formatos. Esta página e os guias por país ajudam a verificar se o DocBits tem uma configuração para o formato que recebe, que versões estão disponíveis e onde as encontrar nas definições. Comece pelo documento de origem e pelo guia do país correspondente. O nome de um país, por si só, não identifica um formato de ficheiro.

{% hint style="info" %}
Os guias descrevem as regras e os componentes de configuração disponíveis; não certificam todos os ficheiros, requisitos legais ou implementações em produção. A sua organização pode sobrepor-se às predefinições.
{% endhint %}

## Interpretar corretamente a matriz de suporte

Um formato tem quatro propriedades independentes. Exemplos:

* **Família:** o formato de documento eletrónico, por exemplo XRechnung, Factur-X, KSeF ou CFDI.
* **Sintaxe:** o conteúdo efetivo, por exemplo XML CII, XML UBL ou um PDF com XML incorporado. Um PDF digitalizado, uma exportação JSON ou uma imagem de código QR não equivalem a um conteúdo XML.
* **Versão:** a edição da publicação ou do esquema declarada, por exemplo 3.0.2 para XRechnung. Uma designação genérica de família não comprova o suporte de todas as versões.
* **Perfil:** um subconjunto de requisitos de negócio ou de dados, por exemplo BASIC, EN16931, EXTENDED ou autofaturação. Um perfil não é uma versão da publicação.

Cada formato dos guias por país é apresentado com os seus **componentes**. Cada componente é uma etapa de configuração distinta:

| Componente | O que faz |
| --- | --- |
| Reconhecimento | O DocBits identifica o ficheiro como este formato e documento de negócio. |
| Transformação | Converte o XML de origem numa árvore XML estruturada. |
| Pré-visualização | Define a vista legível do documento. |
| Caminhos de extração | Preenche os campos e as colunas de tabela do DocBits a partir do XML transformado. |

Um perfil configurado não tem necessariamente uma regra de reconhecimento própria. O tipo de documento indicado num guia por país é o tipo sob o qual a configuração é procurada; uma Transformação pode, ainda assim, classificar uma nota de crédito através de um mapeamento de fatura, por isso teste uma nota de crédito e verifique o tipo armazenado. Apresentar ou extrair dados de um ficheiro também não verifica, por si só, todas as regras legais, assinaturas, aprovações fiscais ou entregas através da rede.

## Notas importantes

* As entradas do catálogo descrevem a configuração disponível. Verifique as regras efetivas na sua organização e teste ficheiros de origem representativos antes de confiar num formato.
* O processamento de ficheiros, a validação legal e a transmissão através da rede exigem verificações distintas.
* O **Chorus Pro** é uma plataforma de transmissão. Processar XML Factur-X ou Peppol não estabelece ligação ao Chorus Pro nem aprovação fiscal. Confirme separadamente o conector, o ambiente e o processo de transmissão necessários.
* Para um requisito adicional, conserve uma amostra original e identifique o seu formato, sintaxe, versão, perfil e tipo de documento de negócio. Compare-a com o guia do país e teste depois a extração e a exportação necessárias na sua organização.
* Referências de versões: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Guias por país

A tabela liga ao guia de cada país ou região e a um guia internacional. Cada guia lista as designações exatas dos formatos tal como aparecem no DocBits, os tipos de documento e os componentes disponíveis.

| País / região | Famílias e âmbito das versões |
| --- | --- |
| [Áustria](austria.md) | ebInterface 4.3, 5.0, 6.0 e 6.1 têm entradas distintas. |
| [Dinamarca](denmark.md) | OIOUBL 2.1 é a entrada dinamarquesa identificada. |
| [Finlândia](finland.md) | Finvoice 1.3, 2.0, 2.01 e 3.0 têm entradas distintas. TEAPPSXML é outra família. |
| [França](france.md) | Factur-X tem entradas genéricas e específicas de cada edição, incluindo 1.0.05, 1.08 e 1.09. VRBL FR CIUS 1.0 é uma entrada distinta. |
| [Alemanha](germany.md) | XRechnung tem treze designações de versão, de 1.0 a 3.0.2, cada uma em CII e UBL. ZUGFeRD inclui perfis antigos e entradas 2.5 em CII e UBL. |
| [Itália](italy.md) | FatturaPA é a família italiana configurada. |
| [Países Baixos](netherlands.md) | SI-UBL 2.0 tem uma entrada dedicada. |
| [Noruega](norway.md) | EHF Invoice 3.0 está listado juntamente com EHF Order, Order Response e Despatch Advice. |
| [Polónia](poland.md) | KSeF tem entradas genéricas, FA2 e FA3. |
| [Eslovénia](slovenia.md) | e-SLOG 1.6 e 2.0 têm entradas distintas. |
| [Espanha](spain.md) | Facturae tem entradas genéricas, 3.2, 3.2.1 e 3.2.2. |
| [Suécia](sweden.md) | Svefaktura 1.0 é a entrada sueca identificada. |
| [Austrália](australia.md) | PINT A-NZ tem entradas de regras para faturas e notas de crédito partilhadas com a Nova Zelândia. |
| [Nova Zelândia](new-zealand.md) | PINT A-NZ tem entradas de regras para faturas e notas de crédito partilhadas com a Austrália. |
| [Índia](india.md) | India GST E-Invoice e GST CreditNote têm entradas distintas. |
| [Indonésia](indonesia.md) | Indonesia E-Faktur é a família configurada. |
| [China](china.md) | O catálogo inclui Fapiao, E-Fapiao, General VAT Invoice e Special VAT Invoice. |
| [Japão](japan.md) | JP PINT e JP PINT Self-Billing são entradas distintas. |
| [Coreia do Sul](korea.md) | Korea E-Tax Invoice e Korea NTS são famílias configuradas. |
| [Malásia](malaysia.md) | MyInvois tem entradas de regras para faturas e notas de crédito. |
| [Filipinas](philippines.md) | Philippines EIS é a família configurada. |
| [Singapura](singapore.md) | InvoiceNow tem entradas para faturas e notas de crédito; InvoiceNow SG é outra designação configurada. |
| [Taiwan](taiwan.md) | Taiwan eGUI é a família configurada. |
| [Tailândia](thailand.md) | Thailand E-Tax Invoice é a família configurada. |
| [Vietname](vietnam.md) | Vietnam E-Invoice é a família configurada. |
| [Argentina](argentina.md) | Argentina AFIP e Factura Electronica são designações configuradas. |
| [Brasil](brazil.md) | O Brasil tem entradas NF-e, NFC-e, CT-e, NFS-e e SPED NFS-e. NFS-e inclui as versões 1.00 e 2.00 a 2.04; SPED inclui 1.00.02 e 1.01. |
| [Chile](chile.md) | Chile DTE tem entradas para faturas, notas de crédito e guias de expedição. |
| [Colômbia](colombia.md) | Colombia Factura Electronica e Documento Soporte têm entradas distintas. |
| Costa Rica | Atualmente não está configurada nenhuma entrada de formato específica da Costa Rica. O processamento incorporado atual não está confirmado: peça ao suporte que verifique o mapeamento implementado e teste um ficheiro de origem representativo antes da implementação. |
| [Equador](ecuador.md) | Ecuador SRI tem entradas genéricas, 1.0.0, 1.1.0, 2.0.0 e 2.1.0. A retenção na fonte é um tipo de documento distinto. |
| [México](mexico.md) | Mexico CFDI 3.3 e 4.0 têm entradas distintas. |
| [Paraguai](paraguay.md) | Paraguay DTE, SIFEN e SIFEN 150 são designações configuradas. |
| [Peru](peru.md) | Peru CPE tem entradas genéricas, UBL 2.0 e UBL 2.1. Factura Electronica é outra designação. |
| [Uruguai](uruguay.md) | Uruguay CFE tem entradas genéricas, 24 e 25. E-Factura e E-Nota Credito também estão listadas. |
| [Cazaquistão](kazakhstan.md) | Kazakhstan ESF é a família configurada. |
| [Arábia Saudita](saudi-arabia.md) | ZATCA Fatoorah, Reporting, Simplified e Tax Invoice têm entradas distintas. |
| [Turquia](turkey.md) | Turkey E-Fatura e E-Arsiv são famílias configuradas distintas. |
| [Emirados Árabes Unidos](united-arab-emirates.md) | UAE VAT Invoice é a designação configurada. |
| [Internacional](international.md) | As entradas internacionais incluem Peppol BIS 3.0, UBL 2.1, CII puro, EDI, INVOIC02, cXML, OCI, BOD e SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: não inventar uma versão da publicação

Um Guideline ID CII harmonizado pode identificar uma família e um perfil, embora várias edições partilhem o mesmo marcador 1p0. Factur-X XMP Version 1.0 é um marcador de esquema, não uma edição da publicação como 1.08 ou 1.09. O XMP do ZUGFeRD pode declarar a sua versão. Se não existirem metadados fiáveis, mantenha o resultado da família genérica e confirme o ficheiro original com o remetente.

MINIMUM e BASIC WL podem omitir informações de linhas de detalhe necessárias nas etapas seguintes. BASIC, EN16931/COMFORT e EXTENDED oferecem diferentes coberturas de dados. Um perfil mais abrangente pode incluir campos que o seu mapeamento de extração não utiliza. Verifique os campos obrigatórios com exemplos reais.

## Ler a matriz de componentes nas páginas por país

Cada guia por país lista as designações exatas dos formatos, o tipo de documento a que se aplicam e os componentes de configuração existentes:

* **C** = classificação (reconhece o ficheiro como este formato), **T** = Transformação, **P** = Pré-visualização, **E** = Caminhos de extração.
* Um travessão significa que a verificação não comunicou um componente dedicado para este formato e tipo de documento exatos. Não exclui um mapeamento partilhado ou de recurso. Verifique o mapeamento efetivo com um ficheiro representativo antes de confiar nele.
* O tipo de documento é a chave de procura da regra (por exemplo `INVOICE` ou `CREDIT_NOTE`). Não garante o tipo de fatura finalmente armazenado: uma transformação pode classificar uma nota de crédito através de um mapeamento `INVOICE`.

## Verificar um formato na sua organização

1. Conserve o XML original ou o PDF com o XML incorporado. Consulte o espaço de nomes, o esquema ou o identificador de personalização e a versão ou o perfil declarados.
2. Abra **Definições → Processamento de documentos → Tipos de documentos**, selecione o documento de negócio aplicável (por exemplo **Fatura**) e abra **E-Doc**. Procure o formato de documento eletrónico exato indicado no guia.
3. Verifique a origem efetiva, Default ou Custom, e a respetiva versão de configuração ativa. Examine Transformação, Pré-visualização e Caminhos de extração. Guardar um rascunho não o ativa.
4. Teste ficheiros de origem representativos de cada sintaxe, versão e documento de negócio de que necessita. Verifique os campos principais, os montantes, os impostos, a classificação como fatura ou nota de crédito e a exportação para o ERP.
5. Confirme separadamente a política de validação e a transmissão. Preserve os mapeamentos personalizados e verifique as aprovações e o histórico de exportação antes de reiniciar documentos existentes.

Para notas de crédito que aparecem como faturas e para a ativação segura de uma alteração, consulte as [Verificações de aceitação](../credit-note-recognized-as-invoice.md).

Para rever ou alterar formatos com um assistente de IA, consulte [Configurar o DocBits com Claude ou Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Abrange a ligação, prompts copiáveis, pré-visualizações, alterações versionadas, verificações e reversão.
