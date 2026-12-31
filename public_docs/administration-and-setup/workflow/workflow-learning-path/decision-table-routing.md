---
description: 'P1 : suivre la table de décision jusqu’à l’affectation'
---

# P1 : suivre la table de décision jusqu’à l’affectation

Une table de décision détermine **qui traite un document** dans un workflow. Elle compare les champs du document à vos règles et renvoie des utilisateurs, des groupes ou les deux. Les cartes de workflow utilisent ensuite ces retours pour affecter le document ou créer des tâches.

Elle fonctionne en **deux étapes** :

1. Une **carte And** exécute la table de décision et stocke ses retours.
2. Les **cartes Then** lisent les retours stockés et affectent le document ou créent des tâches.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4" %}

**Vidéo :** Tables de décision dans les cartes d’affectation · 1:59 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Les tables de décision en deux étapes** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=0.25)

Les tables de décision déterminent qui traite un document. Dans un workflow, elles fonctionnent en deux étapes. Une carte And exécute la table de décision et conserve ce qu’elle renvoie. Les cartes Then utilisent ces retours pour affecter le document ou créer des tâches.

**Success, Failed condition ou Error** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=16.15)

La carte And réussit lorsque la table renvoie au moins une correspondance pour le document. Sans correspondance, elle se termine en Failed condition et suit le chemin orange Failed condition. Sans table sélectionnée, ou si la table ne peut pas s’exécuter, elle se termine en Error.

**Exécuter la table et stocker ses retours** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=31.25)

Ajoutez la carte And Decision table has returns et choisissez la table de décision. Réglez-la ensuite pour qu’elle stocke les données renvoyées. Sans cela, les cartes qui suivent n’ont rien avec quoi travailler.

**Le premier utilisateur reçoit le document, chacun reçoit une tâche** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=46.283)

Sur le chemin de réussite, la carte Then Assign the document based on the first user return remet le document au premier utilisateur renvoyé par la table. Chaque utilisateur renvoyé, le premier compris, reçoit une tâche ou une notification. Donnez à la tâche un titre, une description et une priorité, et choisissez si un e-mail doit aussi être envoyé. Les groupes présents dans les retours sont ignorés.

**Aucun champ : tout provient de la table** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=76.483)

En revanche, la carte Assign the document sequentially to User or Group based on decision table n’a aucun champ. Elle prend les utilisateurs et les groupes de la table, chacun avec la priorité renvoyée par la table, ou une valeur par défaut. À la fin de l’exécution, l’entrée dont le numéro de priorité est le plus bas reçoit le document, sauf si une autre carte l’a déjà affecté directement.

**Quelle carte pour quel besoin** · [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=98.916)

En résumé : pour remettre le document à une seule personne et informer tous les autres, utilisez la carte du premier utilisateur. Pour laisser la table tout décider, priorités comprises, utilisez la carte séquentielle sans champ. Pour créer uniquement des tâches, utilisez la carte de tâche pour les retours de la table de décision.

</details>

---

## Exemple utilisé sur cette page

Les factures sont acheminées selon le centre de coûts et le montant :

| Règle | Centre de coûts | Montant total        | Retours             |
| ----- | --------------- | -------------------- | ------------------- |
| 1     | 4711            | jusqu’à 1,000.00     | Validateur A (user) |
| 2     | 4711            | au-delà de 1,000.00  | Validateur B (user) |

Veillez à ce que les règles **ne se chevauchent pas**, afin que chaque document corresponde exactement à une règle. Utilisez des utilisateurs qui existent dans votre organisation.

---

## Étape 1 : exécuter la table de décision (carte And)

Ajoutez la carte AND **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."**

| Paramètre      | Choix                                                    |
| -------------- | -------------------------------------------------------- |
| Decision table | La table que vous voulez exécuter, par ex. *Approval by cost center* |
| Returned data  | **Store**                                                |

> ⚠️ **Important :** si vous choisissez *Do not store*, les cartes Then qui suivent n’ont rien avec quoi travailler et n’affecteront personne.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Concepteur de workflow : une condition When sur le type de document Invoice mène à la carte Logic Decision table, dont les données renvoyées sont réglées sur Store." width="800"><figcaption><p>La carte And exécute la table et stocke ses retours</p></figcaption></figure>

### Les trois chemins de résultat

| Chemin                        | Quand il se produit                                  | À relier                                  |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Success**                   | La table renvoie au moins une correspondance pour le document | Votre carte d’affectation ou de tâche (étape 2) |
| **Failed condition** (orange) | Aucune règle ne correspond au document                | Un repli, par ex. affecter à un groupe par défaut |
| **Error** (rouge)             | Aucune table de décision n’est sélectionnée, ou la table ne peut pas s’exécuter | Un repli et une notification à un administrateur |

> ℹ️ Reliez toujours les chemins **Failed condition** et **Error**. Sinon, le document reste non affecté et personne n’est prévenu.

