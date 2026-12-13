# Appearance

O **Appearance** permite a um administrador dar à cópia do DocBits da organização um aspeto próprio: a cor principal da aplicação, um tema de cores para o modo claro e escuro, o raio dos cantos, a densidade, as sombras e o tipo de letra. Todos os membros da organização veem o resultado após o próximo carregamento da página. Nunca altera o layout nem o que uma funcionalidade faz, apenas a forma como é desenhada.

> **Acesso:** o Appearance é uma página exclusiva para administradores. Abra **Settings → Organization & Access → Appearance**.

## Quem pode alterá-lo

Apenas os administradores da organização podem abrir a página e guardar ou repor um tema. Todos os outros membros da organização veem apenas o resultado.

## Estrutura da página

A barra de cabeçalho, no canto superior direito, tem quatro botões que se aplicam à página inteira:

| Botão | O que faz |
|---|---|
| **Import JSON** | Carrega um ficheiro de tema (`.json`) no editor. Nada é guardado até clicar em **Save**. |
| **Export** | Descarrega o tema atualmente apresentado no editor como ficheiro `.json`. Fica desativado enquanto o tema tiver um erro (por exemplo, uma linha de substituição inválida). |
| **Reset theme** | Remove o tema da organização guardado, após uma confirmação. Fica desativado enquanto não existir um tema guardado para a organização. |
| **Save** | Guarda a página: a App-Color e o tema num único passo. Fica desativado até algo ter mudado. |

Por baixo do cabeçalho, a página mostra os cartões seguintes, de cima para baixo. Em ecrãs largos (1280 px ou mais) ficam numa coluna à esquerda e o **Preview** permanece visível à direita; em ecrãs mais estreitos, a pré-visualização passa para baixo dos cartões.

