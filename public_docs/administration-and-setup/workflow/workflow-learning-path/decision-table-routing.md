---
description: 'P1 : suivre la table de décision jusqu’à l’affectation'
---

# P1 : suivre la table de décision jusqu’à l’affectation

Une table de décision détermine **qui traite un document** dans un workflow. Elle compare les champs du document à vos règles et renvoie des utilisateurs, des groupes ou les deux. Les cartes de workflow utilisent ensuite ces retours pour affecter le document ou créer des tâches.

Dans l’interface française, les cartes **And** et **Then** portent les noms **ET** et **DANS CE CAS**. Procédez en deux étapes.

1. La carte **ET** exécute la table de décision et enregistre ses résultats.
2. La carte **DANS CE CAS** utilise ces résultats pour affecter le document ou créer des tâches.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4" %}

**Vidéo :** Tables de décision dans les cartes d’affectation · 2:02 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Les tables de décision en deux étapes** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=0.25)

Les tables de décision décident qui traite un document. Dans un workflow, elles agissent en deux étapes. Une carte « Et » exécute la table de décision et garde ce qu’elle renvoie. Les cartes « Dans ce cas » utilisent ces retours pour attribuer le document ou créer des tâches.

**Succès, condition échouée ou erreur** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=17.483)

La carte « Et » réussit quand la table renvoie au moins une correspondance pour le document. Sans correspondance, elle finit en condition échouée et suit le chemin orange. Sans table choisie ou si la table ne peut pas s’exécuter, elle finit en erreur.

**Exécuter la table, garder les retours** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=34.316)

Ajoutez la carte « Et » qui vérifie si la table de décision a des retours et choisissez la table. Réglez-la ensuite pour qu’elle stocke les données renvoyées. Sinon, les cartes suivantes n’ont rien avec quoi travailler.

**Le premier utilisateur reçoit le document** · [0:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=49.383)

Sur le chemin du succès, la carte « Dans ce cas » qui attribue selon le premier utilisateur renvoyé donne le document au premier utilisateur de la table. Chaque utilisateur renvoyé, le premier compris, reçoit une tâche ou une notification. Donnez à la tâche un titre, une description et une priorité et choisissez d’envoyer aussi un e-mail ou non. Les groupes renvoyés sont ignorés.

**Aucun champ : tout vient de la table** · [1:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=79.05)

La carte qui attribue le document de façon séquentielle à un utilisateur ou groupe selon la table de décision n’a, elle, aucun champ. Elle prend les utilisateurs et les groupes de la table, chacun avec la priorité que renvoie la table ou une valeur par défaut. À la fin de l’exécution, l’entrée au plus petit numéro de priorité reçoit le document, sauf si une autre carte l’a déjà attribué directement.

