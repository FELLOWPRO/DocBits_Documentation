# Resolução de problemas

A maioria dos problemas resolve-se com **Rebuild Document** (processar o documento novamente) ou com uma pergunta mais precisa. As tabelas listam apenas os casos que observámos nos nossos testes. Para saber como aceder a cada função, consulte [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md).

## Documentos e processamento

| Sintoma | Causa (resumo) | Ação |
| --- | --- | --- |
| O documento mostra **May be stuck**; a linha cronológica indica «No progress for N minutes» | O processamento não comunica nada há muito tempo. | Abra o documento, abra o respetivo pipeline de processamento, escolha **Stop parsing** e depois **Rebuild Document**. Se não fizer nada, o sistema define o documento como Failed por si ao fim de algum tempo. |
| O documento mostra **Failed** com «task stuck in processing…» | Uma paragem foi terminada automaticamente. | **Rebuild Document**. Se continuar assim, comunique o nome do documento ao suporte. |
| Um PDF digitalizado fica sem texto após o processamento, ou mostra Failed e a mensagem refere o reconhecimento de texto | Não foi possível aceder ao reconhecimento de texto, ou a imagem cobre apenas parte da página e esta é tratada como página de texto. | **Rebuild Document** um pouco mais tarde. Crie digitalizações de página inteira sempre que possível. Se persistir, contacte o seu administrador. |
| Um ficheiro danificado mostra **Failed** | O ficheiro não pode ser lido. Nos ficheiros Word danificados, pode demorar até cerca de 3 minutos até aparecer Failed. | Abra o ficheiro no programa original, guarde-o novamente e carregue-o de novo. |
| O carregamento é rejeitado | Os ficheiros de e-mail (.eml), os ficheiros XML, os ficheiros vazios e um ficheiro que já existe na base de conhecimento não são aceites. A importação por endereço web está desativada. | Converta o ficheiro para um formato suportado, por exemplo PDF. No caso de um duplicado, o documento existente mantém-se inalterado. |
| O carregamento pára com **Storage quota exceeded** | A quota de armazenamento da sua organização foi atingida. | Elimine os documentos de que já não precisa; o espaço é libertado. Para obter mais espaço, contacte o seu administrador. Um documento escrito com **Online Edit** também pode acabar como Failed mais tarde, quando a quota é atingida. |
| Não é possível carregar uma fotografia, **Upload and parse** está a cinzento | Em versões de teste anteriores, o processamento de imagens («Multimodal») tinha de estar ativado e um modelo escolhido para que as fotografias pudessem ser carregadas no ecrã. Não reverificámos isto na versão atual. | Ative o processamento de imagens e escolha um modelo (administrador). Se o botão continuar a cinzento, contacte o suporte. |
| Após **Save and Close** nas definições da base de conhecimento, os valores estão errados | Nos nossos testes, guardar o tamanho das secções não funcionou de forma fiável; as definições existentes podiam ser repostas. Não reverificámos isto na versão atual. | Verifique os valores depois de guardar e não os altere sem necessidade. Ver e fechar sem guardar é inofensivo. |
| Um documento Excel é pesquisável mas não tem descrição curta | A descrição automática de documentos de tabelas falha por vezes. O conteúdo continua a ser lido. | Não é necessária nenhuma ação, as perguntas funcionam. Introduza uma descrição manualmente se pretender uma. |

## Perguntas e respostas

