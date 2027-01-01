# Validação e Testes

## Vídeo: Variáveis, testes e ativação

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pt.vtt) · 1:57

<details>
<summary>Transcrição</summary>

**Escolha o tipo**

Abra Variáveis pelas chavetas. Escolha texto, número, sim ou não, ou documento. Pesquise nomes. Document guarda uma referência definida por uma ação específica; o formulário não aceita valores de documento.

**Variáveis da organização**

Escolha nome único, tipo e valor inicial. Criar, editar ou eliminar guarda imediatamente na organização. Outros workflows partilham estes valores. Guardar ou descartar o canvas não anula alterações às variáveis.

**Valide a estrutura**

Clique em Validar. Examine erros e avisos acima do canvas. Uma mensagem foca o nó. Verifique ações, entradas, saídas, ciclos e junções. Uma estrutura válida não garante dados corretos.

**Escolha o contexto**

Reproduzir na barra abre a escolha do documento. Escolha documento, dados personalizados ou teste sem documento para cartões independentes. Start executa diretamente. Os testes incluem alterações não guardadas e simulam ações destrutivas.

**Preparar e rever cenários de teste**

Prepara testes separados acima, abaixo e exatamente em mil, além de dados em falta. Após a execução, verifica mensagens e durações: verde indica sucesso, laranja falso, vermelho erro e cinzento ignorado. Volta a testar as correções. Usa o gestor de testes para cenários repetíveis.

**Guarde antes de ativar**

A gravação automática conserva um rascunho local cerca de trinta segundos após alterações. Guarde explicitamente no servidor. Ative após a primeira gravação. Verifique o estado na lista antes de esperar execução automática.

</details>

[Ver os cinco capítulos](videos.md)

Enquanto constrói um Advanced Workflow, dois controlos na barra de ferramentas permitem-lhe verificá-lo sem sair do construtor. Estes destinam-se a *verificações rápidas durante a construção* — para testes guardados e repetíveis, use o [Test Manager](../test-manager.md).

## Validate

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.mp4" %}

**Vídeo:** Validar um Workflow · 0:48 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Validar verifica a montagem** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.mp4#t=0.25)

Antes de salvar, clique em Validar na barra de ferramentas. Ele verifica como o Workflow foi montado: se um cartão Quando o inicia, se todo cartão está conectado e se os caminhos fazem sentido. Os problemas aparecem acima da tela.

**Clique na mensagem para achar o cartão** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.mp4#t=16.616)

Clique em uma mensagem para ir até o cartão de que ela trata. Aqui o cartão de atribuição não está conectado, então nunca seria executado. Conecte-o.

**Sem mensagens: o Workflow é válido** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.mp4#t=26.883)

Valide de novo. Quando não sobra nada, o Workflow é válido e você pode salvá-lo.

**Primeiro validar, depois testar** · [0:32](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.mp4#t=32.616)

Salvar faz as mesmas verificações, mas salva o Workflow mesmo com problemas, então valide primeiro. Validar não verifica seus dados nem as configurações dentro dos cartões. Para ver o que um Workflow faz com um documento real, teste-o.

</details>

Clique na marca de verificação dentro do círculo ou prima <kbd>Cmd/Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>. Os erros e avisos aparecem acima da área de trabalho. Clique numa mensagem que identifique um nó para o localizar.

Ligue **Start** ou **When** ao fluxo e inclua pelo menos uma ação **Then**. Elimine os ciclos e verifique as entradas e saídas. **Wait ALL** e **Wait ANY** exigem pelo menos duas entradas e **OR** requer duas origens distintas. Verifique os cartões em falta e os avisos de versão. Cada espera deve durar mais de zero segundos e não pode exceder 86 400 segundos.

## Teste

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4" %}

**Vídeo:** Testar um Workflow · 1:36 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Testar antes de ativar** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=0.25)

Teste um Workflow antes de ativá-lo. Um teste executa o que está na tela agora, inclusive mudanças ainda não salvas. Ações como atribuir ou exportar são só simuladas, então o documento fica como está.

