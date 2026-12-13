# Company Brain para alimentação e bebidas

Antes de uma auditoria, verifica de forma direcionada valores e versões de documentos, com os documentos originais ao lado: por exemplo um certificado de fornecedor, uma especificação ou um registo de PCC, depois de estes documentos estarem na sua base de conhecimento.

*Idioma do vídeo · inglês*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.mp4" %}

_Demonstração com dados inventados · Inglês · 1:55 min · Full HD_

[Vídeo em inglês com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.html) · [Descarregar o vídeo em inglês](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.mp4)

{% hint style="info" %}
Os exemplos desta página utilizam **dados de demonstração inventados**: 30 documentos fictícios para este setor. Os nomes das empresas, os números de documentos e os valores são inventados.
{% endhint %}

## O que o modelo oferece

Um administrador ativa o modelo deste setor em **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Consulte [Tarefas e onde encontrá-las](../tasks-and-where-to-find-them.md#ativar-um-modelo-setorial-administrador). O cartão passa então a indicar «On · 3 agents · 3 knowledge bases».

**Bases de conhecimento** (carrega os seus documentos nelas):

* Suppliers and traceability (alemão: Lieferanten und Rückverfolgung)
* Specifications and labelling (alemão: Spezifikationen und Kennzeichnung)
* Quality system and HACCP (alemão: Qualitätssystem und HACCP)

**Agentes** (escolhe um no Chat):

* Recall and traceability assistant (alemão: Rückruf- und Rückverfolgungs-Assistent)
* Specification and allergen assistant (alemão: Spezifikations- und Allergen-Assistent)
* Weekly certificate and audit deadlines (alemão: Wöchentliche Zertifikats- und Auditfristen)

Os nomes e as descrições vêm com o modelo. São criados no idioma da pessoa que o ativa; aqui, o nome alemão aparece entre parênteses. Os mesmos nomes aparecem em **Knowledge Base** e na seleção de agentes no Chat.

## Exemplos de perguntas do conjunto de demonstração

| Pergunta | Resposta |
| --- | --- |
| Qual é o resultado de auditoria atualmente válido do certificado IFS-2606-4336? | 78,6 % segundo a versão 2. Substitui a versão 1 com 97,5 %. |
| Existem declarações contraditórias sobre o prazo de validade da especificação RS-2605-5290? | Sim: 269 dias no original e 464 dias na cópia. Ambos os ficheiros estão ligados. |
| Indique o limite crítico e os desvios do registo de PCC CCP-2610-4258. | 67 °C e 2 desvios, lidos de um registo digitalizado. |

Pode perguntar em alemão, inglês ou francês. Nos nossos testes, a resposta seguiu o idioma da pergunta, independentemente do idioma do documento.

## O que fica consigo

* **Verificação:** cada resposta indica a sua fonte. Abra-a e leia a passagem antes de agir. Se algo não constar dos seus documentos, o assistente diz «não consta dos documentos».
* **Controlo:** o modelo está desativado até o seu administrador o ativar. Ao desativá-lo, os assistentes são removidos; os seus documentos mantêm-se.
* **Separação:** os documentos e as respostas estão separados por organização.
* **Decisão:** o assistente consulta e compara. Aprovar, pagar e avaliar continuam a cargo dos seus especialistas. Não presta aconselhamento jurídico.

## Não testado com o conjunto de demonstração

O assistente não aprova rótulos, não decide sobre uma retirada de produtos e não bloqueia fornecedores. Mostra o que os seus documentos dizem. As listas e os totais sobre muitos documentos continuam a provir do seu dashboard do DocBits ou do seu ERP.

Só um projeto-piloto com os seus próprios documentos pode mostrar como o assistente funciona com os seus documentos, por exemplo contratos longos, escrita manual, carimbos ou cópias de fraca qualidade. Consulte [O que pode e não pode fazer](../what-it-can-and-cannot-do.md).
