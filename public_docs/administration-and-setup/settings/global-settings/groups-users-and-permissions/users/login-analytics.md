# Sign-ins (Activity & Audit)

A aba **Logins** mostra aos administradores quando as pessoas iniciaram sessão no DocBits, como o fizeram e que tentativas falharam. Substitui a antiga página Análise de Logins; o endereço antigo `/settings/login-analytics` abre esta aba.

> **Acesso:** abra **Configurações → Sistema e Administração → Atividade e Auditoria** com uma conta de administrador e escolha a aba **Logins**. Para o último login de um único usuário, a página [Usuários](README.md) é suficiente.

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-pt.png" alt="Página Atividade e Auditoria com a aba Logins aberta, com o gráfico Acessos diários e a tabela de logins; os nomes dos usuários são marcadores de posição"><figcaption><p>A aba de logins com o gráfico e a tabela. Os nomes dos usuários são marcadores de posição.</p></figcaption></figure>

## Encontrar logins

| Controle | O que faz |
|---|---|
| **Search** | Encontra os logins de uma pessoa. Introduza pelo menos dois caracteres. |
| **Period** | Limita a lista aos últimos 7, 30 ou 90 dias (padrão: 30). Períodos mais longos só são oferecidos se o ambiente guardar esse histórico. |
| **Result** | Mostra apenas logins **Successful** ou apenas **Failed**; sem escolha, são mostrados ambos. |
| **Refresh** | Carrega a lista novamente. |

## Gráfico e resumo

Acima da tabela, um gráfico mostra os logins bem-sucedidos e falhados ao longo do período selecionado, com uma frase que resume o período (número de logins e de pessoas distintas). Se existirem tentativas falhadas, a frase liga a elas para que possa filtrar a lista com um clique.

## Tabela

| Coluna | Significado |
|---|---|
| **User** | A pessoa que iniciou sessão. |
| **When** | Data e hora da tentativa. |
| **Method** | Como a pessoa iniciou sessão: senha, SAML, Microsoft, Google ou outro. |
| **Result** | **Successful** ou **Failed**. Tentativas falhadas repetidas em sequência são mostradas como uma única entrada com o seu número. |
| **Reason** | Para tentativas falhadas, o motivo, por exemplo uma senha errada. |
| **Browser · Device** | O navegador e o tipo de dispositivo (computador, tablet ou telemóvel). |

User, When, Method e Result podem ser ordenados clicando no cabeçalho. A tabela mostra 10, 25 ou 50 entradas por página.

As contas e os seus direitos são alterados na página [Usuários](README.md). Para saber quem criou, alterou ou excluiu recursos, consulte a [Auditoria de acesso](../../../log-settings/access-audit.md).
