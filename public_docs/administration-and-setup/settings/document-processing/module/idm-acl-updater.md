# Atualização das ACL do IDM

## Visão geral

Uma ACL (Access Control List, lista de controlo de acesso) no Infor IDM define quem pode ver ou trabalhar com um documento. O módulo IDM ACL Updater gere as ACL dos documentos que o DocBits exporta para o Infor IDM. Mantém um mapeamento de um tipo de documento Infor e do seu estado de ACL anterior para o novo estado de ACL, para que o documento exportado receba os direitos de acesso corretos.

Por exemplo, um mapeamento pode indicar que os documentos de um tipo de documento IDM com o estado de ACL "A" recebem o estado "B" após a exportação (os valores são ilustrativos; use os nomes de ACL definidos no seu IDM).

## Instruções de ativação

Para ativar o módulo ACL-Updater:

1. Abra **Configurações**.
2. Selecione **Processamento de documentos** (grupo **Processamento de documentos** da barra lateral).
3. Selecione **Módulo**.
4. Abra **Tipo de documento**.
5. Ative **IDM ACL-Updater** no respetivo interruptor.

Depois de ativar o módulo, pode selecionar um **ficheiro de mapeamento ION**.

<figure><img src="../../../../.gitbook/assets/IDM-ACL-UPDATER1.png" alt=""><figcaption></figcaption></figure>

### Adicionar informação de ACL

Clique em **Adicionar** e indique os dados seguintes:

* **Tipo de documento IDM**
* **Estado atual da ACL do IDM**
* **Novo estado da ACL do IDM**

Selecione **Guardar** para guardar o mapeamento ou **Cancelar** para fechar a caixa de diálogo sem guardar.

{% hint style="warning" %}
Um mapeamento errado dá aos documentos exportados os direitos de acesso errados no Infor IDM. Teste um mapeamento primeiro com um tipo de documento não crítico.
{% endhint %}

<figure><img src="../../../../.gitbook/assets/IDM-ACL-UPDATER2.png" alt="" width="563"><figcaption></figcaption></figure>

**Guias relacionados** · [Módulos](README.md)
