# O que é a base de conhecimento do DocBits?

A **base de conhecimento do DocBits** é a sua própria biblioteca no Knowledge Assistant. Coloca lá os documentos e o assistente responde às perguntas exatamente a partir desses documentos. Cada resposta indica o documento de origem e um clique abre esse documento ao lado da resposta, no local onde a informação foi encontrada.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-pt.png" alt="Resumo em três colunas: adicionar documentos, fazer perguntas, verificar a fonte. Cada coluna mostra três passos."><figcaption><p>A base de conhecimento em três passos: os documentos entram, pergunta em linguagem simples e cada resposta mostra a sua fonte.</p></figcaption></figure>

## Em resumo

* **O que é:** uma coleção dos seus próprios documentos em que o assistente pode pesquisar. Pode criar várias bases de conhecimento, por exemplo uma por tema ou departamento.
* **Para que serve:** encontrar informações em contratos, diretrizes, guias de remessa e outros documentos fazendo uma pergunta em vez de procurar entre ficheiros.
* **Como funciona:** o DocBits lê cada documento, torna-o consultável e responde indicando o documento como fonte.
* **O que não é:** um arquivo, uma ferramenta de relatórios nem um decisor (ver abaixo).

## O que pode colocar

* **Ficheiros:** PDF, PDF digitalizado, Word, Excel, Markdown, texto e fotos. O ecrã indica um máximo de 50 MB por ficheiro.
* **Pastas inteiras:** a estrutura de pastas é mantida.
* **Texto escrito por si:** com **Online Edit** escreve um documento Markdown diretamente na base de conhecimento.
* **Documentos que o DocBits já tem,** por exemplo faturas: use **From DocBits** em vez de os carregar de novo.

{% hint style="warning" %}
Todas as pessoas que podem abrir uma base de conhecimento podem ler o conteúdo dos documentos que adicionar, mesmo que não os possam abrir no DocBits. Adicione apenas documentos que todos os leitores da base de conhecimento possam ver.
{% endhint %}

## O que acontece a um documento

1. O DocBits **lê-o**. Os PDF digitalizados são lidos por reconhecimento de texto.
2. O texto é **dividido em secções**. Pode ver as secções e corrigi-las (**View Chunks**).
3. O documento passa a ser **consultável**. A coluna de estado mostra Completed, Failed ou May be stuck.

Organiza os documentos com pastas e etiquetas e pode adicionar até 20 campos próprios por documento.

## Como se utiliza

1. Abra o **Knowledge Assistant** → **Chat**, escolha um agente e faça a sua pergunta com as suas próprias palavras.
2. Leia a resposta e clique na referência da fonte por baixo. O documento abre ao lado da resposta, no local onde a informação foi encontrada.
3. Se a informação não estiver nos seus documentos, o assistente diz isso («não está nos documentos») em vez de inventar um valor.

A resposta segue o idioma da sua pergunta, mesmo quando o documento está escrito noutro idioma.

## O que não é

* **Não é um arquivo.** O seu arquivo ou sistema de gestão documental continua a ser o local dos originais.
* **Não substitui os relatórios e os painéis** do DocBits. Os totais, as listas e os filtros sobre muitos documentos vêm do painel do DocBits e dos campos extraídos.
* **Não presta aconselhamento jurídico** nem toma decisões de aprovação, pagamento ou conformidade.
* **Não é um sistema validado.** Abra a fonte e verifique o valor antes de decidir.

## Contexto técnico

Tecnicamente, a base de conhecimento funciona com Retrieval-Augmented Generation (RAG): os documentos são divididos em secções e indexados; para cada pergunta, as secções mais adequadas são procuradas e entregues ao modelo de linguagem como base da resposta.

## Próximos passos

[Knowledge Assistant](README.md)
