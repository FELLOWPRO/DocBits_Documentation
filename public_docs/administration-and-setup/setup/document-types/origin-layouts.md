# Layouts por origem

{% embed url="https://youtu.be/-m45XGiIeig" %}
Configuração de Origin do DocBits explicada: Padrões de país para formatos de data e número
{% endembed %}

{% hint style="info" %}
Esta página descreve o construtor baseado em origem. É usado para tipos de documento em que **Manage Layouts** está desligado: a ligação **Layouts** no cartão do tipo de documento abre **Layouts & Selection Rules** e os layouts abrem neste construtor, com um seletor de origem no canto superior esquerdo. Se **Manage Layouts** estiver ligado, as regras de seleção escolhem o layout e a origem é apenas uma condição entre muitas; consulte [Regras de seleção de layout](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md).
{% endhint %}

O DocBits se destaca na adaptação de layouts de documentos de acordo com suas origens geográficas, enquanto padroniza elementos como formatos de moeda com base nas configurações do navegador do usuário. Vamos explorar como você pode aproveitar o Layout Builder para personalizar layouts para diferentes origens, como EUA e Alemanha.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-pt.png" alt="Construtor de layouts com controlos em português."><figcaption><p>Construtor de layouts com controlos em português.</p></figcaption></figure>

## **Entendendo a personalização baseada em origem**

* Padronização de moeda e formato: Independentemente da moeda ou formato do documento original, o DocBits converte esses elementos em um formato ISO padronizado no servidor, de acordo com as configurações do navegador do usuário.
* Personalização de layout geográfico: O sistema permite a personalização de layouts de documentos com base em sua origem geográfica. Isso significa que você pode definir campos e formatos específicos para documentos de diferentes países.

## **Exemplo: Layouts EUA vs. Alemanha**

* Layout EUA: Para uma fatura americana, você pode incluir campos para imposto municipal (city tax), alinhando-se com a estrutura tributária comum nos EUA.
* Layout Alemanha: Em contraste, um layout de fatura alemã pode omitir o campo de imposto municipal, pois não é uma cobrança padrão na Alemanha.

## **Usando o Layout Builder**

* Selecionar Origin Layout: No Layout Builder, escolha a origem no seletor no canto superior esquerdo. Isto carrega o layout dessa origem; se ainda não existir, o DocBits cria-o. O DocBits pergunta primeiro se tiver alterações não guardadas.
* Personalizar campos: Adapte o layout adicionando ou removendo campos. Por exemplo, inclua 'City Tax' para um layout dos EUA.
* Aplicar e testar: Uma vez personalizado, aplique o layout aos seus documentos e teste para garantir a precisão.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/origin_layout_2.svg)

## **Dicas para personalização eficaz**

* Entender as diferenças regionais: Familiarize-se com as nuances tributárias e de formato de diferentes regiões.
* Atualizações consistentes: Atualize regularmente seus layouts para refletir quaisquer mudanças nas regulamentações regionais.
* Feedback dos usuários: Utilize o feedback de usuários em diferentes regiões para refinar ainda mais os layouts.

## Aplicar layout padrão a múltiplas Origins

Quando você deseja aplicar o layout padrão a múltiplas origens, selecione o ícone **Apply Default layout to Origins** no cabeçalho do construtor.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-pt.png" alt="Seleção da origem; nomes configurados das origens permanecem inalterados."><figcaption><p>Seleção da origem; nomes configurados das origens permanecem inalterados.</p></figcaption></figure>

Um popup aparecerá onde você pode selecionar as origens às quais deseja aplicar o layout padrão. Você pode usar **Selecionar tudo** ou **Desmarcar tudo** para gerenciar rapidamente sua seleção. O popup exibe o número de origens atualmente selecionadas.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-pt.png" alt="Janela para aplicar o layout predefinido às origens. O botão Candidatar-se aplica o layout às origens; não é uma candidatura."><figcaption><p>Janela para aplicar o layout predefinido às origens. O botão Candidatar-se aplica o layout às origens; não é uma candidatura.</p></figcaption></figure>

Após fazer sua seleção, clique em **Aplicar às origens**. Uma mensagem de sucesso confirmará que as origens foram atualizadas.