**Testar o Workflow inteiro** · [0:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=12.55)

Aqui está um Workflow que ainda não foi salvo. Para testar o Workflow inteiro, clique em Testar fluxo de trabalho na barra de ferramentas.

**Escolher um documento de teste** · [0:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=21.783)

Escolha o documento para o teste. Workflows que não precisam de documento também podem ser testados sem um. Pesquise o documento pelo nome, selecione-o e clique em Teste.

**Ler o resultado na tela** · [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=33.616)

O teste segue o caminho do documento. Esta fatura não está com aprovação pendente, então o cartão E termina com uma condição não atendida, e o caminho laranja segue até o cartão de atribuição. Os caminhos não seguidos ficam em cinza, e o banner no topo mostra o resultado e quanto tempo o teste levou.

**Detalhes de cada cartão** · [0:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=51.35)

Clique em Detalhes para ver cada cartão com seu resultado e mensagem. Reteste executa o teste de novo depois de uma mudança.

**Testar um único cartão** · [0:59](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=59.383)

Para testar um único cartão, passe o mouse sobre ele e clique no botão de reproduzir. Você também pode clicar com o botão direito no cartão e escolher Teste a partir deste nó. O teste começa neste cartão, com a mesma escolha de documento.

**O selo mostra os detalhes** · [1:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=74.316)

Só este cartão e os seguintes são executados. Passe o mouse sobre o selo para ver o resultado do cartão. Mude o cartão e teste de novo até ele fazer o que você espera.

**O que as cores significam** · [1:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/pt.mp4#t=85.083)

Resumindo: verde é sucesso, laranja uma condição não atendida e vermelho um erro. Cartões que não foram executados ficam esmaecidos e ganham um selo cinza.

</details>

Para abrir **Selecione o documento de teste**, clique no botão de reprodução da barra de ferramentas ou prima <kbd>Cmd/Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>T</kbd>. O botão de reprodução do nó **Start** inicia o teste diretamente, sem abrir a janela.

<figure><img src="../../../.gitbook/assets/advanced_workflows_test_picker-pt.png" alt="Pesquisa de documentos com os botões Teste sem documento e Teste"><figcaption><p>Em Pesquisar documento, introduza pelo menos dois caracteres, selecione um documento e clique em Teste.</p></figcaption></figure>

Utilize **Teste sem documento** apenas para passos que não leem campos do documento. Para verificar casos limite, abra **Dados personalizados** e introduza JSON válido com a estrutura completa dos dados do documento.

<figure><img src="../../../.gitbook/assets/advanced_workflows_custom_data-pt.png" alt="Campo JSON no separador Dados personalizados"><figcaption><p>O texto em inglês é apenas um comentário. Introduza todos os dados do documento, incluindo as informações sobre a disposição dos elementos na página.</p></figcaption></figure>

**Exemplo** – Teste a condição «montante superior a 500» com 499, 500 e 501. Apenas 501 deve satisfazer a condição. Em seguida, remova o campo do montante e verifique como o fluxo reage à falta desse dado.

O teste inclui alterações por guardar, simula ações destrutivas e ignora os tempos de espera. A simulação de um envio não confirma a entrega. O verde indica sucesso, o laranja uma condição falsa, o vermelho um erro e o cinzento um passo ignorado. Consulte a mensagem e a duração de cada nó. Após um teste parcial, repita o cenário desde o início para verificar os passos anteriores e a junção dos ramos.

## Quando usar qual

- **Validate / Test no construtor** (esta página) — feedback instantâneo enquanto desenha o fluxo.
- **[Test Manager](../test-manager.md)** — guarde o cenário para o poder voltar a executar mais tarde (e em conjunto com todos os seus outros cenários) para detetar regressões após alterações futuras.

## Próximos passos

- Reveja os tipos de nós e ligações em [Nós](nodes.md).
- Veja todos os controlos da barra de ferramentas e da tela em [Barra de ferramentas e Tela](toolbar-and-canvas.md).
