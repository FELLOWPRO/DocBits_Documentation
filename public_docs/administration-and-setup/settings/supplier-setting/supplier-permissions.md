# Permissões do Fornecedor

Os grupos de fornecedores e o mapeamento dos seus usuários para eles decidem quais dos seus colaboradores podem aceder e gerenciar quais fornecedores. Configure-os antes de convidar fornecedores, para que cada fornecedor seja tratado pelas pessoas certas desde o início.

Ambas as páginas estão em **Configurações → Configurações do fornecedor**: **Grupo de Fornecedores** e **Mapeamento de grupos de usuários e fornecedores**. Só os administradores as podem alterar.

## Grupo de Fornecedores

<figure><img src="../../../.gitbook/assets/prior-t015-pt.png" alt="Grupos de fornecedores com nomes ocultos."><figcaption><p>Grupos de fornecedores com nomes ocultos.</p></figcaption></figure>

Os grupos de fornecedores categorizam os fornecedores, por exemplo por tipo, região ou função. Um grupo é descrito por dois nomes:

| Campo | Significado |
| --- | --- |
| **Nome da API do grupo** | O nome técnico usado pelas integrações. |
| **Nome do grupo** | O nome de exibição mostrado aos usuários. |

* Clique em **+ Novo** para criar um grupo.
* Use o menu de três pontos em cada linha para editar ou excluir um grupo.

{% hint style="warning" %}
O **Nome da API do grupo** é usado pelas integrações. Verifique onde um grupo é usado antes de o renomear ou excluir.
{% endhint %}

## Mapeamento de grupos de usuários e fornecedores

<figure><img src="../../../.gitbook/assets/prior-t016-pt.png" alt="Associação de utilizadores aos grupos de fornecedores."><figcaption><p>Associação de utilizadores aos grupos de fornecedores.</p></figcaption></figure>

O mapeamento atribui os seus usuários a grupos de fornecedores. Isto controla quais colaboradores podem aceder e gerenciar quais conjuntos de fornecedores. Por exemplo, um gerente de compras pode ser mapeado para todos os grupos de fornecedores, enquanto um gerente de projeto é mapeado apenas para os grupos de fornecedores que pertencem aos seus projetos.

Cada grupo é mostrado como uma seção expansível que lista os usuários atribuídos com uma contagem de membros.

* Clique em **+ Novo** dentro de um grupo para adicionar um mapeamento de usuário.
* Use o menu de três pontos para remover um mapeamento.

Se um usuário não consegue ver os fornecedores pelos quais é responsável, verifique se está mapeado para o grupo de fornecedores correspondente.

**Guias relacionados** · [Configuração do Fornecedor](README.md)
