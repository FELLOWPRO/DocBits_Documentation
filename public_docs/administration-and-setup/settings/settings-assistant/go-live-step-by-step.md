---
description: >-
  Mettez un type de document en production : vérifiez la configuration, suivez
  un document de test dans DocBits et confirmez son arrivée dans l’ERP.
---

# Go-live étape par étape

Avant de mettre un type de document en production, une question compte : un document arrive-t-il vraiment dans l’ERP ? L’Assistant de configuration vérifie votre configuration, suit un document de test dans DocBits et vous permet de confirmer son arrivée.

## Avant de commencer

* Vous êtes administrateur de votre organisation.
* Le type de document est actif.
* Vous disposez d’un document de test que vous pourrez ensuite supprimer dans l’ERP.

{% hint style="warning" %}
Le document de test est réellement exporté vers les cibles actives du type de document.
{% endhint %}

## Ouvrir le go-live

Ouvrez l’Assistant de configuration et saisissez `/golive`, ou demandez par exemple « Que manque-t-il avant la mise en production ? » et cliquez sur **Go-live étape par étape**.

L’assistant affiche six étapes. Vous pouvez vous arrêter à tout moment. Tous les administrateurs de l’organisation voient le même état.

## Exemple : mettre les factures en production

### 1. Vérifier la configuration

Choisissez le type de document **Facture**. L’assistant vérifie lui-même les quatre premières étapes :

| Étape | Ce qui est vérifié |
|---|---|
| **Type de document avec champs** | Le type de document est actif et possède des champs. |
| **Canal d’importation** | Une boîte mail ou une connexion FTP fonctionne. Cette étape est facultative, car vous pouvez aussi téléverser des documents. |
| **Connexion ERP** | Le dernier test de la connexion Infor. L’étape n’est pas nécessaire si aucun export ne l’utilise. |
| **Exportation** | Au moins un export est actif et dispose des fichiers nécessaires. |

S’il manque quelque chose, cliquez sur **Ouvrir les paramètres** dans cette étape.

### 2. Suivre un document de test

Chargez un document de test ou choisissez l’un des derniers documents. L’assistant indique où il se trouve : en cours de lecture, en attente d’une personne, en route vers la cible ou exporté. Cliquez sur **Vérifier à nouveau** pour voir l’état actuel.

Si le document attend une personne, cliquez sur **Ouvrir le document**, vérifiez les valeurs et libérez-le.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-fr.png" alt="Go-live avec les six étapes pour le type de document Facture, le document de test attend une personne"><figcaption><p>La configuration est vérifiée, le document de test attend une personne.</p></figcaption></figure>

Si le document s’arrête, l’assistant en donne la raison, par exemple un champ obligatoire vide ou un export échoué. Pour les exports échoués, voir [Récupérer les exports échoués](rescue-failed-exports.md).

### 3. Confirmer l’arrivée dans l’ERP

DocBits sait ce qu’il a envoyé, mais pas ce que l’ERP a comptabilisé. Recherchez le document dans l’ERP, saisissez son numéro si vous le souhaitez et cliquez sur **Oui, il est dans l’ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-fr.png" alt="Toutes les étapes sont terminées, la première facture est arrivée dans l’ERP avec le numéro 4500012345"><figcaption><p>La première facture est arrivée. Les factures peuvent passer en production.</p></figcaption></figure>

Si le document n’est pas dans l’ERP, corrigez la cause dans l’ERP ou dans les paramètres d’exportation. Chargez ou choisissez ensuite un autre document de test à l’étape 5.

Si vous avez confirmé le mauvais document, cliquez sur **Retirer la confirmation**.

## Si le document n’avance pas

| Ce que vous voyez | Que faire |
|---|---|
| Rien ne s’est passé depuis plus de 15 minutes | Ouvrez le document ou relancez-le depuis le tableau de bord. |
| DocBits a attribué un autre type de document | Choisissez un document du bon type. |
| Aucune cible d’exportation active n’a été trouvée pour ce document | Vérifiez si l’export du type de document est actif. |

## Pages associées

* [Récupérer les exports échoués](rescue-failed-exports.md)
* [Assistant de configuration : ce que peut faire le chat](settings-assistant-chat.md)
