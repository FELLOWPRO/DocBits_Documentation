# Modelos setoriais

**Podemos confirmar a reparação para sexta-feira?** A máquina está parada. A cópia da lista de peças indica um prazo de entrega de três dias, mas o original indica dezoito. Antes de marcar a intervenção, a equipa de compras precisa de esclarecer a diferença.

## Da primeira pergunta à verificação semanal

1. **Reúna os documentos.** [Crie uma base de conhecimento](../set-up-a-knowledge-base.md) para o projeto, dê-lhe um nome e escolha **Baseado em documentos** em **Advanced**. Adicione as duas listas de peças, os planos de manutenção e os relatórios de intervenção. Aguarde a conclusão do processamento.
2. **Compare as versões.** No [chat](../chat-with-sources.md), selecione a base e pergunte «Que prazos de entrega indicam as duas listas para a peça ET-2607-2048? Cite ambas as fontes.» A pesquisa encontra os excertos relevantes e o modelo usa-os para elaborar a resposta. É assim que funciona o **RAG**. Abra as fontes e confirme a referência, a data e a versão de cada lista.
3. **Identifique a máquina.** A **wiki** organiza a informação em páginas interligadas. O [grafo de conhecimento](../knowledge-graph.md) pode associar a peça da lista à máquina indicada no plano de manutenção. Ative esta função em separado e confirme a relação nos documentos originais.
4. **Repita a comparação.** Ligue um [agente personalizado](../agents.md) à base e dê-lhe a instrução «Compare os prazos por referência, cite as fontes e assinale os dados em falta.» Para verificar outra peça, selecione o agente no chat e indique a nova referência.
5. **Agende a verificação.** Quer saber todas as semanas quais os contratos de manutenção que estão prestes a terminar? Adicione os contratos à base. Teste a [automatização](../automations.md) em pausa com datas conhecidas. Consulte os resultados no histórico antes de ativar o agendamento.

[Experimente o Company Brain com três documentos de exemplo sobre os certificados de uma bomba](../README.md)

## Escolha um modelo e veja a demonstração

Um modelo setorial dá-lhe um ponto de partida: três bases de conhecimento e três agentes adequados às tarefas típicas do seu setor. Um administrador ativa-o com um clique em **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Depois carrega os seus documentos e começa a fazer perguntas. Consulte [Tarefas e onde encontrá-las](../tasks-and-where-to-find-them.md#ativar-um-modelo-setorial-administrador).

{% hint style="info" %}
Todos os exemplos nas páginas setoriais utilizam **dados de demonstração inventados**: 30 documentos fictícios, curtos e limpos, por setor. As empresas, os números de documentos, os montantes e os valores são inventados. Cada página indica também o que não testámos.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-pt.png" alt="Secção Modelos da indústria com nove cartões de modelos, cada um com três agentes e três bases de conhecimento"><figcaption><p>Os nove modelos setoriais em Company Brain, Settings, Organisation.</p></figcaption></figure>

| Setor | Documentos típicos | Vídeo em português |
| --- | --- | --- |
| [Construção, edifícios e energia](construction.md) | Contratos de construção, trabalhos adicionais, diários de obra, certificados energéticos | [Que penalização se aplica por dia útil?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-construction) |
| [Comércio e grosso](trade.md) | Contratos de fornecimento, fichas de artigos, reclamações, certificados de fornecedores | [Como podem faltar 390 unidades em dez caixas?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-trade) |
| [Alimentação e bebidas](food.md) | Certificados de fornecedores, especificações, registos de PCC, receção de mercadorias | [Que nota de auditoria conta, 97,5% ou 78,6%?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-food) |
| [Transporte, alfândega e peças de aviação](transport.md) | Guias de remessa, declarações aduaneiras, certificados de libertação | [O que prova a observação na guia de transporte?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-transport) |
| [Engenharia mecânica e de instalações](mechanical-engineering.md) | Planos de manutenção, listas de peças sobresselentes, acordos com fornecedores | [A peça chega em três ou dezoito dias?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-mechanical-engineering) |
| [Material elétrico e bens industriais](electrical.md) | Certificados de ensaio, condições de garantia, relatórios de assistência | [Porquê duas medições para a mesma corrida de fundição?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-electrical) |
| [Jurídico e contratos](legal-and-contracts.md) | Contratos e adendas, denúncias, modelos de contrato, diretrizes | [Quando deve a data final ficar em branco?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-legal-and-contracts) |
| [Químicos](chemicals.md) | Fichas de dados de segurança, certificados de lote, relatórios de inspeção, especificações | [Quase 50% mais água no mesmo lote?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-chemicals) |
| [Ciências da vida](life-sciences.md) | Relatórios de auditoria, acordos de qualidade, excertos de diretrizes, documentos de fornecedores | [O relatório continua válido?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/2fa3310119e63870/index.html?v=company-brain-life-sciences) |

## O que todos os modelos têm em comum

* **Desativado até o ativar.** Apenas os administradores veem o separador **Organisation** com **Industry templates**. Ao desativar um modelo, os assistentes são removidos; as bases de conhecimento e os documentos mantêm-se, e voltar a ativá-lo não cria duplicados.
* **Respostas com provas.** Cada resposta indica o seu documento e a pré-visualização mostra a passagem. Se faltar informação, a resposta é «não consta dos documentos».
* **Os seus próprios documentos.** Os modelos vêm com bases de conhecimento vazias. Nada é preenchido por si.
* **Resumo semanal.** Um assistente por modelo pode compilar o que está prestes a caducar. Está desativado por predefinição e entrega o resultado no histórico do assistente, não por e-mail. Consulte [Tarefas e onde encontrá-las](../tasks-and-where-to-find-them.md#resumo-semanal-automations).

## Planear um projeto-piloto

Para saber como um modelo funciona para si, carregue 30 a 50 dos seus próprios documentos para um processo em que um registo em falta ou errado custa dinheiro, um prazo ou uma auditoria. Faça dez perguntas cujas respostas conhece e duas sobre informação que não existe. Depois compare quanto tempo demora a obter uma resposta com provas e quantas respostas confirma depois de abrir a fonte.
