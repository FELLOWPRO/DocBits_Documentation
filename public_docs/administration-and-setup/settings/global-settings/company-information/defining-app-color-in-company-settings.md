# Definindo a cor do app (App-Color)

## Visão geral

A configuração **App-Color** permite que um administrador defina a cor primária da interface do DocBits para a organização. Seu principal uso é distinguir ambientes, por exemplo um ambiente de teste, de sandbox e de produção: quando cada um tem uma aparência diferente, os usuários percebem imediatamente em qual ambiente estão trabalhando e têm menos probabilidade de executar uma ação crítica no ambiente errado.

A App-Color é um cartão da página **Aparência**. A Aparência também controla o tema de cores completo, o raio dos cantos, a densidade, a sombra e a fonte; consulte [Aparência](../../appearance.md). Esta página descreve apenas o cartão App-Color. Ele não faz mais parte da página Informações da empresa.

## Onde encontrar

Abra **Configurações → Organização e Acesso → Aparência** (somente para administradores da organização) e localize o cartão **App-Color** (*Personalize as cores e a identidade visual do aplicativo para diferentes ambientes*). O cartão fica abaixo de **Modelos** e acima de **Geral**.

## Definir a App-Color

<figure><img src="../../../../.gitbook/assets/appearance-app-color-20261207-pt.png" alt="Cartão Cor do aplicativo na página Aparência com o seletor de cores aberto"><figcaption><p>O cartão Cor do aplicativo com o seletor de cores aberto pelo ícone de conta-gotas.</p></figcaption></figure>

1. Clique no ícone de conta-gotas à direita do campo **Cor**. Um seletor de cores é aberto. Como alternativa, digite um valor hexadecimal no campo: três ou seis dígitos, com ou sem o `#` inicial (por exemplo `#2388AE` ou `2388ae`); maiúsculas e minúsculas funcionam.
2. Escolha a cor. O campo **Cor** mostra o valor hexadecimal da cor selecionada. Enquanto você digita ou escolhe, o DocBits aplica a cor ao vivo ao aplicativo na sua própria sessão do navegador, para que você possa avaliá-la na hora. Os outros usuários ainda não veem nada. Se você sair da página sem salvar, a cor anterior é restaurada.
3. Clique no botão **Salvar** na barra de cabeçalho da página Aparência. Não existe um botão separado para salvar a App-Color: o mesmo botão também salva as alterações de tema que você fez. Depois de salvar, a interface usa a nova cor.

Para voltar à cor padrão **#2388AE**, clique em **Reiniciar** no cartão App-Color. Isso apenas coloca o valor padrão no campo (o botão fica desativado enquanto o valor padrão já estiver definido); a alteração só entra em vigor quando você clicar em **Salvar**. O botão **Reiniciar tema** no cabeçalho da página não altera a App-Color; consulte [Aparência](../../appearance.md).

Se o aviso "Os temas da organização não estão disponíveis para esta organização" for exibido na página Aparência, apenas a parte do tema está bloqueada. A App-Color ainda pode ser alterada e salva.

## Escolher cores que distingam os ambientes

* Dê a cada ambiente uma cor própria e claramente diferente, por exemplo uma cor quente como amarelo ou laranja para um ambiente de teste, azul para um sandbox e a cor padrão para produção.
* Escolha cores com contraste suficiente em relação ao texto branco e aos fundos brancos. Uma cor muito clara (branco ou cinza claro) pode dificultar a leitura de botões e textos.
* Combine o esquema de cores com a sua equipe e registre-o por escrito, para que todo novo ambiente o siga.

## Páginas relacionadas

* [Aparência](../../appearance.md)
* [Informações da empresa](README.md)