**Quelle carte pour quel besoin** · [1:43](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/fr.mp4#t=103.483)

En bref, pour donner le document à une personne et informer tous les autres, utilisez la carte du premier utilisateur. Pour laisser la table tout décider, priorités comprises, utilisez la carte séquentielle sans champ. Pour créer seulement des tâches, utilisez la carte de tâche pour les retours de table de décision.

</details>

---

## Exemple utilisé sur cette page

Dans cet exemple, le centre de coûts et le montant de la facture déterminent qui doit la valider.

| Règle | Centre de coûts | Montant total        | Retours             |
| ----- | --------------- | -------------------- | ------------------- |
| 1 | 4711 | jusqu’à 1 000,00 inclus | Validateur A (utilisateur) |
| 2 | 4711 | plus de 1 000,00 | Validateur B (utilisateur) |

Veillez à ce que les règles **ne se chevauchent pas**, afin que chaque document corresponde exactement à une règle. Utilisez des utilisateurs qui existent dans votre organisation.

---

## Étape 1 : exécuter la table de décision (carte And)

Ajoutez la carte **ET** qui vérifie si la table de décision renvoie des résultats pour le document ou l’organisation du fournisseur.

| Paramètre      | Choix                                                    |
| -------------- | -------------------------------------------------------- |
| Table de décision | Sélectionnez votre table. Dans la vidéo, elle s’appelle *Approval by cost center*. |
| Stocker Les Données | Sélectionnez **Stocker**. |

> ⚠️ Avec **Ne pas stocker**, les cartes **DANS CE CAS** ne peuvent pas utiliser les résultats de la table pour affecter le document.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-fr.png" alt="La liste Stocker Les Données propose Stocker et Ne pas stocker." width="426"><figcaption><p>Choisissez Stocker pour transmettre les résultats à la carte suivante.</p></figcaption></figure>

### Les trois chemins de résultat

| Chemin                        | Quand il se produit                                  | À relier                                  |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Succès** | La table trouve au moins une correspondance. | Reliez ce chemin à la carte d’affectation ou de tâche de l’étape 2. |
| **Condition échouée** (orange) | Aucune règle ne correspond au document. | Prévoyez une solution de repli, par exemple un groupe par défaut. |
| **Erreur** (rouge) | Aucune table n’est sélectionnée ou la table ne peut pas s’exécuter. | Prévoyez une solution de repli et prévenez un administrateur. |

> ℹ️ Reliez aussi les chemins **Condition échouée** et **Erreur**. Si vous les laissez sans suite, le document peut rester sans responsable et personne ne sera prévenu.

---

## Étape 2 : choisir ce qui se passe avec les retours (carte Then)

Sur le chemin **Succès**, ajoutez la carte **DANS CE CAS** qui convient à votre objectif.

| Votre objectif                                                    | Carte                                                                                                | Ce qu’elle fait                                                                                                                                                                                                                                           |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Confier le document à une personne et informer tous les utilisateurs** | Affectation au premier utilisateur avec création de tâches pour tous | Le premier utilisateur reçoit le document. Tous les utilisateurs renvoyés, y compris le premier, reçoivent une tâche ou une notification. La carte ignore les groupes. |
| **Appliquer la priorité définie dans la table** | Affectation séquentielle aux utilisateurs ou aux groupes | Cette carte ne comporte aucun champ. Elle utilise la priorité de chaque résultat ou la valeur par défaut. À la fin, le plus petit numéro de priorité l’emporte, sauf si une autre carte a déjà affecté directement le document. |
| **Créer uniquement des tâches** | Création de tâches à partir des résultats | Chaque utilisateur ou groupe reçoit une tâche ou une notification. Le document ne change pas de responsable. |
| **Affecter le document à un utilisateur ou à un groupe** | Affectation directe selon la table | Si plusieurs règles correspondent, la dernière correspondance l’emporte. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-fr.png" alt="Le chemin bleu relie la carte ET à la carte DANS CE CAS qui affecte le document et crée les tâches." width="670"><figcaption><p>Le premier utilisateur reçoit le document. Tous les utilisateurs renvoyés reçoivent aussi une tâche.</p></figcaption></figure>

### Paramètres de tâche

| Paramètre           | Signification                                    |
| ------------------- | ------------------------------------------------ |
| Tâche/Notification | Une tâche demande une action. Une notification informe le destinataire. |
| Titre et description | Indiquez l’action à réaliser. Le destinataire voit ces informations dans sa liste de tâches. |
| Priorité | Choisissez le niveau de priorité. La vidéo montre la valeur **Haut**. |
| Envoyer un courriel | Sélectionnez **Vrai** pour prévenir aussi le destinataire par courriel. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-fr.png" alt="La tâche Vérifier la facture a la priorité Haut. L’envoi par courriel est activé." width="326"><figcaption><p>Saisissez un titre et une consigne, puis choisissez la priorité et indiquez si vous souhaitez prévenir le destinataire par courriel.</p></figcaption></figure>

### Autres cartes de table de décision

| Carte                                                                                                  | Utilisation                                                                  |
| ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| Affectation séquentielle avec priorité définie sur la carte | Vous fixez vous-même la priorité sur la carte. |
| Affectation et création d’une tâche avec priorité | La même carte gère l’affectation séquentielle et la tâche. |
| Affectation du premier utilisateur au fournisseur | Dans un workflow fournisseur, le premier utilisateur renvoyé devient responsable du fournisseur. |

---

## Quand plusieurs règles correspondent

Lorsque plusieurs règles correspondent, la carte choisie détermine le destinataire du document.

| Carte                          | Qui reçoit le document                        |
| ------------------------------ | -------------------------------------------- |
| Premier utilisateur et tâches pour tous | Le **premier** utilisateur renvoyé |
| Affectation directe selon la table | Le **dernier** utilisateur ou groupe renvoyé |
| Affectation séquentielle | L’utilisateur ou le groupe dont le **numéro de priorité est le plus bas** |

> ⚠️ Plusieurs correspondances ne **signifient pas** que tous ces utilisateurs doivent approuver. Ne vous fiez pas à l’ordre des lignes de la table. Si l’ordre compte, définissez des priorités dans la table et utilisez la carte séquentielle.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-fr.png" alt="Comparaison des trois options pour affecter le document au premier utilisateur, appliquer les priorités ou créer seulement des tâches." width="800"><figcaption><p>Choisissez la carte en fonction de la personne qui doit recevoir le document et des personnes qui doivent intervenir.</p></figcaption></figure>

---

## Tester votre configuration

Utilisez des comptes et des documents de test. Même en mode test, la carte **ET** exécute la table de décision.

| #   | Test                                   | Résultat attendu                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1 | Centre de coûts 4711, montant de 1 000,00 | Validateur A |
| 2 | Centre de coûts 4711, montant de 1 000,01 | Validateur B |
| 3   | Centre de coûts 9999 (aucune règle ne correspond) | Chemin orange → repli                    |
| 4   | Les deux règles correspondent (montants qui se chevauchent) | Cela dépend de la carte (voir « Quand plusieurs règles correspondent ») |
| 5 | **Ne pas stocker** est sélectionné | La carte suivante ne peut pas affecter le document à partir de ces résultats. |
| 6 | L’utilisateur renvoyé a été supprimé | Chemin **Erreur** puis solution de repli |

Vérifiez le résultat sur le document lui-même (responsable et tâches) et dans le journal du workflow.

[Poursuivre l’apprentissage](./) · [Kit de formation](workflow-training-kit.md)
