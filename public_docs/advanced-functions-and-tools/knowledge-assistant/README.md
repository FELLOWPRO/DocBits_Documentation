# Knowledge Assistant

O Knowledge Assistant responde a perguntas com base **nos seus próprios documentos**, dentro do cliente DocBits. Cada resposta indica o documento de origem e um clique abre esse documento ao lado da resposta, no local onde a informação foi encontrada. Não tem de confiar cegamente na resposta: abra a fonte e verifique-a.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demonstração com dados inventados · Inglês · 1:23 min · Full HD_

[Vídeo em inglês com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Descarregar o vídeo em inglês](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pt.mp4" %}

_Company Brain: do conhecimento partilhado à automatização com agentes · Português · 2:17 min_

[Descarregar o vídeo Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pt.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-pt.png" alt="Resposta portuguesa no chat com a fonte aberta à direita e a indicação Encontrado na página 1"><figcaption><p>Uma resposta com a respetiva fonte: o documento abre-se ao lado do chat.</p></figcaption></figure>

{% hint style="info" %}
Todos os exemplos nesta secção utilizam **dados de demonstração inventados**: empresas fictícias, números de documentos, montantes e valores. Servem apenas para mostrar como o assistente funciona. Não são dados de clientes nem uma promessa de resultados com os seus documentos.
{% endhint %}

## O que pode fazer

* **Fazer perguntas em frases completas.** Por exemplo: «Que prazo de pagamento e que período de pré-aviso se aplicam ao contrato de fornecimento LV-2607-9239?» Recebe o valor e o documento do qual foi lido.
* **Trabalhar com a versão válida.** Se um documento existir em duas versões, o assistente fornece o valor da mais recente e indica qual a versão substituída. Se dois documentos se contradisserem, apresenta ambos os valores com as respetivas fontes em vez de escolher um.
* **Receber «não está nos documentos» em vez de um número inventado.** Se a informação não estiver nos documentos carregados, o assistente indica-o. É uma resposta útil: o documento está em falta.
* **Ler digitalizações e fotografias de documentos.** Os PDF digitalizados são lidos por reconhecimento de texto e podem depois ser pesquisados e consultados.
* **Perguntar no seu idioma.** Nos nossos testes, a resposta seguiu o idioma da pergunta (testado em alemão, inglês e francês), mesmo quando o documento estava escrito noutro idioma.
* **Começar com um modelo setorial.** Um administrador ativa um modelo para oito setores e obtém bases de conhecimento e assistentes prontos a usar. Consulte [Modelos setoriais](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates).

## Como funciona em quatro passos

1. **Um administrador ativa o Knowledge Assistant** para a sua organização e, se pretendido, um modelo setorial. Consulte [Tarefas e onde encontrá-las](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them#switch-on-the-knowledge-assistant-administrator).
2. **Carrega documentos** numa base de conhecimento (PDF, PDF digitalizados, Word, Excel, Markdown, texto, fotografias).
3. **Faz uma pergunta no chat** e escolhe um agente. Consulte [Escolher o agente certo](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent).
4. **Abre a fonte** por baixo da resposta e confirma o valor no documento.

## O que não é

O Knowledge Assistant é uma **ferramenta de investigação com fontes**. Não substitui a verificação do original nem decide por si.

* Não fornece **aconselhamento jurídico** nem toma decisões de aprovação, pagamento ou conformidade.
* Não é **um arquivo**. O seu arquivo ou sistema de gestão documental continua a ser o local dos originais.
* Não **substitui relatórios e dashboards do DocBits**. Totais, listas e filtros sobre muitos documentos («todas as faturas em aberto acima de 10 000 EUR») provêm do dashboard do DocBits e dos campos extraídos.
* Não é **um sistema validado**. Em áreas regulamentadas, por exemplo nas ciências da vida, utilize-o apenas como ferramenta de consulta.

Leia [O que pode e não pode fazer](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) antes de confiar nele para decisões importantes.

## Nesta secção

| Página | Para que serve |
| --- | --- |
| [Tarefas e onde encontrá-las](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them) | Saber onde clicar para cada tarefa: configurar, carregar, perguntar, verificar fontes e gerir bases de conhecimento |
| [Escolher o agente certo](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent) | Compreender os agentes integrados e escolher o mais adequado para a sua pergunta |
| [Rever os tipos de ligação](review-connection-types.md) | Aprovar, alterar ou rejeitar os tipos de ligação que o assistente propõe para o grafo de conhecimento e anular cada decisão |
| [Escolher de onde vem uma ligação](set-connection-source.md) | Permitir um tipo de ligação ou um tipo de elemento apenas a partir de determinadas fontes, por exemplo encomendas só da tabela |
| [Pedir no chat a explicação de diferenças nas unidades de medida](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile) | Perguntar por que motivo a quantidade, unidade ou preço de uma fatura difere da encomenda, receção e conhecimento de embarque, e ler a resposta |
| [Pedir no chat a explicação dos tempos de processamento de faturas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times) | Perguntar por que motivo uma fatura foi paga com atraso e ler a resposta com os dias por etapa |
| [Configurar os tempos de processamento de faturas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times-setup) | Administradores: ativar a função por organização e verificá-la |
| [Configurar a reconciliação de unidades de medida](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile-setup) | Administradores: ativar a função por organização e verificar os dados mestres e as tolerâncias |
| [Resolução de problemas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/troubleshooting) | Procurar um sintoma e a ação que ajuda a resolvê-lo |
| [O que pode e não pode fazer](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) | Compreender os limites e o que foi testado |
| [Modelos, limites e glossário](models-limits-glossary.md) | Ver que tipos de modelos são usados, onde fica guardado o grafo de conhecimento, os seus limites e os termos usados |
| [Utilizar a pesquisa web no assistente](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-use) | Utilizadores: fazer perguntas que exijam informação pública, ler as fontes e conhecer os limites |
| [Ativar e controlar a pesquisa web](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-admin) | Administradores: ativar a pesquisa web opcional, definir a confirmação e compreender a proteção de dados e os limites |
| [Modelos setoriais](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates) | Ver o que o modelo do seu setor oferece, com exemplos de perguntas |

{% hint style="warning" %}
Os documentos de demonstração utilizados nos nossos testes são curtos e limpos. Apenas um projeto-piloto com os seus próprios documentos poderá mostrar como o assistente funciona, por exemplo com contratos longos, escrita manual ou cópias de fraca qualidade.
{% endhint %}