| Cartão | O que contém |
|---|---|
| **Templates** | Três temas iniciais prontos a usar (DocBits Default, Christmas, Purple Glossy). **Apply** carrega um no editor (ainda não guardado); **Download** guarda o respetivo ficheiro `.json`. |
| **App-Color** | A cor principal da interface, usada, por exemplo, para distinguir os ambientes de teste, sandbox e produção. Consulte [Definir a App-Color](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **General** | Nome do tema (até 64 caracteres), **Font**, **Corner radius**, **Density** e **Shadow**. |
| **Colours** | Separadores **Light** e **Dark** com um campo de cor por cor, agrupadas em Surfaces, Brand, Neutrals, Status, Charts e, quando existir, Other. Uma lista **Derived colours** recolhida e só de leitura mostra as cores que o DocBits calcula a partir das anteriores (estados de hover, anéis de foco e semelhantes). |
| **Advanced overrides** | Uma linha `--token: value` por entrada, para o caso raro de os controlos acima não serem suficientes. |

Um único **Save** abrange todos os cartões. Não existe um botão de guardar separado para a App-Color.

<figure><img src="../../.gitbook/assets/appearance-page-20261207-pt.png" alt="Página Aparência com a barra de cabeçalho, os cartões Modelos, Cor do aplicativo, Em geral e Cores e o painel Visualização"><figcaption><p>A página Aparência: barra de cabeçalho com Importar JSON, Exportar, Redefinir tema e Salvar, os cartões à esquerda e a Visualização à direita.</p></figcaption></figure>

{% hint style="warning" %}
**Os temas da organização não estão disponíveis para esta organização.** Se a página mostrar este aviso, o serviço de temas não responde para a sua organização, o que acontece quando a organização não está no [canal de lançamento](global-settings/company-information/README.md) Nova. Aplicar modelos, guardar e repor o tema ficam então desativados e o tema predefinido do DocBits continua ativo. O cartão App-Color continua a funcionar e ainda pode ser guardado.
{% endhint %}

### Alterar cores

Cada cor tem uma amostra (clique nela para abrir o seletor de cores do navegador) e ao lado um campo hexadecimal onde pode escrever ou colar. Deixe uma cor vazia para manter a predefinição do DocBits para essa cor: o campo mostra a predefinição como marcador de posição e a amostra tem um contorno tracejado enquanto estiver vazia. O botão de limpar ao lado de um campo volta a esvaziá-lo. Alterne entre os separadores **Light** / **Dark** para definir o outro modo; uma cor que não definir para o modo escuro mantém a sua própria predefinição do DocBits para escuro e não copia o valor claro.

<figure><img src="../../.gitbook/assets/appearance-colours-dark-20261207-pt.png" alt="Cartão Cores no separador Escuro ao lado da Visualização"><figcaption><p>O cartão Cores no separador Escuro. A Visualização mostra o resultado no modo escuro.</p></figcaption></figure>

{% hint style="info" %}
As cores são introduzidas em hexadecimal: `#rrggbb` ou `#rrggbbaa` (com alfa). Nomes e valores `rgb()` não são aceites, embora a mensagem de erro do campo mencione `rgb()`.
{% endhint %}

### Raio dos cantos, densidade, sombra e tipo de letra

* **Corner radius**: `None`, `Small`, `Medium` (predefinido), `Large` ou `Extra large`. Controla o arredondamento de cartões, botões, campos de entrada e caixas de diálogo em toda a aplicação.
* **Density**: `Compact`, `Comfortable` (predefinido) ou `Spacious`. Controla a altura de botões, campos de entrada e linhas de tabela, e o tamanho base do texto.
* **Shadow**: `None`, `Subtle`, `Default` ou `Strong`. Controla a intensidade das sombras dos elementos elevados.
* **Font**: uma lista curta de tipos de letra incluídos (Geist é o predefinido do DocBits; também Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit, ou **System**, o tipo de letra do sistema do visitante). Todos os tipos de letra já estão incluídos, não há nada para carregar.

### Advanced overrides

Para um design token que os controlos acima não expõem diretamente (por exemplo, uma altura específica de linha de tabela), adicione uma linha em **Advanced overrides**:

```
--table-row-h: 30px
```

Uma sobreposição por linha, `--token: value`, no máximo 100 linhas, cada valor com até 64 caracteres. Uma linha inválida (sintaxe incorreta, um token duplicado, um token desconhecido, um token que não pode ser personalizado, um valor proibido ou demasiado longo, ou um valor que não se adequa ao que o token espera) é apresentada como erro por baixo da caixa. **Enquanto alguma linha for inválida, o tema não pode ser guardado nem exportado**: corrija ou elimine primeiro a linha. Entretanto, uma App-Color alterada ainda pode ser guardada.

<figure><img src="../../.gitbook/assets/appearance-overrides-error-20261207-pt.png" alt="Campo Substituições avançadas com uma linha inválida, a mensagem de erro e o botão Salvar desativado"><figcaption><p>Uma linha de substituição inválida mostra um erro e mantém o botão Salvar desativado.</p></figcaption></figure>

## Pré-visualização

As alterações ao tema atualizam imediatamente o painel **Preview**, sem afetar o que os outros veem. A pré-visualização tem separadores próprios (Overview, Buttons, Forms, Surfaces, Indicators) para poder verificar o contraste e a legibilidade nas partes da interface mais sensíveis à cor. Se uma alteração tornar o tema inválido, a pré-visualização continua a mostrar a última versão válida.

A única exceção é a **App-Color**: enquanto escreve ou escolhe uma cor, o DocBits aplica-a em direto à aplicação real na sua própria sessão do navegador (cabeçalho, botões, separadores), e não só à pré-visualização. Os outros utilizadores não veem nada até clicar em **Save**. Se sair da página sem guardar, a cor anterior é restaurada.

## Guardar e repor

* **Save** grava a App-Color e o tema para toda a organização. Fica desativado até algo ter mudado. A parte do tema só é guardada quando é válida e os temas da organização estão disponíveis. Após um guardar bem-sucedido, todos veem a alteração após o próximo carregamento da página.
* **Reset theme** pede confirmação («Remove the organisation theme and return to the default look?») e depois remove o tema da organização guardado e devolve todos ao tema predefinido do DocBits. **Não** altera a App-Color; para isso, use o botão **Reset** do cartão App-Color. Repor não pode ser anulado a partir da página: as cores têm de ser introduzidas novamente ou reimportadas.

<figure><img src="../../.gitbook/assets/appearance-reset-dialog-20261207-pt.png" alt="Caixa de confirmação para remover o tema da organização"><figcaption><p>A caixa de confirmação Redefinir tema. Cancelar deixa o tema guardado intacto.</p></figcaption></figure>

* Um guardar ou repor que falhe apresenta o problema acima do editor e deixa a página como estava.

Não existem verificações de contraste antes de guardar; ver [Dicas](#dicas).

## Exportar e importar

* **Export** descarrega o tema atualmente apresentado no editor (guardado ou não) como ficheiro `.json` com o nome do tema. O ficheiro contém apenas as cores que definiu, mais o raio, a densidade, o tipo de letra e, se alterados, a sombra e as substituições. **Não** é uma paleta completa. Para obter um ficheiro ou um estado do editor com a paleta completa, aplique primeiro o modelo **DocBits Default**.
* **Import JSON** lê um ficheiro de tema `.json` e carrega-o no editor. Ainda tem de ser revisto e guardado para produzir efeito. Um ficheiro inválido, ou com mais de 32 KB, é rejeitado com um erro e nada muda. A App-Color não faz parte do ficheiro de tema.

Exportar é uma forma prática de guardar um tema antes de experimentar, ou de copiar o aspeto de uma organização para outra.

## O que os utilizadores veem

Depois de guardado, o tema aplica-se a toda a aplicação, todas as páginas em modo claro e escuro, a todos os membros da organização após o próximo carregamento da página (não imediatamente nas sessões já abertas). As suborganizações e as contas de fornecedor herdam o tema da organização principal. Repor devolve todos ao aspeto predefinido do DocBits no próximo carregamento da página, como se nunca tivesse existido um tema da organização.

## Dicas

* **Verifique o contraste nos dois modos.** O editor não avisa sobre combinações de baixo contraste (por exemplo, uma cor de marca clara com texto claro). Use os separadores Light e Dark da pré-visualização para confirmar que o texto continua legível antes de guardar.
* **Não altere as cores de estado sem uma razão para isso.** As cores de erro, sucesso, aviso e informação mantêm o seu significado em toda a aplicação; alterá-las pode fazer com que um erro pareça um sucesso à primeira vista.
* **Comece com uma paleta completa.** Aplique o modelo **DocBits Default** para ter um valor para cada cor base a partir do qual editar, em vez de adivinhar que cores existem.
* **Uma alteração de tema afeta todos os utilizadores da organização no próximo carregamento da página.** Não existe uma pré-visualização para um subconjunto de utilizadores; teste o resultado em modo claro e escuro antes de dizer à equipa que está pronto.
