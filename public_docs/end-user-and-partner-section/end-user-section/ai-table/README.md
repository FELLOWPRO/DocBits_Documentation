# AI Table

Use o AI Table para revisar itens de linha extraídos, corrigir colunas e salvar instruções adequadas para um layout de fornecedor. Escolha abaixo o guia para a sua tarefa. O Structured Output tem o seu próprio guia de configuração, com Padrão/Sim/Não, substituições, a pré-visualização e um exemplo prático.

* [Configurações e substituições](configuration.md)
* [Structured Output para tabelas](structured-output.md)
* [Colunas e correções](columns-and-corrections.md)
* [Instruções de IA](ai-instructions.md)
* [Tags do AI Table](ai-table-tags.md)
* [Explicar a extração e diagnosticar](explain-extraction.md)
* [Assistente e permissões](assistant-and-permissions.md)
* [Vídeos](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Ilustração isométrica de um leitor de tabelas: uma cabeça de leitura com um cartucho de instruções varre a tabela de um documento, um painel de conexões liga cada coluna retornada a uma coluna configurada, e as colunas configuradas ficam como compartimentos, cada um com um botão Use AI de três posições."><figcaption><p>A IA lê a tabela e retorna colunas. Cada coluna retornada é mapeada para uma coluna de tabela configurada (uma coluna retornada sem mapeamento permanece oculta), cada coluna configurada tem a sua própria configuração "Usar IA" (Padrão, Sim ou Não), e as instruções de IA e <strong>Salvar como treinamento</strong> definem como os próximos documentos do layout do fornecedor são lidos.</p></figcaption></figure>

## Quando você obtém a tabela de IA

* Um administrador ativou a **Extração de tabela de IA** (Configurações → Processamento de documentos → Classificação e Extração, veja [Configurações para administradores](.#settings-for-admins)). Se estiver desativada, a área da tabela mostra _A tabela AI será exibida aqui. Habilite em …_.
* Verifique o texto legível ou a entrada Vision selecionada. Regras de tabela clássicas salvas ainda podem determinar o caminho efetivo da tabela; verifique [qual caminho de extração foi realmente usado](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* As colunas individuais têm a sua própria seleção "Usar IA" de três estados. Verifique a origem efetiva e as regras guardadas para o layout, além desta seleção; ativar o Structured Output não substitui todas as tabelas baseadas em regras.

Qual nível de IA lê a tabela (Fast, Full, Nexus) é definido por organização e pode ser substituído por layout, veja [Modelo de IA específico do fornecedor para extração de campos e tabelas](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## A tabela de IA em resumo

<figure><img src="../../../.gitbook/assets/ai-table-overview-pt.png" alt="Tabela extraída por IA com os seus cabeçalhos de coluna e quatro linhas"><figcaption><p>As duas abas, a tabela extraída por IA e os seus cabeçalhos de coluna.</p></figcaption></figure>

* **Abas.** _Tabela extraída de IA_ é o que a IA leu. _Tabela extraída_ é a tabela clássica, vinda de regras treinadas. A aba de IA abre por padrão quando o documento tem uma tabela de IA.
* **Cabeçalho da coluna.** Cada coluna mostra o seu nome, um pequeno símbolo de **origem** (passe o mouse sobre ele: _IA · mapeamento_, _IA · sinônimo_ e assim por diante indicam como a IA correspondeu a coluna), um menu de **três pontos** e, para uma coluna mapeada, um **botão de nome** em que você pode clicar para mudar qual coluna é.
* **Botões de linha.** O **x** no início de uma linha remove essa linha. Clique com o botão direito em uma linha para _Selecione como custo adicional_ / _Remover como custo adicional_.
* **Barra de ferramentas do rodapé.** Os ícones na parte inferior da tela adicionam ou ocultam colunas e linhas, veja [Barra de ferramentas do rodapé](columns-and-corrections.md#barra-de-ferramentas-do-rodape).
* **Cartão de instruções de IA** abaixo da tabela: prompt, colunas adicionais, **Alteração de teste**, **Aplicar**, **Salvar como treinamento**, **Excluir**, **Exportar**, veja [Dar instruções à IA](.#give-the-ai-instructions).

{% hint style="info" %}
Os controles de coluna só funcionam quando você pode editar o documento. Se estiverem acinzentados, o documento é somente leitura ou está bloqueado em outra sessão. Quando o banner vermelho informa que o documento está bloqueado pelo seu próprio usuário em outra sessão, **Desbloquear** assume o bloqueio.
{% endhint %}

## Extrair novamente a tabela de IA <a id="re-extract-the-ai-table"></a>

Não existe um botão único para uma nova execução da IA. O que acontece depende do que alterar:

| Pretende | Utilize | O que acontece |
| --- | --- | --- |
| Que a IA leia a tabela de outra forma | **Prompt para a IA** ou **Colunas adicionais para a IA** e, depois, **Aplicar** | A IA lê novamente a tabela deste documento. |
| Alterar o mapeamento de colunas, as colunas ocultas ou **Extract From** | Os controlos de coluna | O DocBits reconstrói a tabela a partir do resultado de IA guardado. Sem nova execução da IA. |
| Ver primeiro o resultado | **Alteração de teste** (aparece após uma alteração) | Mostra uma comparação. Nada é gravado. |
| Extrair sem as regras guardadas | **Excluir** no cartão de instruções de IA | Elimina as regras de tabela guardadas deste layout, também para os próximos documentos, e volta a extrair a tabela. |
| Utilizar outro modelo de IA, extração estruturada ou E-Text | **Mais opções** (só administradores) | Guarda a definição para este layout e reinicia o documento. |
| Voltar a processar todo o documento | [Reiniciar o documento](../dashboard/row-actions.md) | Volta a ler todos os campos e a tabela com as definições atuais e o treino guardado. |

{% hint style="info" %}
**Aplicar** não inicia uma nova execução da IA se o prompt e as colunas adicionais não tiverem mudado. Também depois de **Excluir** ou de um reinício, o DocBits pode reutilizar uma resposta de IA guardada para este documento se o conteúdo, as instruções e as definições forem iguais. A tabela pode então ficar igual à anterior.
{% endhint %}

Passos: [Extrair novamente a tabela de IA passo a passo](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Configurações para administradores <a id="settings-for-admins"></a>

Continue aqui: [Configurações e substituições](configuration.md).

### Usar IA por coluna

Continue aqui: [Structured Output para tabelas](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Alterar uma coluna

Continue aqui: [Colunas e correções](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## Dar instruções à IA <a id="give-the-ai-instructions"></a>

Continue aqui: [Instruções de IA](ai-instructions.md).


## Ver o que a IA fez

Continue aqui: [Explicar a extração e diagnosticar](explain-extraction.md).


## Exemplos práticos

Continue aqui: [Explicar a extração e diagnosticar](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## O Assistente e a tabela de IA

Continue aqui: [Assistente e permissões](assistant-and-permissions.md).


## Quem pode fazer o quê

Continue aqui: [Assistente e permissões](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Série de vídeos

Continue aqui: [Vídeos](videos.md#video-series).


## Vídeo para administradores: alterar uma coluna

Continue aqui: [Vídeos](videos.md#admin-column).

## Páginas relacionadas

* [Tags e instruções do AI Table](ai-table-tags.md)
* [Campos de linha de treinamento / Treinamento de tabelas](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Modelo de IA específico do fornecedor](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [Qual caminho de extração foi usado?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
