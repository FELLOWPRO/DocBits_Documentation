# Company Brain para transporte, alfândega e peças de aviação

A transportadora pergunta quando é que alguém notou os danos. Peça a observação registada na expedição CMR-2602-1062. Abra a guia de remessa e encontra «pallet tipped». O registo documenta os danos. A responsabilidade continua em aberto.

[Do chat à lista de verificação semanal com RAG, wiki, grafo e um agente personalizado – vídeo e três ficheiros de exercícios](../README.md)

## Duas palavras sobre uma guia de remessa

**O que comprova a observação na guia de transporte?**

No vídeo aparece a indicação «Palete tombada». Antes de responder ao transportador, confirme o texto original na guia de transporte. A observação, por si só, não permite determinar responsabilidades.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/51c00be561f4/pt.mp4" %}

[Ver com legendas em português](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/dc279e8de8417503/index.html?v=company-brain-transport) · [Descarregar o vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/51c00be561f4/pt.mp4)

[Criar uma base de conhecimento](../set-up-a-knowledge-base.md) · [Configurar um agente](../agents.md) · [Todos os nove vídeos setoriais](README.md)

## Mais exemplos dos documentos de demonstração

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demonstração com dados inventados · Inglês · 1:32 min · Full HD_

[Vídeo em inglês com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Descarregar o vídeo em inglês](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
Os exemplos desta página utilizam **dados de demonstração inventados**: 30 documentos fictícios para este setor. Os nomes das empresas, os números de documentos e os valores são inventados.
{% endhint %}

## O que o modelo oferece

Um administrador ativa o modelo deste setor em **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Consulte [Tarefas e onde encontrá-las](../tasks-and-where-to-find-them.md#ativar-um-modelo-setorial-administrador). O cartão passa então a indicar «On · 3 agents · 3 knowledge bases».

**Bases de conhecimento** (carrega os seus documentos nelas):

* Freight contracts and damage claims (alemão: Frachtverträge und Schadensfälle)
* Customs and dangerous goods (alemão: Zoll und Gefahrgut)
* Aviation: parts and releases (alemão: Luftfahrt: Teile und Freigaben)

**Agentes** (escolhe um no Chat):

* Freight damage assistant CMR (alemão: Frachtschaden-Assistent CMR)
* Evidence watch (alemão: Nachweis-Wächter)
* Parts provenance checker (alemão: Teile-Herkunftsprüfer)

Os nomes e as descrições vêm com o modelo. São criados no idioma da pessoa que o ativa; aqui, o nome alemão aparece entre parênteses. Os mesmos nomes aparecem em **Knowledge Base** e na seleção de agentes no Chat.

## Exemplos de perguntas do conjunto de demonstração

| Pergunta | Resposta |
| --- | --- |
| Que matrícula do veículo e que nota de dano estão registadas para a expedição CMR-2602-1062? | Matrícula XX-NR 4471, nota de dano «pallet tipped» (palete tombada), com a guia de remessa como fonte. |
| Existem declarações contraditórias sobre a massa bruta da declaração aduaneira ZA-2609-9833? | Sim: 17 478 kg no original e 8 194 kg na cópia. O assistente indica ambos os ficheiros e diz que se contradizem. |
| O certificado de libertação PN-2607-5726 ainda é válido hoje (23 de novembro de 2026)? | O documento indica válido até 8 de junho de 2025. O assistente indica a data, assinala o conflito com o estado e deixa a decisão consigo. |

Pode perguntar em alemão, inglês ou francês. Nos nossos testes, a resposta seguiu o idioma da pergunta, independentemente do idioma do documento.

## O que fica consigo

* **Verificação:** cada resposta indica a sua fonte. Abra-a e leia a passagem antes de agir. Se algo não constar dos seus documentos, o assistente diz «não consta dos documentos».
* **Controlo:** o modelo está desativado até o seu administrador o ativar. Ao desativá-lo, os assistentes são removidos; os seus documentos mantêm-se.
* **Separação:** os documentos e as respostas estão separados por organização.
* **Decisão:** o assistente consulta e compara. Aprovar, pagar e avaliar continuam a cargo dos seus especialistas. Não presta aconselhamento jurídico.

## Não testado com o conjunto de demonstração

A redação de uma carta de reclamação por danos e a comparação entre encomenda, guia de remessa e certificado de libertação de peças não foram testadas com o conjunto de demonstração. O assistente não presta aconselhamento jurídico, não assume responsabilidade e não liberta nenhuma peça.

Só um projeto-piloto com os seus próprios documentos pode mostrar como o assistente funciona com os seus documentos, por exemplo contratos longos, escrita manual, carimbos ou cópias de fraca qualidade. Consulte [O que pode e não pode fazer](../what-it-can-and-cannot-do.md).
