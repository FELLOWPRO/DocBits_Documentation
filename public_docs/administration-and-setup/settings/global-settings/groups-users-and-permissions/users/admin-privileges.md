# Funções de Administrador e Administrador do sistema

O DocBits tem duas funções de administrador, definidas por usuário na página [Usuários](README.md) (**Configurações → Organização e Acesso → Usuários**): **Administrador** e **Administrador do sistema**. Esta página explica a diferença para que atribua a função certa à conta certa.

## Administrador vs administrador do sistema

Parecem semelhantes, mas desempenham tarefas diferentes.

### Administrador — uma pessoa que gerencia a sua organização

Um **Administrador** é uma pessoa real da sua equipe que tem permissão para gerenciar o DocBits. Os administradores podem:

* Abrir todas as áreas de **Configurações** e alterar o funcionamento da sua organização.
* Adicionar novos usuários, editá-los, ativá-los ou desativá-los e decidir quem mais se torna administrador.
* Configurar grupos, permissões, integrações e workflows.

Pode ter **tantos administradores quantos precisar** e pode atribuir ou retirar a função de administrador a qualquer usuário a qualquer momento. A maioria dos administradores da sua equipe é deste tipo.

### Administrador do sistema — a conta que o DocBits usa para trabalhar sozinho

Um **Administrador do sistema** é **uma conta especial por organização** que o DocBits usa para ações que acontecem **automaticamente, sem que alguém clique num botão** — por exemplo, quando documentos são importados de e-mail, exportados para outro sistema ou transmitidos por um serviço ligado em segundo plano.

Pense nela como a conta «robô» da organização. Quando o sistema faz algo por conta própria, fá-lo **como administrador do sistema**, para que a atividade automática seja fácil de reconhecer e não se misture com o trabalho dos membros reais da sua equipe.

Um administrador do sistema é especial de três formas:

* **É sempre também administrador.** Escolher Administrador do sistema concede automaticamente a essa conta todos os direitos de administrador.
* **Só existe um por organização.** Depois de existir um administrador do sistema, não é possível marcar outro usuário como administrador do sistema.
* **Pode defini-lo ao adicionar o usuário ou mais tarde.** Marque **Administrador do sistema** na caixa de diálogo **Adicionar usuário** ou **Editar usuário**. Se a organização já tiver um administrador do sistema, o DocBits recusa um segundo; desmarque primeiro a caixa no administrador do sistema atual. Não pode alterar o estado de administrador do sistema da sua própria conta.

> **Recomendação:** crie uma conta dedicada para este fim — por exemplo `system@your-company.com` — e marque-a como administrador do sistema. Assim, tudo o que o DocBits faz automaticamente aparece claramente como **Administrador do sistema** nos seus registros e no histórico dos documentos, separado dos seus usuários reais.

### Em resumo

| | Administrador | Administrador do sistema |
|---|---|---|
| Acesso total para gerenciar a organização | Sim | Sim |
| Quantos pode ter | Tantos quantos precisar | Apenas um |
| Pode ser alterado depois de o usuário ser criado | Sim, a qualquer momento | Sim, na caixa de diálogo Editar usuário (não para a sua própria conta) |
| Usado para ações automáticas em segundo plano | Não | Sim |
| Tem sempre direitos de administrador | — | Sim |

## Recomendações

* **Mantenha pequeno o número de administradores.** Atribua direitos de administrador apenas a quem realmente gerencia a organização. Os administradores podem abrir todas as configurações, por isso cada administrador adicional é um risco adicional. Reveja de vez em quando a coluna **Administrador** na página Usuários.
* **Proteja as contas de administrador com um segundo fator.** Use a [autenticação de dois fatores](../../company-information/two-factor-authentication.md) para que uma senha roubada, por si só, não seja suficiente.
* **Use uma conta dedicada de administrador do sistema** (por exemplo `system@your-company.com`) e não a use para o trabalho diário.
* **Reveja o que os administradores fizeram.** A [Auditoria de acesso](../../../log-settings/access-audit.md) regista as ações de criação, atualização e exclusão na sua organização; a aba **Sign-ins** de [Activity & Audit](login-analytics.md) mostra quando as pessoas iniciaram sessão e que tentativas falharam.
