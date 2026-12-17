# Assistente de Configurações: o que o chat pode fazer

O chat do [Assistente de Configurações](README.md) responde a perguntas sobre as suas configurações, avisa-o quando uma importação deixa de funcionar e, com a sua confirmação, altera uma configuração por você. Poupa-lhe a procura no menu Configurações quando você sabe **o que** quer mas não **onde** fica a configuração, ou quando se pergunta **por que** algo não acontece.

{% hint style="warning" %}
O assistente pode alterar configurações da sua organização em produção, incluindo desligar tipos de documento e excluir um campo ou uma conexão de importação. Nunca altera nada por conta própria: você vê sempre uma pré-visualização e confirma primeiro. Leia a pré-visualização com atenção, em especial os valores **atual → proposto**. Consulte [Alterar configurações com segurança](#alterar-configuracoes-com-seguranca).
{% endhint %}

## O que ele pode fazer

| Você quer… | Exemplo | O que obtém |
|---|---|---|
| Encontrar uma configuração | «Onde encontro as configurações de importação de e-mail?» | O caminho (por exemplo Configurações / Importar) e um botão **Configuração aberta** que salta para a configuração e a realça |
| Compreender uma configuração | «Como faço para ativar a detecção de código de barras?» | Uma breve explicação de cada configuração correspondente: quando ligar, quando deixar desligada |
| Verificar a sua configuração | «Por que a correspondência de pedidos de compra não está ativa?» | O valor atual de cada configuração relacionada na sua organização (**Atual: Ativo** ou **Atual: Inativo**) e qual delas o bloqueia |
| Detetar uma importação com falha | Um cartão vermelho no topo do painel | Que caixa de correio ou conexão FTP falha, quantas vezes e um motivo provável |
| Alterar uma configuração com segurança | **Desligar** numa caixa de correio com falha num cartão de deteção | Uma pré-visualização da alteração. Nada é salvo até você confirmar. |
| Conhecer uma página | **Watch video explanation** | Um vídeo curto sobre a página em que está (apenas páginas selecionadas) |

## Fazer perguntas

Escreva uma pergunta no campo na parte inferior («Faça uma pergunta sobre suas configurações…») e prima **Enter**. O assistente mostra o que está a fazer («Lendo a configuração…», «Pesquisando documentação…», «Escrevendo a resposta…») e você pode interrompê-lo a qualquer momento com **Parar**.

Quando você abre o painel numa página de configurações, ele cumprimenta-o para **essa página** e oferece três perguntas adequadas. Clique numa pergunta e ela é enviada de imediato. Durante uma conversa, o chip **Ajuda com esta página** permanece em baixo e pergunta «O que posso configurar nesta página?».

| Página | Perguntas de exemplo |
|---|---|
| Informações da empresa | «Como faço para alterar o endereço da nossa empresa?», «Onde carrego o nosso logotipo?», «Quais domínios estão registrados para a nossa organização?» |
| Importar | «A importação de e-mail está ativa para nós?», «Para que endereço de e-mail enviamos documentos?», «Como configuro uma importação FTP ou SFTP?» |
| Classificar e extrair | «Que modelo de IA é usado para a extração?», «A divisão de documentos por código de barras está ativa para nós?», «Posso usar um modelo de IA diferente para um fornecedor?» |
| Usuários | «Como convido um novo usuário?», «Como torno um usuário administrador?», «Como desativo um usuário?» |
| Visão geral das configurações | «Como faço para ativar a detecção de código de barras?», «Por que a correspondência de pedidos de compra não está ativa?», «Onde encontro as configurações de importação de e-mail?» |

### Escolher um especialista

O botão ao lado do campo da pergunta mostra **Automatic** até escolher um especialista. Clique nele para abrir **Choose an expert**:

| Especialista | Cobre |
|---|---|
| Automatic | Com base na sua pergunta |
| DocBits Table Expert | Linhas, colunas e treino |
| PO-Matching | Pedidos de compra e receções |
| Export | Erros, mapeamento e Infor IDM |
| Touchless & readiness | Reduzir os passos manuais |
| Rules & scripts | Conceber e testar a validação |
| Document types & fields | Reconhecimento, layout e campos obrigatórios |

Escolha um especialista quando já sabe qual é a área da sua pergunta; com **Automatic** o assistente decide a partir da sua pergunta. Enquanto um especialista está selecionado e a conversa está vazia, o painel apresenta uma pergunta sugerida para esse especialista. O especialista permanece selecionado para as perguntas que envia até voltar a **Automatic** ou iniciar uma nova conversa. Enquanto uma resposta está a ser gerada, o seletor não está disponível.

### Exemplo: encontrar uma configuração

Você pergunta **«Como faço para alterar o endereço da nossa empresa?»**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-pt.png" alt="O assistente responde com o caminho para o endereço da empresa e um botão Configuração aberta"><figcaption><p>A resposta indica o local; o cartão dá o caminho exato e um botão <strong>Configuração aberta</strong>.</p></figcaption></figure>

Clique em **Configuração aberta**: o DocBits abre a página, desloca-se até à configuração e realça-a durante alguns segundos.

### Exemplo: compreender uma configuração com vários nomes

Você pergunta **«Como faço para ativar a detecção de código de barras?»**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-pt.png" alt="O assistente explica as três configurações de código de barras e quando ativar cada uma"><figcaption><p>Quando uma palavra se aplica a várias configurações, o assistente lista cada uma com <strong>Enable when</strong> e <strong>Leave off when</strong>.</p></figcaption></figure>

«Detecção de código de barras» pode significar três configurações diferentes, por isso o assistente pergunta _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ e explica cada uma:

* **QR Code Extraction**: lê automaticamente códigos de barras e códigos QR suportados durante o processamento. Ative-a quando os seus documentos têm códigos úteis.
* **Atribuição de código de barras**: permite que um revisor atribua manualmente valores de código de barras decodificados a campos durante a validação. Precisa de que a extração detete primeiro o código e não torna o processamento autónomo (touchless).
* **Split Document on Barcode**: divide um arquivo carregado em documentos separados nas páginas separadoras. Use-a apenas quando os códigos separadores forem fiáveis.

### Exemplo: descobrir por que algo não acontece

Você pergunta **«Por que a correspondência de pedidos de compra não está ativa?»**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching.png" alt="O assistente mostra o valor atual de cada configuração de PO Matching"><figcaption><p>Numa pergunta do tipo «por quê», o assistente lê a sua configuração e mostra cada configuração com o seu valor <strong>Atual</strong>.</p></figcaption></figure>

Neste exemplo, o PO Matching está **Ativo** para os quatro tipos de documento e a configuração **Exportação automática se o pedido de compra corresponder 100%** está **Inativa**, por isso a correspondência e a exportação automáticas não são executadas. Cada cartão mostra **Atual: Ativo / Inativo** e um botão **Configuração aberta**, para que possa corrigir de imediato. Para as regras de correspondência e as tolerâncias, consulte [Regras de Correspondência de Pedidos de Compra](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Para ver por que os documentos de um fornecedor não correspondem, abra [Touchless Intelligence: diagnóstico de correspondência de PO](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Exemplo: regras de validação personalizadas

Em **Configurações → Tipos de documentos → Regras de Validação Personalizadas**, o painel sugere perguntas para essa página, como **Que regras de validação existem para este tipo de documento?** e **O que acontece quando uma regra de validação falha?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-pt.png" alt="A página Regras de Validação Personalizadas com a lista de regras ao centro e o Assistente de Configurações com três perguntas sugeridas à direita"><figcaption><p>A página <strong>Regras de Validação Personalizadas</strong> com o assistente à direita.</p></figcaption></figure>

Use o assistente aqui para encontrar a configuração certa e para saber o que uma regra faz. Para criar ou alterar uma regra, trabalhe na própria página: consulte [Regras de Validação Personalizadas](../global-settings/document-types/custom-validation-rules.md) e [Duplicar uma regra de validação personalizada](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Não confunda **Regras de Validação Personalizadas** (regras para os campos de um tipo de documento) com **Validação de faturas eletrônicas** (a verificação de arquivos XRechnung, ZUGFeRD e Factur-X).

### Ligações e capturas de tela nas respostas

* As respostas podem conter ligações **Ver documentação**. Apontam apenas para docs.docbits.com e abrem num novo separador. Aparecem quando a pesquisa na documentação está disponível para o seu ambiente.
* As respostas podem mostrar **capturas de tela** da documentação. Clique numa miniatura para a ampliar.
* **Copiar resposta** (o pequeno ícone de cópia junto a uma resposta) copia o texto.

Se uma pergunta estiver fora da área de configurações, ou o assistente não encontrar nada sobre ela nas informações do DocBits de que dispõe, diz-o (_I can't find anything about … in the DocBits information available here_) e liga à página mais próxima. Não adivinha.

## Deteções: o assistente avisa-o

Quando algo na sua configuração deixou de funcionar, aparece um **cartão vermelho** no topo do painel. Você não precisa de perguntar. O assistente verifica novamente sempre que você abre o painel e sempre que volta ao separador do navegador.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-pt.png" alt="Um cartão de deteção expandido que mostra uma caixa de correio desligada após três tentativas falhadas"><figcaption><p>Uma deteção expandida: a caixa de correio, o seu estado (<strong>Desligado</strong>), o número de tentativas falhadas e o motivo.</p></figcaption></figure>

Existem atualmente duas verificações:

| Verificação | Título do cartão | O que conta |
|---|---|---|
| Importação de e-mail | «Importação de e-mail: caixa de correio 1 afetada» | Caixas de correio com inícios de sessão falhados |
| Importação FTP | «Importação FTP: 2 conexões afetadas» | Conexões com tentativas de conexão ou de início de sessão falhadas |

Cada cartão tem três botões:

* **Mostrar erros** (depois **Esconder**) lista até dez caixas de correio ou conexões afetadas com o estado (**Desligado** ou **Tentando novamente**), o número de tentativas falhadas e o motivo.
* **Abra as configurações de importação** abre **Configurações → Importar**.
* **Me ajude a resolver isso** inicia um chat em que o assistente o acompanha pelo motivo.

A linha de resumo indica a gravidade: _Desativado: nada está sendo importado daqui._ significa que nada chega; _Ainda está sendo tentado, mas as importações provavelmente estão falhando._ significa que o DocBits continua a tentar, mas o início de sessão não funciona; uma mistura dos dois é mostrada, por exemplo, como _1 desligado, 2 ainda está sendo tentado novamente._

### Motivos que pode ver

| Motivo apresentado | O que fazer |
|---|---|
| O login foi bloqueado por política (por exemplo, autenticação básica desativada ou é necessária uma senha de aplicativo/MFA) | Peça ao administrador do e-mail uma senha de aplicativo ou mude a caixa de correio para autenticação moderna |
| Acesso rejeitado (verifique o nome de usuário e a senha) | A senha mudou. Introduza a nova nas configurações de importação |
| Caixa de correio ou caminho não encontrado | A caixa de correio foi renomeada ou excluída. Verifique o endereço ou a pasta |
| Servidor inacessível | Verifique o nome do servidor e o seu firewall |
| Tempo limite excedido ao conectar | O servidor está lento ou bloqueado. Tente novamente mais tarde |
| Falha na conexão de certificado ou TLS | Verifique a configuração de criptografia e o certificado do servidor |
| Não foi possível determinar o motivo | Abra as configurações de importação e teste a conexão |

### Desligar ou excluir uma conexão com falha

Numa linha expandida pode usar **Desligar** (mostrado apenas enquanto a conexão está ligada) ou **Excluir**. Ambos pedem confirmação primeiro. Depois de **Desligar**, aparece uma linha de resultado com um botão **Desfazer**. **Excluir é permanente**: _A ação será removida permanentemente e não poderá ser desfeita_, e a linha de resultado não tem **Desfazer**. Se outra pessoa alterou a caixa de correio entretanto, você vê _Esta caixa de correio foi alterada entretanto. Por favor, verifique-a e tente novamente._ e nada é alterado.

## Alterar configurações com segurança

O assistente nunca altera nada por conta própria. Cada alteração segue os mesmos passos:

1. **Pré-visualização**: você vê a configuração, o seu âmbito (**Organização**) e o valor **atual → proposto**. Nada é salvo ainda.
2. **A sua confirmação**: você clica em **Confirmar** (ou **Sim**). Só um administrador da organização pode fazê-lo.
3. **Linha de resultado**: o chat mostra **Alterado: (configuração) → (valor)**.
4. **Desfazer**: quando uma alteração pode ser desfeita, um botão com contagem decrescente (por exemplo «14 minutos restantes») permite revertê-la nos 15 minutos seguintes. A alteração também fica registada no log.

Se o valor mudou desde que você abriu a caixa de diálogo, você vê _Essa configuração foi alterada desde que você abriu esta caixa de diálogo. Visualize-a novamente._ e nada é aplicado.

**Exemplo (ilustrativo).** Um cartão de recomendação para **Exportação automática se o pedido de compra corresponder 100%** mostra um botão **Aplicar** junto a **Configuração aberta**. Você clica em **Aplicar**; a caixa de diálogo **Aplicar esta alteração?** mostra _Atual: Inativo → Proposto: Ativo_; você clica em **Confirmar**; aparece **Configuração atualizada.** com um botão **Desfazer**. Os cartões sem botão **Aplicar** servem apenas para navegação: use **Configuração aberta** e altere você mesmo o valor.

### O que o assistente pode alterar

| Alteração | Pedido de exemplo (ilustrativo) |
|---|---|
| Uma única configuração da organização (**Aplicar** numa recomendação) | «Ligue a correspondência e a exportação automáticas de PO» |
| Ligar ou desligar tipos de documento | «Desative o tipo de documento Nota de entrega» |
| Renomear um grupo de acesso | «Renomeie o grupo Compradores para Compras» |
| Modo de pesquisa de um campo de consulta (Automático ou Manual) | «Pesquise fornecedores manualmente em vez de automaticamente» |
| Excluir um campo | «Exclua o campo Centro de custo» |
| Criar uma regra de validação inativa a partir de um catálogo | Abra **Regras de Validação Personalizadas** e descreva a verificação |
| Criar uma regra de transformação inativa | «Crie uma regra que remova os hífenes do NIF do fornecedor» |
| Desligar ou excluir uma conexão de importação | Use os botões no cartão de deteção |

Desligar um tipo de documento, excluir um campo e excluir uma conexão de importação afetam o processamento em produção. Verifique a pré-visualização duas vezes. Excluir uma conexão de importação não pode ser desfeito e, nas outras alterações, não parta do princípio de que **Desfazer** é oferecido.

### Rascunhos de regras

Se você pedir uma **regra de transformação**, o assistente mostra primeiro uma **Prévia da regra**: o nome da regra e uma frase simples («Remover hífenes do NIF do fornecedor»), o alvo (campo de cabeçalho, coluna de uma tabela, linhas de uma tabela, atributo do documento) e um teste em documentos de amostra, por exemplo **Aplica-se a 4 de 5 amostras** (os números são um exemplo), com cada documento marcado como **Aplica-se**, **Não se aplica** ou **Aplica-se, sem alterações.**

Com **Criar regra** você salva-a. A regra é criada **inativa**: você ativa-a depois de a verificar. Pode desfazer a criação durante 15 minutos; depois disso, exclua a regra na lista de regras.

## Explicações em vídeo

Em páginas selecionadas (atualmente **Layouts**, **Usuários** e **Suborganizações**), o assistente oferece **Watch video explanation**. O vídeo é reproduzido no painel, tem legendas e uma transcrição (**Show transcript**) e usa o seu idioma quando existe uma versão.

## Limites e mensagens

Uma pergunta pode ter até 4000 caracteres, uma conversa guarda as últimas 50 interações no seu navegador e podem ser criadas no máximo 10 regras por hora através do assistente.

| Mensagem | Significado |
|---|---|
| Muitas solicitações. Aguarde um momento. | Você enviou muitas perguntas rapidamente. **Tentar novamente** fica ativo após uma breve espera. |
| Disponível apenas para administradores. | A sua conta não é de administrador da organização. |
| O assistente está temporariamente indisponível. | Tente novamente dentro de alguns minutos. |
| O assistente está demorando muito para responder. | A resposta não começou a tempo. Clique em **Tentar novamente**. |
| Algo deu errado. Por favor, tente novamente. | Um erro geral. O **ID do erro** pode ser copiado para o suporte. |
| O assistente está sendo configurado. | A funcionalidade ainda não está disponível no seu ambiente. |
| Você mudou de organização — esta resposta não se aplica mais aqui. | Você mudou de organização enquanto uma resposta ou uma alteração estava aberta. |

## Dicas

* Pergunte **uma coisa de cada vez**. «Onde está a importação de e-mail e está ligada?» funciona melhor como duas perguntas.
* Diga **o que quer alcançar**, não o nome de uma configuração. «Quero que as faturas sejam exportadas sem que ninguém as veja» encontra as configurações certas.
* Não tem a certeza? Use **Configuração aberta** e olhe para a página.

## Páginas relacionadas

* [Assistente de Configurações](README.md)
* [Painel de Análises](../../analytics-dashboard.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**Como verifico uma proposta de alteração?** · [Operação e entrega](../../../practice/50-cases.md#set-9) · [Administração da organização · alterar a extração de códigos QR](../../../practice/50-cases.md#chat-5)