| Sintoma | Causa (resumo) | Ação |
| --- | --- | --- |
| A resposta é «não consta dos documentos» embora conheça o documento | O documento ainda não está Completed, foi eliminado ou o número na sua pergunta é diferente. O assistente não confunde números semelhantes. | Verifique o estado, copie o número exatamente do documento e pergunte novamente. |
| Uma pergunta de validade («Ainda é válido…?») termina com «To be clarified» ou «Not unambiguous» em vez de Sim ou Não | O documento indica uma data de validade já ultrapassada, mas ele próprio tem a nota «valid». A resposta fica então indecisa. | Acrescente: **«Responda com sim ou não e indique a data de validade.»** Com esta formulação, o assistente deu um Não claro com a data nos casos que verificámos. |
| Uma resposta não tem referência de fonte clicável | Em casos individuais raros, o valor estava correto mas faltava a referência. | Pergunte novamente ou acrescente «Indique a fonte.» Verifique sempre o valor no documento. |
| O número de página de um documento longo está errado por um | Numa execução de teste, a resposta indicou a página 8; a passagem estava na página 7. | Abra sempre a pré-visualização e confirme aí a página. |
| Uma pergunta sobre uma fotografia fica sem resposta, ou a galeria está vazia («No caption») | As fotografias carregadas isoladamente são lidas por reconhecimento de texto: pergunte pelo **texto** na fotografia, não pelo que a imagem mostra. A galeria mostra apenas imagens incorporadas em documentos e as descrições estão atualmente vazias. | Pergunte por valores escritos na fotografia, por exemplo números, classes ou quantidades. Para a galeria, o processamento de imagens da base de conhecimento tem de estar ativado. |
| O Excel como fonte abre-se, mas a linha não é realçada | A pré-visualização não consegue saltar para uma linha em tabelas. | O ficheiro abre-se; procure aí o valor indicado. |
| Uma resposta demora mais | Nos nossos testes, as respostas demoraram em média 6 a 9 segundos, algumas até 25 segundos; as perguntas sobre contradições demoraram mais. | Aguarde, não volte a enviar a pergunta. |

## Modelo setorial e permissões

| Sintoma | Causa (resumo) | Ação |
| --- | --- | --- |
| O separador **Organisation** com **Industry templates** não existe em Settings | Não é administrador. Apenas os administradores veem o separador. | Peça ao seu administrador que ative o modelo. |
| O modelo está ativado, mas os assistentes não aparecem no Chat | Iniciou sessão noutra organização ou o modelo foi desativado com **Switch off**. Os modelos aplicam-se por organização; os assistentes desaparecem quando desativados, os documentos mantêm-se. | Verifique a organização no canto superior direito e confirme que o cartão em **Industry templates** mostra «On». |
| Carregar, editar, eliminar e descarregar não são oferecidos | A sua função é Viewer. | Peça ao seu administrador que altere a sua função para Contributor. |

## Funcionamento

| Sintoma | Causa (resumo) | Ação |
| --- | --- | --- |
| Não é possível mover uma pasta; a mensagem aparece em chinês | A pasta de destino está dentro da pasta que está a ser movida. A mensagem ainda não está traduzida. | Escolha uma pasta de destino fora da pasta movida. Outras mensagens, por exemplo ao cancelar o processamento, também ainda não estão em parte traduzidas. |
| Aparece um erro ao guardar metadados | São possíveis no máximo 20 campos por documento. | Remova os campos de que não precisa. |
| Aparece «Chunk was modified by another user» ao editar uma secção | Uma segunda pessoa alterou a mesma secção. | Recarregue a página e faça a alteração novamente. |
| Um diagrama Mermaid num documento Markdown aparece como uma linha de texto | Os diagramas em Markdown não são desenhados. | Guarde também a informação como texto ou tabela. |
| A cópia de uma base de conhecimento não se distingue do original | A cópia tem o mesmo nome. | Mude o nome da cópia. |

## Notas preventivas

Estas situações não ocorreram nos nossos testes:

* **Um documento fica muito tempo em «In queue».** Em importações grandes, os documentos aguardam a sua vez. Aguarde alguns minutos; se aparecer **May be stuck**, proceda como acima.
* **Os números de tabelas PDF parecem errados.** Verifique o valor na pré-visualização (consulte [O que pode e não pode fazer](what-it-can-and-cannot-do.md#tabelas-em-pdf)).
* **A resposta está no idioma errado.** Em todos os testes, a resposta seguiu o idioma da pergunta, mesmo para documentos noutro idioma. Isto não está garantido. Se necessário, indique na pergunta em que idioma pretende a resposta.
* **A entrada de menu Company Brain não existe.** O módulo tem de estar ativado para a sua organização. Contacte o seu administrador.
