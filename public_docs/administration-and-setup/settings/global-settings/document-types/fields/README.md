# Campos

A página **Configurações de campos** de um tipo de documento lista todos os campos que o DocBits extrai ou armazena para esse tipo. Aqui você decide quais campos a validação exige e quanta confiança de reconhecimento cada um precisa ter. Abra a página no cartão do tipo de documento: **Configurações → Processamento de documentos → Tipos de documentos** e, em seguida, **Campos** no cartão.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-pt.png" alt="Página Configurações de campo do tipo de documento Fatura: controles deslizantes OCR e Pontuação de correspondência e o botão Restaurar padrões no topo, abaixo o grupo Detalhes da fatura com uma linha por campo e as colunas Obrigatório, Somente leitura, Escondido, Forçar validação, Conta como correção, Usar IA, OCR, Pontuação e Fórmula"><figcaption><p>A página <strong>Configurações de campo</strong> do tipo de documento Fatura. Os interruptores e limites de uma linha aplicam-se somente a esse campo.</p></figcaption></figure>

## Visão geral

Cada campo pode ser ajustado para otimizar a precisão e a eficiência da captura e da validação de dados. Uma alteração nesta página vale apenas para o tipo de documento; os outros tipos de documentos mantêm as suas próprias configurações de campos. Para saber quando e por que alterar as configurações de campos, veja [Propósito e uso](purpose-and-use.md).

## O que a página controla

* **Configurações de reconhecimento**: os controles deslizantes **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA** no topo gravam o seu valor nas células **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA** de **todas** as linhas de campos do tipo de documento de uma só vez (os controles mostram o maior valor encontrado nas linhas). Depois, você pode alterar o valor de campos individuais na própria linha.
* **Restaurar padrões** (botão vermelho): redefine **todas** as configurações de campos deste tipo de documento, não apenas os controles deslizantes: Obrigatório, Somente leitura, Escondido, Forçar validação, os limites, nomes de exibição alterados, Usar IA e Counts as correction. Os campos e grupos que você criou são mantidos. O efeito é imediato, sem confirmação e sem **Salvar configurações**; por isso, use-o somente quando pretender descartar todas as alterações do tipo de documento.
* **Grupos de campos**: os campos são agrupados por área do documento, como *Detalhes da fatura*, *Detalhes do pagamento* e *Pedido de compra*. **Criar campo** no cabeçalho de um grupo adiciona um campo a esse grupo. **Criar novo grupo** pede um **Nome** (sem espaços) e um **Título** e cria o grupo imediatamente. Um grupo criado por você pode ser excluído com o ícone de lixeira no seu cabeçalho; os grupos padrão são bloqueados.
* **Pesquisar por nome**: filtra a lista enquanto você digita; corresponde ao nome de exibição, ao nome técnico e ao título do grupo.
* **Salvar configurações**: grava as alterações feitas nas linhas de campos (interruptores, limites, nomes de exibição). Criar um campo ou um grupo é salvo imediatamente e não precisa dele; **Restaurar padrões** também é aplicado imediatamente.
* **Configurações de dados mestre**: abre os dados mestre de consulta do tipo de documento.

## As colunas de uma linha de campo

* **Campos**: um campo de entrada com o nome que os usuários veem (o nome de exibição), com o nome técnico do campo em letras pequenas. Você pode editar o nome de exibição diretamente na linha e salvá-lo com **Salvar configurações**. O nome técnico e o tipo de dados não podem ser alterados.
* **OBRIGATÓRIO**: o documento não pode concluir a validação enquanto o campo estiver vazio.
* **Somente leitura**: o valor é exibido, mas não pode ser editado durante a validação.
* **Escondido**: o campo não é exibido na interface. Ativá-lo também desativa **Obrigatório** e **FORÇAR VALIDAÇÃO** na linha e bloqueia ambas as caixas de seleção.
* **FORÇAR VALIDAÇÃO**: o valor deve passar pelas regras de validação do campo antes que o documento possa ser validado.
* **COUNTS AS CORRECTION**: quando desativado, uma alteração do valor deste campo não é contada como correção manual na taxa de processamento sem toque (touchless). Deixe ativado para os campos normais.
* **Usar IA**: define se a extração por IA preenche o campo. **Padrão** mantém o comportamento integrado do campo; **Sim** e **Não** forçam o comportamento para este campo. O final de cada opção (**solicitado** / **não solicitado**) indica o que a extração faz atualmente com o campo.
* **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA**: limites para este campo individual. As linhas sempre têm um valor (50, salvo alteração); não existe o comportamento "vazio significa usar o controle deslizante".
* Os ícones no fim da linha: o ícone de lixeira exclui um campo criado por você (os campos padrão são bloqueados; você confirma a pergunta de segurança), outro ícone abre **Atualizar chave de tradução** para o rótulo do campo, e o ícone de informação mostra uma dica.

