# Selo de aprovação

O selo de aprovação marca um documento como aprovado. Com a opção ativada, quando um revisor aprova um documento, o DocBits coloca na página do documento um selo com o nome do aprovador e a data e hora da aprovação. Quem abrir o documento, ou o PDF do documento que o seu fluxo produz, vê quem o liberou e quando, sem abrir o histórico de aprovação.

O selo é adicionado uma única vez por documento: se o documento já tiver um selo de aprovação, uma nova aprovação não adiciona um segundo. É um extra opcional do [fluxo de aprovação](README.md) e é independente de **Segunda Aprovação** e do [Histórico de aprovação](approval-history.md); ativar um não ativa os outros.

## Ativar o selo

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, por exemplo **Fatura**, selecione o **ícone de engrenagem** para abrir **Mais configurações**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-708-document-type-card-pt-20261031.png" alt="Cartão do tipo de documento Fatura com o ícone de engrenagem que abre Mais configurações"><figcaption><p>O ícone de engrenagem no cartão do tipo de documento abre Mais configurações.</p></figcaption></figure>

3. Expanda **Aprovação e Rejeição** e ative **Selo de aprovação**. O interruptor fica junto a **Aprovar antes de exportar**, **Segunda Aprovação** e **Histórico de aprovação**. A configuração é guardada assim que você muda o interruptor e aplica-se apenas a este tipo de documento.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-708-approval-stamp-panel-pt-20261031.png" alt="Cartão Aprovação e Rejeição com o interruptor Selo de aprovação ao lado das outras opções de aprovação"><figcaption><p>O cartão Aprovação &#x26; Rejeição. O Selo de aprovação é mostrado aqui desativado.</p></figcaption></figure>

O selo é colocado quando um documento é aprovado, por isso só aparece em documentos que passam por uma etapa de aprovação.

## O que verificar

* Aprove um documento de teste deste tipo com uma conta autorizada, reabra-o e verifique se o selo mostra o nome e a data esperados.
* Se o seu processo descarrega ou exporta o documento como PDF, verifique também esse arquivo, porque o PDF que o seu fluxo usa decide se o selo é visível nele.
* Se o selo estiver ausente, verifique o tipo de documento, o estado de aprovação do documento e o interruptor.

{% hint style="info" %}
O selo contém o nome do usuário que aprova. Considere isto antes de compartilhar documentos aprovados com terceiros.
{% endhint %}
