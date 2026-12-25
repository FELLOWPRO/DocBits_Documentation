# Ecrã de validação

[Videoteca](../../../video-library.md) · Utilizadores · 1:46 · [Capítulos e legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pt.html) · [Transcrição](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pt.txt)

Compare o texto OCR com o original e localize a regra que assinalou o campo.

[A primeira fatura em 15 minutos](../../../practice/first-invoice.md) · [Verificação de campos de cabeçalho: de onde vêm os dados](header-field-check.md) · [Registos de Execução de Regras](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Corrigir e guardar uma fatura como revisora

Compare a fatura original com os campos e as três linhas, corrija o número, guarde e recarregue para verificar o valor conservado. A gravação utiliza uma fatura eletrónica sintética e uma conta normal de revisão. Guardar esta correção é distinto do treino de extração, da aprovação e da exportação.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pt.mp4" %}

[Ver com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pt.html)

## Verificar uma fatura e concluir a conferência

Acompanhe uma fatura do painel até à passagem à etapa seguinte: compare fornecedor, datas, número, montantes e moeda com o original e leia um aviso de campo obrigatório. Selecione o número diretamente no documento, confirme a associação e conserve a regra de extração com **Salvar regras**. Neste exemplo, a fatura verificada é depois submetida para aprovação. As ações disponíveis dependem das permissões e do processo da sua empresa.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/pt.mp4" %}

## Abrir e utilizar o ecrã de validação

Abra um documento no painel. Na vista **Validação de Campo**, compare os campos editáveis com o documento original apresentado ao lado. O tipo de documento e o esquema configurado determinam os campos, tabelas e botões disponíveis. Mova o separador para dar mais espaço aos campos ou ao documento.

Utilize os controlos de página nos documentos com várias páginas e o zoom para ler texto pequeno. As setas inferiores mudam de documento e são diferentes dos controlos de página.

### Origem do documento

Confira a **Origem do documento** antes das datas e dos montantes. Determina como são interpretados os formatos de data e número; não traduz o documento nem altera o idioma da interface. Escolha a origem correspondente ao documento e compare os valores com o original.

A alteração da origem abre uma caixa de diálogo de confirmação. Ao continuar, o processamento do documento recomeça. No final, confira os valores extraídos novamente.

## Corrigir um campo e ensinar ao DocBits onde o ler

Se o número da fatura não tiver sido lido corretamente:

1. Selecione o campo **Número da fatura**.
2. Faça duplo clique no número completo no original ou selecione a área que o contém.
3. Verifique o campo proposto e confirme a associação com o visto quando solicitado.
4. Confira o valor e a área de origem realçada. Repita a seleção se o número estiver incompleto ou associado ao campo errado.
5. Guarde o documento. Para conservar a aprendizagem de extração, utilize também **Salvar regras** e confirme a caixa de diálogo.

<figure><img src="../../../.gitbook/assets/validation-source-selection-pt-2026.png" alt="O número selecionado no original e a associação ao campo. Confirme a associação antes de guardar a regra."><figcaption><p>O número selecionado no original e a associação ao campo. Confirme a associação antes de guardar a regra.</p></figcaption></figure>

{% hint style="info" %}
Escrever um valor de substituição corrige este documento, mas não cria a associação à área de origem necessária para esta aprendizagem. Selecione o valor no original, confirme a associação e guarde a regra para a reutilizar em documentos que o DocBits atribui ao mesmo layout. Normalmente provêm do mesmo fornecedor. A aprendizagem a partir da imagem não está disponível para documentos lidos diretamente como dados de fatura eletrónica.
{% endhint %}

### Os botões na janela do valor do campo

Selecionar uma área no documento abre uma pequena janela com botões redondos por cima da seleção. Passe o ponteiro sobre um botão para ler o que ele faz: eliminar o valor extraído, limpá-lo ou confirmar a associação. A dica aparece após um pequeno intervalo e utiliza o mesmo texto que o nome acessível do botão.

## Guardar, conservar regras e prosseguir

| Ação | Resultado |
| --- | --- |
| **Salvar** — ícone de disquete acima dos campos | Guarda alterações no documento atual. Por si só, não o aprova nem o exporta. |
| **Salvar regras** | Conserva regras de extração com base no documento e nas associações às áreas de origem. É diferente de guardar os valores. |
| **Exportar**, aprovação ou outra ação configurada | Envia o documento para a etapa seguinte configurada após os controlos relevantes. A ação e o estado obtido dependem do processo e das permissões. |

No vídeo, a fatura conferida é submetida para aprovação. Um botão **Exportar** não garante que a fatura já chegou ao ERP de destino. Confira o novo estado no painel e eventuais erros de processamento.

## Campos obrigatórios e mensagens de validação

Um contorno vermelho ou ícone de aviso chama a atenção para um campo. Leia a mensagem: pode faltar um valor obrigatório, ser necessário conferir a extração ou ter falhado um controlo configurado. A presença de um valor não comprova, por si só, a sua validade.

Compare fornecedor, número, datas, montantes e moeda com o original. Nos totais, confira os campos de cabeçalho afetados e as linhas correspondentes. Corrija a causa indicada antes de prosseguir.

Algumas mensagens vêm de uma regra **Aviso**. Não desaparecem sozinhas: selecione **Reconhecer** por baixo do campo para confirmar o valor, e a mensagem é substituída por **Entendido. Alterar o valor solicita confirmação novamente.** Se editar o valor depois, o aviso regressa e tem de o reconhecer novamente. Um campo que mostra um erro bloqueante tem de ser corrigido — não existe botão para o efeito.

Se apenas avisos impedirem uma gravação ou uma exportação, o ecrã mostra o texto de aviso do campo numa notificação âmbar com o botão **Reconhecer** e desloca-se para esse campo. O mesmo botão confirma todos os campos com aviso de uma só vez, como a ligação por baixo de um campo. Um erro real continua a produzir a mensagem vermelha **Um ou mais campos precisam de validação.**

Os controlos dependem do tipo de documento e da configuração da organização; consulte [Verificações automáticas](automatic-checks-on-the-validation-screen.md).

## Utilizar o assistente

O botão **Assistente** acima dos campos apresenta os problemas de validação pendentes. Abra-o e utilize **Ir para o campo** para conferir o campo afetado. As perguntas e sugestões IA dependem da ativação para a organização e das suas permissões. Se não estiverem disponíveis, leia o aviso no painel. As sugestões alteram o formulário: confira-as e guarde o documento para conservar as alterações.

## Selecionar dados mestre

Os campos com uma pesquisa configurada podem consultar fornecedores, encomendas ou outros dados mestre. Abra a pesquisa do campo, filtre os resultados e selecione o registo correto. A seleção pode preencher vários campos relacionados: confira-os também. Estes valores vêm dos dados mestre e podem diferir do texto impresso. Consulte [Dados fuzzy](fuzzy-data.md).

### Campos só de leitura

Um campo só de leitura não oferece o controlo de pesquisa. O modo só de leitura pode dever-se a um documento bloqueado, às suas permissões de campo ou à própria configuração do campo. Esse campo mantém o valor que uma regra ou o esquema lhe escreve; confira esse valor em vez de o procurar novamente.

## Linhas da fatura no ecrã de validação: conferir a tabela extraída <a id="review-line-items"></a>

A tabela no ecrã de validação mostra as linhas da fatura que o DocBits leu do documento. Compare linhas, descrições, quantidades, preços e montantes com o original.

<figure><img src="../../../.gitbook/assets/ai-table-overview-pt.png" alt="Área da tabela com os separadores Tabela extraída de IA e Tabela extraída e quatro linhas"><figcaption><p>A área da tabela: em cima os separadores, por baixo os cabeçalhos das colunas e uma linha por item.</p></figcaption></figure>

### Separadores por cima da tabela

* **Tabela extraída de IA:** a tabela que a IA leu. Abre em primeiro lugar quando o documento tem uma tabela de IA. Se o separador estiver esbatido com a dica *Tabela AI desativada: uma tabela personalizada está em uso.*, este documento não tem tabela de IA: ou as regras guardadas produziram a tabela, ou a IA não devolveu nenhuma.
* **Tabela extraída:** a tabela clássica obtida das regras de tabela treinadas.
* **Número da encomenda:** as linhas de uma encomenda, se o esquema incluir a tabela de encomendas.

Os separadores apresentados dependem dos métodos de extração ativos e do esquema. Um separador vazio ou ausente não explica, por si só, um problema de extração; consulte [Que caminho de extração foi utilizado?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Corrigir a tabela com a barra de ferramentas

Clique numa célula para alterar o valor. Na tabela de IA, o **x** no início de uma linha remove essa linha. Os ícones da tabela encontram-se na barra na parte inferior do ecrã; passe o rato sobre um ícone para ler o respetivo nome.

| Ícone (dica) | Utilização | Disponível |
| --- | --- | --- |
| **Ir para a visualização de extração da tabela** | Abrir o treino de tabelas para este documento. | Sempre |
| **Adicionar colunas mapeadas vazias** | Adicionar colunas configuradas que a IA não preencheu, para escrever os valores. | Tabela de IA |
| **Mostrar colunas não mapeadas** / **Ocultar colunas não mapeadas** | Mostrar ou ocultar colunas não associadas a uma coluna configurada. | Qualquer tabela |
| **Extração de tabela de blocos para este fornecedor** | Desativar a extração de tabelas para o layout deste documento. Também esvazia a respetiva tabela. | Sempre |
| **Excluir tabela** | Esvaziar a tabela no editor. | Tabela de IA |
| **Adicionar nova coluna de tabela** | Adicionar uma coluna personalizada. | Tabela de IA, só administradores |
| **Adicionar nova linha de tabela** | Adicionar uma linha vazia. | Tabela de IA |
| **Ignorar validação de tabela** | Ignorar as verificações da tabela neste documento. | Sempre |
| **Restaurar coluna da tabela** | Recuperar colunas eliminadas. | Tabela de IA |

Se a extração de tabelas estiver desativada para o layout, a barra mostra *A extração da tabela está desabilitada* e o ícone **Desbloquear fornecedor** em vez destes ícones.

Estas alterações dizem respeito ao documento atual; guarde-o para as conservar. O treino reutilizável de tabelas, as etiquetas de IA e o treino dos campos de cabeçalho são operações distintas. Consulte [Colunas e correções](../ai-table/columns-and-corrections.md), [Etiquetas das tabelas IA](../ai-table/ai-table-tags.md) e [Treino de tabelas](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Para que a IA volte a ler a tabela, consulte [Extrair novamente a tabela de IA](../ai-table/README.md#re-extract-the-ai-table).

### Símbolos na tabela

* **Ponto de exclamação vermelho numa célula ou no início de uma linha:** um valor ou a linha falha uma verificação. Passe o rato por cima para ler a mensagem.
* **Visto verde ou triângulo de aviso numa célula:** a pesquisa encontrou ou não um registo correspondente nos dados mestre.
* **Pequeno símbolo junto ao nome de uma coluna na tabela de IA:** indica como a IA associou a coluna. Só o vê se tiver acesso às análises.
* **Treinamento aplicado** ou **Nenhum treinamento aplicado** por baixo da tabela de IA: indica se a última execução utilizou um treino guardado.

### O que bloqueia a aprovação

A tabela retém o documento nestes casos:

* Uma coluna obrigatória está vazia numa linha, ou uma célula que exige confirmação não foi confirmada.
* Uma data, um número ou um montante não pode ser interpretado como tal.
* O total da linha não corresponde à quantidade, ao preço unitário, aos encargos e ao desconto.
* Uma coluna preenchida não está associada enquanto as colunas não associadas estão visíveis. Associe a coluna ou oculte as colunas não associadas.

Se a soma dos totais das linhas diferir do montante líquido no cabeçalho, um aviso pode reter o documento até selecionar **Reconhecer**.

**Ignorar validação de tabela** deixa passar este documento sem as verificações da tabela. Um administrador pode fazer o mesmo para todo um tipo de documento com **Pular validação de tabela** nas definições do tipo de documento. As mensagens podem continuar a aparecer nas linhas e as verificações do cabeçalho mantêm-se. Consulte as mensagens e a sua resolução em [Resolução de problemas de extração de tabelas](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Antes de aplicar uma nova extração de IA, leia a confirmação: as associações existentes a encomendas podem ser removidas e terão de ser criadas de novo.

## Visualização e colaboração

Passe o ponteiro sobre um ícone para ler o nome. Algumas ferramentas dependem dos módulos, do tipo de documento ou das permissões.

| Ferramenta | Utilização |
| --- | --- |
| **Lupa** e zoom | Examinar pequenos detalhes do original. |
| **Abrir imagem em nova janela** | Mostrar a mesma imagem noutra janela, por exemplo num segundo monitor. A interface identifica-a como funcionalidade do Chrome. |
| **Atalhos de teclado** | Abrir a ajuda; consulte [Atalhos de teclado](keyboard-shortcuts.md). |
| **Tarefas** | Criar e acompanhar trabalho interno atribuído a uma pessoa ou grupo. |
| **Fluxo de atividades** | Consultar atividades registadas no documento. |
| **Histórico de aprovação** | Consultar aprovações e rejeições quando a funcionalidade está ativa. |
| **Modo de anotação** | Adicionar notas ao documento se as anotações estiverem ativas. |
| **Merge / add pages** | Unir documentos ou adicionar páginas em falta através da caixa de diálogo disponível. Conferir as páginas selecionadas antes de confirmar. |
| **Visualização OCR** | Consultar texto já reconhecido. A abertura não inicia uma nova extração OCR. Não está disponível para certos documentos eletrónicos. |
| **Criar tíquete** | Preparar um pedido de suporte com o contexto do documento e a descrição do problema. As tarefas internas são tratadas separadamente. |
| **Registros de script** | Consultar mensagens dos scripts do documento se o módulo estiver ativo. É uma vista de registos, não um editor de scripts. |

## Mais opções e definições de administração

Nas faturas, **Mais opções → Fluxo de documentos** abre o percurso de processamento. Consoante as permissões e a configuração, o menu também pode incluir divisão de documentos, acesso ao modelo de esquema e definições de extração para o layout deste documento.

**Use E-Text se disponível**, **Utilizar Extração Estruturada (IA)** e **Modelo de IA** são definições de extração para o layout que o DocBits reconheceu neste documento, não correções normais de campos. Apenas administradores autorizados as podem alterar. Siga a confirmação de reinício quando for necessário voltar a processar o documento. Um modelo de esquema configura o formulário de validação; não altera a apresentação impressa da fatura. Consulte [Modelo IA por fornecedor](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Se não conseguir editar ou prosseguir

Leia o motivo apresentado: o documento pode estar bloqueado, ser só de leitura, estar noutro estado ou ter restrições associadas ao seu papel. Resolva as mensagens e consulte a pessoa responsável ou o administrador sobre acesso e configuração. Se o erro persistir, consulte a [Resolução de problemas](troubleshooting/README.md) ou prepare um ticket com o documento e a mensagem exata.

Para a organização de páginas, consulte [Dividir um PDF e organizar as páginas](../dashboard/manual-pdf-splitting.md).