A caixa de seleção no cabeçalho das colunas **OBRIGATÓRIO**, **Somente leitura**, **Escondido** e **FORÇAR VALIDAÇÃO** ativa ou desativa essa coluna para todos os campos do tipo de documento de uma só vez. Se algumas configurações não puderem ser aplicadas, uma mensagem pede que você revise as linhas.

## Editar um campo

Não existe uma caixa de diálogo de edição para um campo existente. Altere o nome de exibição na célula **Campos** da linha, altere os interruptores e limites na mesma linha e clique em **Salvar configurações**. O nome e o tipo de dados de um campo existente não podem ser alterados; para obter outro nome ou tipo, crie um novo campo.

Para mover campos para outro grupo, marque-os na primeira coluna e escolha **Reatribuir Grupo de Campo** no menu do cabeçalho da tabela; depois, selecione o grupo de destino.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-pt.png" alt="Configurações de campo com a lista Usar IA da linha Número da fatura aberta, com Padrão solicitado, Sim solicitado e Não não solicitado"><figcaption><p>A lista <strong>Usar IA</strong> de uma linha de campo oferece <strong>Padrão</strong>, <strong>Sim</strong> e <strong>Não</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-pt.png" alt="Caixa de diálogo Atualizar chave de tradução do campo invoice_id com Nome do campo, Título e Chave de tradução e os botões Voltar e Atualizar"><figcaption><p>O ícone de tradução no fim da linha abre <strong>Atualizar chave de tradução</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-reassign-group-20261207-pt.png" alt="Caixa de diálogo Reassign Fields Group com a lista Select Group e os botões Voltar e Salvar"><figcaption><p><strong>Reatribuir Grupo de Campo</strong> move os campos marcados para outro grupo. A caixa de diálogo ainda aparece com o título em inglês.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-pt.png" alt="Caixa de diálogo Detalhes do tipo de documento para um novo grupo de campos com Nome, Título, Cancelar e Salvar"><figcaption><p><strong>Criar novo grupo</strong> pede um nome sem espaços e um título.</p></figcaption></figure>

## Tipos de documentos com subtipos

Aberta para um subtipo, a página mostra uma segunda aba com o nome do tipo de documento pai e terminada em **Fields (ReadOnly)**, que lista, para consulta, os campos herdados do tipo de documento pai; eles são alterados no tipo de documento pai.

{% hint style="info" %}
Adicionar um campo, incluindo um campo que carrega um encargo, é descrito passo a passo em [Novos campos com encargos](new-fields-with-charges.md). A própria caixa de diálogo é tratada em [Adicionar e editar campos](adding-and-editing-fields.md).
{% endhint %}

## Recomendações

* Marque como **Obrigatório** somente os campos de que você realmente precisa a jusante, por exemplo para a exportação. Todo campo obrigatório bloqueia a validação enquanto estiver vazio.
* Use **Forçar validação** apenas para valores críticos, como montantes. Cada campo forçado adiciona uma verificação manual a cada documento.
* Mantenha os valores de OCR e PONTUAÇÃO DE CORRESPONDÊNCIA em 50 até perceber um padrão de avisos desnecessários ou perdidos; depois, altere os limites apenas nas linhas dos campos afetados. Mover um controle deslizante sobrescreve o valor de todas as linhas de campos.
* Teste cada alteração com alguns documentos reais do tipo de documento antes de confiar nela. Em um ambiente de cliente, faça primeiro a alteração em uma organização de teste.
* Se algo não se comportar como esperado, veja [Resolução de problemas](troubleshooting-2.md).
