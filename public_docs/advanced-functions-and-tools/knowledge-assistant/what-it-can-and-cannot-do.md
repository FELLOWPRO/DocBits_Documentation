# O que pode e não pode fazer

O Company Brain é uma **ferramenta de investigação com fontes**. Encontra o que consta dos seus documentos e mostra onde. Não substitui a verificação na fonte nem uma decisão profissional, jurídica ou de garantia da qualidade. Em especial para química, ciências da vida e mercadorias perigosas: **abra a fonte e leia você mesmo a passagem antes de cada decisão.**

Os nossos testes utilizaram documentos de demonstração inventados, curtos e limpos (30 por setor em oito setores; dez contratos de teste para Legal and contracts). A maioria decorreu numa instalação de teste separada em novembro de 2026. No ambiente de desenvolvimento atual verificámos adicionalmente os ecrãs, uma pergunta de exemplo com a respetiva pré-visualização da fonte, os modelos setoriais e a lista de documentos. A eliminação de documentos, as funções, a separação das organizações e o processamento dos carregamentos não foram novamente testados aí. Só um projeto-piloto com os seus próprios documentos pode mostrar como o assistente funciona com eles.

Etiquetas utilizadas abaixo:

* **Comprovado em teste:** observado desta forma nos nossos testes (novembro de 2026).
* **Limitação conhecida:** aplica-se atualmente; indicamo-la explicitamente.

## Respostas

| Afirmação | Etiqueta |
| --- | --- |
| As respostas provêm dos documentos que carregou e indicam o documento. Um clique abre o local onde a resposta foi encontrada. Nos testes, o assistente indicou a fonte para perguntas com resposta, com duas exceções individuais que não se repetiram. | Comprovado em teste |
| Em cerca de 650 perguntas de teste, 654 de 656 foram respondidas corretamente através da interface de programação e 143 de 144 no navegador. As falhas foram um número de página errado por um, uma resposta sem referência de fonte e uma pergunta de diferença fraca. Este é um resultado com documentos de demonstração curtos, não uma promessa para os seus documentos. | Comprovado em teste |
| Um modelo de linguagem pode errar. Para números que envolvam dinheiro, segurança ou prazos, abra a fonte. | Limitação conhecida |
| Se faltar um detalhe, o assistente diz «não consta dos documentos» (88 de 88 perguntas de teste deste tipo, sem valor inventado). Isto significa: não consta dos documentos carregados, não: não existe. Nesse caso podem aparecer referências de fonte; são documentos que foram verificados, não uma prova. | Comprovado em teste |
| Em caso de contradições entre duas versões, o assistente indica a mais recente e aponta para a mais antiga; para dois valores diferentes, indica ambos com as respetivas fontes. | Comprovado em teste |
| Perguntas de validade: se um documento caducado tiver ele próprio a nota «valid», a resposta fica por vezes indecisa. Com o acréscimo «Responda com sim ou não e indique a data de validade.» ficou clara nos casos que verificámos. | Comprovado em teste |
| As perguntas de cálculo sobre vários documentos (diferença entre dois valores) foram respondidas corretamente no teste. Uma pergunta de diferença sobre um número de secção, que não é uma quantidade, não foi. | Comprovado em teste |
| Totais, listas e filtros sobre muitos documentos («todas as faturas em aberto acima de 10 000 EUR») provêm do dashboard do DocBits e dos campos extraídos, não do Company Brain. | Limitação conhecida |
| O Company Brain não toma decisões nem presta aconselhamento jurídico. Aprovar, pagar e avaliar continuam a cargo dos seus especialistas. Não é um arquivo; os originais ficam no seu arquivo ou sistema de gestão documental. | Limitação conhecida |
| O Company Brain não é um sistema validado. Para utilizações GxP, por exemplo em ciências da vida, utilize-o apenas como ajuda de consulta, não como base validada para decisões. | Limitação conhecida |

## Documentos e formatos

