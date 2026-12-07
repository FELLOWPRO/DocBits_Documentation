# Resolução de Problemas Comuns

| Sintoma | Causa provável e o que fazer |
| --- | --- |
| **Configurar** não salva o fornecedor de identidade. | Não foi selecionado nenhum arquivo de metadados. Selecione primeiro o XML do fornecedor de identidade com **Importar**; um ID do tenant sozinho não é suficiente. |
| A configuração é aceita, mas o início de sessão falha. | Pode ter carregado os metadados do provedor de serviços do DocBits em vez dos metadados do fornecedor de identidade. Exporte o XML do seu fornecedor de identidade e importe esse arquivo. |
| O fornecedor de identidade rejeita o pedido. | Compare o ID da entidade, a URL do SSO (URL do consumidor de asserções) e a URL SLO no fornecedor de identidade com os valores em **Configurações do provedor de serviços SSO**. Cada endereço tem de estar completo, incluindo esquema, host e caminho. |
| O início de sessão funciona, mas o usuário aparece na organização errada ou tem o acesso errado. | Verifique se o e-mail do usuário no fornecedor de identidade corresponde ao usuário do DocBits e verifique a atribuição do usuário no fornecedor de identidade. |
| O SSO funcionava e deixou de funcionar. | O certificado ou os metadados do fornecedor de identidade podem ter expirado ou sido renovados. Exporte os metadados atuais e importe-os novamente. |
| O fim de sessão não termina a sessão noutras aplicações. | O Single Log-Out só funciona quando o fornecedor de identidade e o DocBits o suportam e o têm configurado. |

Se não conseguir encontrar a causa, mantenha a sua sessão de administrador, anote a hora do início de sessão falhado e o usuário, e contacte o suporte do DocBits ou o administrador do seu fornecedor de identidade.

Consulte [Configurar o início de sessão único (SSO)](configuring-single-sign-on-sso/README.md) para os guias de configuração.
