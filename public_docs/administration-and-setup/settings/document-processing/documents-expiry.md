# Validade dos documentos

**Documents Expiry** controla durante quanto tempo o DocBits mantém os seus documentos. Depois do período escolhido, o DocBits exclui os documentos automaticamente. As configurações aplicam-se à organização inteira e apenas administradores podem alterá-las. Use-as para cumprir as suas regras de retenção e os requisitos de proteção de dados, e para manter sob controle a quantidade de dados armazenados.

{% hint style="warning" %}
A exclusão acontece automaticamente e vale para todo documento mais antigo que o período escolhido. Vale também **retroativamente**: ao salvar um período, os documentos que já são mais antigos do que ele são excluídos na próxima execução da limpeza, que ocorre em poucos minutos e não dá nenhum aviso prévio. Com **Delete document after**, isso inclui documentos que ainda estão em processamento, por exemplo em revisão, em aprovação ou à espera de exportação.

Os documentos excluídos são marcados como excluídos (soft delete). A aplicação não oferece nenhuma forma de restaurá-los. Combine os períodos com os departamentos que precisam dos documentos e certifique-se de que a cópia exportada no seu ERP ou arquivo esteja completa antes de os documentos expirarem.
{% endhint %}

## Onde encontrar

**Settings → Document Processing → Documents Expiry**. A página tem o título **General Document Settings** e contém um cartão recolhível, **Documents Expiry**, que está aberto por padrão. Está disponível apenas para administradores.

Não há botão **Save**. Alterar uma lista suspensa salva o valor imediatamente e mostra a mensagem *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/document_expiry_settings_overview.png" alt="Configurações de Documents Expiry"><figcaption><p>As duas configurações de retenção de Documents Expiry.</p></figcaption></figure>

## As duas configurações

| Configuração | Aplica-se a |
| --- | --- |
| **Delete document after** | Documentos em geral, em qualquer status. |
| **Delete finished document after** | Documentos concluídos: os que têm o status classificado, erro, erro de exportação, validação da fatura eletrônica falhou ou concluído. Os documentos com o status **exportado** **não** são abrangidos por esta configuração. |

Os dois períodos contam a partir do **upload** do documento, não da sua última alteração nem da sua conclusão. As duas configurações são independentes entre si: se ambas estiverem definidas, um documento concluído é excluído assim que for mais antigo que o menor dos dois períodos.

Use a segunda configuração se os documentos concluídos devem ser removidos mais cedo do que os documentos ainda em processamento. Para cada configuração, escolha um período na lista suspensa:

<figure><img src="../../../.gitbook/assets/document_expiry_options.png" alt="Opções de Documents Expiry"><figcaption><p>Os períodos de retenção disponíveis.</p></figcaption></figure>

| Opção | Significado |
| --- | --- |
| *(vazio)* | Nenhuma exclusão automática por esta configuração. |
| **Default** | Nenhuma exclusão automática por esta configuração. |
| **48 Hours** | Os documentos são excluídos após 48 horas. |
| **1 Week** | Os documentos são excluídos após uma semana. |
| **2 Weeks** | Os documentos são excluídos após duas semanas. |
| **4 Weeks** | Os documentos são excluídos após quatro semanas. |

## O que considerar

* **Exportação não é retenção.** Uma exportação bem-sucedida não significa que o documento já foi excluído no DocBits. Excluir um documento no DocBits não remove a cópia no seu ERP ou arquivo.
* **Os backups têm o seu próprio cronograma.** Excluir um documento no DocBits não remove as cópias de backup no mesmo momento. Elas expiram quando termina o período de retenção do respectivo backup.
* **Outros dados seguem outras regras.** Arquivos temporários do OCR, logs e backups não são controlados por esta configuração. A página [Armazenamento, retenção e exclusão de dados](../../../security/data-storage-and-retention.md) explica as diferenças.
* **O menor período é de 48 horas.** A lista suspensa não oferece um período mais curto.
* **Verifique os valores efetivos.** **Default** e a opção vazia não excluem nada por si só. Escolha um dos períodos se os documentos devem ser excluídos.
* **Teste primeiro.** Escolha primeiro um período longo e encurte-o somente quando tiver certeza de que ninguém precisa mais dos documentos.