| Afirmação | Etiqueta |
| --- | --- |
| PDF, PDF digitalizado, Word, Excel, Markdown, texto e fotografias (como texto) foram lidos e respondidos com fonte. A pré-visualização da fonte funciona para estes formatos; no Excel a linha não é realçada e, nas imagens, o texto não é confirmado. | Comprovado em teste |
| Os ficheiros de e-mail (.eml) e os ficheiros XML são rejeitados no carregamento. A importação por endereço web está desativada. | Limitação conhecida |
| O tempo de processamento foi de 8 a 23 segundos por documento para ficheiros pequenos (2 a 137 KB). Não medimos tempos para ficheiros grandes. | Comprovado em teste |
| O ecrã indica um máximo de 50 MB por ficheiro. Não testámos ficheiros desse tamanho nem muitos ficheiros grandes em simultâneo. | Limitação conhecida |
| Volume: testámos com 30 documentos por conjunto de bases de conhecimento. Não testámos bases de conhecimento com centenas ou milhares de documentos. | Limitação conhecida |
| Contratos longos e com muitas cláusulas, correspondência, escrita manual, carimbos e cópias de fraca qualidade não foram testados; aqui, verifique na fonte. | Limitação conhecida |
| A descrição curta automática de documentos Excel e CSV falha por vezes. O conteúdo continua a ser lido e responde a perguntas. | Limitação conhecida |

## Tabelas em PDF

| Afirmação | Etiqueta |
| --- | --- |
| As tabelas em PDF são lidas **linha a linha**. Nos nossos testes, as perguntas sobre uma única entrada, o valor mais alto e mais baixo e o número de linhas de uma tabela de resumo estavam corretas. Células unidas, várias tabelas numa página e tabelas que abrangem várias páginas não foram testadas; verifique aí os valores na pré-visualização. | Limitação conhecida |

## Digitalizações

| Afirmação | Etiqueta |
| --- | --- |
| Os PDF digitalizados são lidos por reconhecimento de texto e ficam depois pesquisáveis. Aplica-se a digitalizações impressas, limpas e de página inteira. | Comprovado em teste |
| Sem reconhecimento de texto acessível, uma digitalização fica sem texto; o documento termina então com uma mensagem de erro em vez de ficar bloqueado. Uma imagem que cobre apenas parte da página não é tratada como digitalização. | Comprovado em teste |
| Verifique a escrita manual, os carimbos e as cópias de fraca qualidade na fonte. | Limitação conhecida |

## Números de página

| Afirmação | Etiqueta |
| --- | --- |
| Em documentos longos (cerca de 30 páginas), o número de página esteve correto nas dez perguntas da repetição; na primeira execução, um estava errado por uma página. Um número de página não está garantido: confirme a página na pré-visualização. | Limitação conhecida |

## Imagens e galeria

| Afirmação | Etiqueta |
| --- | --- |
| A galeria mostra apenas imagens **incorporadas em documentos** (por exemplo em PDF ou Word), e apenas se o processamento de imagens estiver ativado. As fotografias e digitalizações carregadas isoladamente não aparecem aí. | Limitação conhecida |
| As descrições das imagens da galeria estão atualmente vazias («No caption»); a pesquisa de texto de descrição na galeria não devolve nada. | Limitação conhecida |
| As fotografias carregadas isoladamente são lidas por reconhecimento de texto. As perguntas sobre o texto escrito na fotografia estavam corretas em 24 de 24 execuções. O assistente não avalia o conteúdo da imagem (por exemplo «A palete está danificada?»). | Comprovado em teste |
| Em versões de teste anteriores, o carregamento de uma fotografia no ecrã estava bloqueado até o processamento de imagens estar ativado. Não reverificámos isto na versão atual. As fotografias podem ser lidas como texto. | Limitação conhecida |

## Organizações, permissões e dados

| Afirmação | Etiqueta |
| --- | --- |
| Cada organização tem a sua própria área. Uma segunda organização não obteve acesso à base de conhecimento, aos documentos, à descarga e aos assistentes da primeira. | Comprovado em teste |
| Funções: quem só pode ler (Viewer) não pode carregar, alterar, eliminar nem descarregar. Os membros têm por predefinição direitos de Contributor. | Comprovado em teste |
| Os documentos eliminados deixam de aparecer nas respostas; o armazenamento é libertado. | Comprovado em teste |
| **As suborganizações estão separadas.** Uma base de conhecimento pertence às suborganizações que têm acesso a ela e cada documento pertence exatamente a uma suborganização. Um utilizador que trabalha numa suborganização vê os dados dessa suborganização e os dados de toda a organização, não os dados de outra suborganização; cada suborganização lê e altera apenas os seus próprios documentos. A vista **CROSS** mostra todas as suborganizações. É só de leitura e os chats permanecem privados; para criar uma base de conhecimento ou carregar documentos, escolhe primeiro uma suborganização. Isto resulta do programa e das suas verificações automáticas de isolamento. Não o testámos de ponta a ponta num ambiente real, por isso verifique-o num projeto-piloto antes de guardar documentos confidenciais. | Limitação conhecida |
| Existe uma quota de armazenamento por organização; quando é excedida, o carregamento é rejeitado. | Comprovado em teste |