---

## Étape 2 : choisir ce qui se passe avec les retours (carte Then)

Reliez l’une de ces cartes au chemin **Success** :

| Votre objectif                                                    | Carte                                                                                                | Ce qu’elle fait                                                                                                                                                                                                                                           |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Une personne prend en charge le document, tous les autres sont informés** | *Assign the document based on the first user return of the decision table and create a task for all* | Affecte le document au **premier** utilisateur renvoyé. **Chaque** utilisateur renvoyé reçoit une tâche ou une notification, le premier compris. Les groupes présents dans les retours sont ignorés.                                                        |
| **La table décide de tout, y compris la priorité**                 | *Assign the document sequentially to User / Group based on decision table*                           | N’a aucun champ. Prend les utilisateurs et les groupes de la table, chacun avec la priorité renvoyée par la table ou une valeur par défaut. À la fin de l’exécution, l’entrée au **numéro de priorité le plus bas** reçoit le document, sauf si une autre carte l’a déjà affecté directement. |
| **Créer uniquement des tâches, sans affectation**                  | *Assign task with title … to user/group return of decision table*                                    | Crée une tâche ou une notification pour chaque utilisateur ou groupe renvoyé. Le document lui-même n’est pas affecté.                                                                                                                                     |
| **Affecter à un seul utilisateur ou groupe**                       | *Assign document to user/group based on decision table*                                              | Affecte le document à l’utilisateur ou au groupe renvoyé. Si plusieurs règles correspondent, la **dernière** correspondance l’emporte.                                                                                                                      |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Concepteur de workflow avec la carte Decision table reliée, sur son chemin Success, à la carte Assignee Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>La carte du premier utilisateur sur le chemin Success</p></figcaption></figure>

### Paramètres de tâche

| Paramètre           | Signification                                    |
| ------------------- | ------------------------------------------------ |
| Task / Notification | Une tâche demande une action ; une notification informe seulement |
| Title / Description | Affichés à l’utilisateur dans sa liste de tâches |
| Priority            | Low / Medium / High                              |
| Notify via email    | Prévenir aussi l’utilisateur par e-mail         |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Concepteur de workflow : la carte du premier utilisateur renseignée avec le titre Check invoice, la description Check the invoice and approve it, la priorité High et la notification par e-mail activée, plus une seconde carte Assignee Assign the document sequentially to User / Group based on decision table sans champ." width="800"><figcaption><p>La carte du premier utilisateur renseignée, plus la carte séquentielle sans champ</p></figcaption></figure>

### Autres cartes de table de décision

| Carte                                                                                                  | Utilisation                                                                  |
| ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | Comme la carte séquentielle ci-dessus, mais vous définissez vous-même la priorité sur la carte |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | Affectation séquentielle et tâche dans une seule carte                       |
| *Assign the first returned user of the decision table to the supplier*                                 | Workflows fournisseur : définit l’utilisateur responsable du fournisseur     |

---

## Quand plusieurs règles correspondent

La personne qui reçoit le document dépend de la carte :

| Carte                          | Qui reçoit le document                        |
| ------------------------------ | -------------------------------------------- |
| First user return + tasks      | Le **premier** utilisateur renvoyé            |
| Assign based on decision table | Le **dernier** utilisateur ou groupe renvoyé  |
| Sequential (user and/or group) | L’entrée au **numéro de priorité le plus bas** |

> ⚠️ Plusieurs correspondances ne **signifient pas** que tous ces utilisateurs doivent approuver. Ne vous fiez pas à l’ordre des lignes de la table. Si l’ordre compte, définissez des priorités dans la table et utilisez la carte séquentielle.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Trois cartes Then comparées : affecter au premier utilisateur et créer des tâches, affecter séquentiellement sans champ, et créer des tâches à partir des retours, chacune avec une description en une ligne." width="800"><figcaption><p>Quelle carte Then pour quel besoin</p></figcaption></figure>

---

## Tester votre configuration

Testez uniquement avec des utilisateurs et des documents de test. La carte And exécute réellement la table de décision, même en mode test.

| #   | Test                                   | Résultat attendu                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | Centre de coûts 4711, montant 1,000.00 | Validateur A                                         |
| 2   | Centre de coûts 4711, montant 1,000.01 | Validateur B                                         |
| 3   | Centre de coûts 9999 (aucune règle ne correspond) | Chemin orange → repli                    |
| 4   | Les deux règles correspondent (montants qui se chevauchent) | Cela dépend de la carte (voir « Quand plusieurs règles correspondent ») |
| 5   | Returned data réglé sur *Do not store* | Rien n’est affecté                                    |
| 6   | L’utilisateur renvoyé a été supprimé   | Error → repli                                        |

Vérifiez le résultat sur le document lui-même (responsable et tâches) et dans le journal du workflow.

[Poursuivre l’apprentissage](./) · [Kit de formation](workflow-training-kit.md)
