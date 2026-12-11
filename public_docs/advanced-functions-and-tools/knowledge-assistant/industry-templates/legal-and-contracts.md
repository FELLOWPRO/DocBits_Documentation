# Company Brain para jurídico e contratos

Que contratos tem uma parte, quando terminam e o que diz a cláusula 7? A resposta vem com o local no contrato, e o departamento de contratos verifica-o aí.

{% hint style="info" %}
Os exemplos desta página utilizam **dados de demonstração inventados**: dez contratos fictícios. Os nomes das empresas, os números de contratos e as datas são inventados.
{% endhint %}

## O que o modelo oferece

Um administrador ativa o modelo em **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Consulte [Administração](../administration.md). O cartão passa então a indicar «On · 3 agents · 3 knowledge bases».

**Bases de conhecimento** (carrega os seus documentos nelas):

* Contracts and amendments (alemão: Verträge und Nachträge): contratos assinados ou aprovados. Carregue apenas versões finais, sem rascunhos. Esta base de conhecimento constrói o grafo de conhecimento com as partes do contrato, o prazo e o período de pré-aviso.
* Notices and correspondence (alemão: Kündigungen und Schriftverkehr): denúncias, lembretes e cartas sobre contratos. Indique o número do contrato, a data e o remetente no nome do ficheiro ou na primeira linha.
* Contract templates and policies (alemão: Vertragsmuster und Richtlinien): modelos, módulos de cláusulas e diretrizes internas, com número de versão. Um modelo só se aplica onde um contrato remete para ele.

**Agentes** (escolhe um no Chat):

* Contract parties (alemão: Vertragsparteien-Auskunft): quem é parte em que contrato e que contratos tem uma parte. Usa o grafo de conhecimento e mostra a fonte.
* Clause lookup (alemão: Klausel-Auskunft): encontra cláusulas em contratos e modelos e cita-as textualmente com a secção e o documento. O contrato prevalece sobre o modelo. Não dá interpretações.
* Contract deadline watch (alemão: Fristenwächter Verträge): indica o fim do prazo e o período de pré-aviso apenas a partir do contrato. Todas as segundas-feiras às 07:00 lista os contratos que terminam nos próximos 90 dias e assinala os contratos que a correspondência já denunciou. A automação é criada em **Em pausa**. Consulte [Automações](../automations.md).

Os nomes e as descrições são criados no idioma da pessoa que ativa o modelo.

## Ative primeiro o grafo de conhecimento

A base de conhecimento **Contracts and amendments** constrói um grafo de conhecimento. Para isso, um administrador tem de ativar a função **Knowledge graph** em **Company Brain** → **Settings** → **Organisation** → **Functions**. Consulte [Grafo de conhecimento](../knowledge-graph.md).

* O grafo é construído apenas a partir de documentos lidos depois de a função estar ativada. Carregue de novo os contratos que já estão no DocBits.
* Sem a função, o agente **Contract parties** não tem grafo a consultar. Ative a função antes de carregar os contratos.
* As datas são guardadas como ano-mês-dia, para que os prazos possam ser ordenados e filtrados.
* Um contrato sem data de fim não tem entrada «termina em» no grafo.

## Exemplos de perguntas do conjunto de demonstração

O modelo traz dez contratos fictícios (arrendamento, manutenção, fornecimento-quadro, licença de software, prestação de serviços, locação financeira, confidencialidade, seguro, cooperação e consultoria) e um ficheiro com os resultados esperados.

| Pergunta | Resposta esperada |
| --- | --- |
| Que contratos terminam em 2027? (Contract deadline watch) | Cinco dos dez: os contratos de arrendamento, manutenção, licença de software, seguro e cooperação. |
| Em que contratos é a Feldmark Getränke KG parte? (Contract parties) | Cinco contratos: arrendamento, manutenção, fornecimento-quadro, locação financeira e seguro. |
| Quem são as partes do contrato de cooperação KV-2026-019? (Contract parties) | Três: Nordlicht Lagerhaus GmbH, Rollgut Leasing AG e Spedition Wiesengrund GmbH. |
| Quando termina o contrato de consultoria BV-2026-061? (Contract deadline watch) | Sem termo. Não há data de fim nos documentos. |

As respostas são os valores escritos nos documentos de teste. Ainda não foi concluído um teste de aceitação completo destas perguntas.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## O que fica consigo

* **Verificação:** cada resposta indica a sua fonte. Abra-a e leia a cláusula antes de agir. Se algo não constar dos seus documentos, o agente diz «não consta dos documentos».
* **Controlo:** o modelo está desativado até o seu administrador o ativar. Ao desativá-lo, os agentes são removidos; os seus documentos e bases de conhecimento mantêm-se.
* **Separação:** os documentos e as respostas estão separados por organização.
* **Decisão:** os agentes consultam e comparam. **Não prestam aconselhamento jurídico**. A última data possível de denúncia não é calculada: os agentes indicam o fim do prazo e o período de pré-aviso a partir do contrato e remetem para as condições contratuais. Quem decide é o departamento jurídico.
* **Lista de prazos:** a lista semanal é uma pré-seleção automática, não uma lista completa de prazos.

## Não testado com o conjunto de demonstração

Só um projeto-piloto com os seus próprios documentos pode mostrar como o modelo funciona com os seus contratos, por exemplo contratos longos, digitalizações, escrita manual ou adendas com formulações pouco habituais. Consulte [O que pode e não pode fazer](../what-it-can-and-cannot-do.md).