As perguntas sobre o local de processamento, o modelo de linguagem utilizado e os contratos de tratamento de dados são respondidas para o seu ambiente, de forma vinculativa, na sua proposta. Esta documentação não faz qualquer afirmação sobre elas.

## Idioma

| Afirmação | Etiqueta |
| --- | --- |
| Foram testados alemão, inglês e francês. Em todos os testes, o idioma da resposta seguiu a pergunta, mesmo quando o documento estava escrito noutro idioma. Isto **não está garantido**; se necessário, indique na pergunta o idioma pretendido. Não testámos outros idiomas. | Comprovado em teste |
| Os ecrãs seguem o idioma do seu utilizador DocBits. Verificámos o inglês e o alemão. Em versões de teste anteriores, algumas mensagens apareciam em chinês. | Limitação conhecida |

## Funcionamento e funções

| Afirmação | Etiqueta |
| --- | --- |
| Guardar o tamanho das secções nas definições da base de conhecimento não funcionou de forma fiável nos nossos testes; não o reverificámos na versão atual. | Limitação conhecida |
| Os diagramas Mermaid em documentos Markdown não são desenhados. | Limitação conhecida |
| No ecrã, não é possível mover documentos entre bases de conhecimento; entre pastas dentro de uma base de conhecimento é possível. | Limitação conhecida |
| A cópia de uma base de conhecimento tem o mesmo nome do original. | Limitação conhecida |
| Documentos do DocBits (faturas, guias de remessa, contratos) como fonte de conhecimento sem carregar novamente (**From DocBits**): a transferência foi verificada através da interface para programadores e o painel de seleção existe. Não adicionámos documentos através do painel. Todas as pessoas que podem abrir a base de conhecimento podem ler o conteúdo adicionado. | Limitação conhecida |
| O resumo semanal (Automations) está desativado por predefinição, entrega o seu resultado no histórico do assistente e não envia e-mail. Nos testes, foi executado no arranque manual em oito dos nove setores. | Comprovado em teste |
| As ferramentas que exigem iniciar sessão num serviço externo não permitem atualmente iniciar sessão no Company Brain. | Limitação conhecida |
| O grafo de conhecimento faz parte do modelo setorial Legal and contracts. Foi testado em bases de conhecimento de demonstração separadas; os dez contratos de teste do modelo têm resultados esperados, mas ainda não têm um teste de aceitação concluído. | Limitação conhecida |

## Tempos de resposta

| Afirmação | Etiqueta |
| --- | --- |
| O tempo de resposta foi em média de 6 a 9 segundos, com algumas respostas até 25 segundos (vários testes decorreram em simultâneo). As perguntas sobre contradições demoraram mais (11 a 15 segundos). Nenhuma resposta demorou mais de 60 segundos. | Comprovado em teste |
## O que está ativado no seu ambiente?

Em Definições, Organização, Funções, vê o estado de cada função. Aplica-se à sua organização e pode diferir do nosso ambiente de teste.

* **Ativo:** a organização permite a função. Por exemplo, os modelos que adicionou só podem ser usados enquanto a função de modelos próprios (**Own models**) estiver em **Ativo**.
* **Desativado:** a função é oferecida, mas está desativada. Verifique os pré-requisitos; depois um administrador pode ativá-la.
* **Ainda não disponível:** a função não é oferecida de momento no seu ambiente e não a pode ativar.

No nosso ambiente de teste (verificado a 14 de dezembro de 2026), modelos próprios e serviços MCP estavam ativados. Pesquisa web, fontes de dados externas, ambiente de código e canais apresentavam Ainda não disponível. É um exemplo, não uma promessa: não nos comprometemos com estas funções, nem com um canal ou uma ligação concretos, para o seu ambiente. Decide o que é apresentado em Definições, Organização, Funções. A exibição de um interruptor não prova uma ligação utilizável.

[Administração](administration.md) · [Como trabalhar com vários agentes](multi-agent.md)

## Não testado (sem afirmação possível)

* Carga de várias organizações em simultâneo, importações muito grandes, carregamentos paralelos de ficheiros com mais de 20 MB.
* Descarga de mais de 200 documentos ou de volumes muito grandes.
* Comportamento quando o serviço de resumo ou de embedding falha durante uma alteração de texto.

Consulte também: [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) e [Resolução de problemas](troubleshooting.md).
