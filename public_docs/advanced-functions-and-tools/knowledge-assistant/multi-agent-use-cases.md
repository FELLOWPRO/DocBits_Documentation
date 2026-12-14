# 12 cas pratiques multi-agents

Quelle tâche fait perdre du temps à votre équipe chaque semaine ? Choisissez un cas et testez-le d'abord avec les données fictives de la consigne. Vous n'avez besoin d'aucun fichier personnel.

## Quel tâche souhaitez-vous résoudre ?

Choisissez votre domaine ci-dessous. Les cas courts fonctionnent directement dans le chat. Sur les pages d'exercice liées, vous trouverez des fichiers, des rôles et des questions de contrôle pour travailler avec vos propres bases de connaissances.

| Atelier pratique | Question | Indicateur |
| --- | --- | --- |
| [Achats](multi-agent-use-cases/supplier-change.md) | Quels composants devons-nous repasser en revue lors d'un changement ? | Articles sans preuve correspondante |
| [Maintenance](multi-agent-use-cases/maintenance-handover.md) | Laquelle des deux pompes identiques a été modifiée ? | Questions de l'intérimaire avant le bon choix de la pièce |
| [Ventes](multi-agent-use-cases/tender-check.md) | Quelle position ne pouvons-nous pas encore proposer de manière ferme ? | Exigences ouvertes avant remise de l'offre |
| [Service](multi-agent-use-cases/service-diagnosis.md) | Le nouveau défaut a-t-il la même cause que le dernier ? | Cas avec solution prouvée dès le premier échange |
| [Cabinet d'avocats](multi-agent-use-cases/legal-offers.md) | Quels montants ont réellement été proposés ? | Projets classés à tort comme offres |
| [Immobilier](multi-agent-use-cases/property-charges.md) | Quelle prestation a été facturée deux fois ? | Positions saisies en double à revérifier |
| [Ressources humaines](multi-agent-use-cases/onboarding.md) | Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ? | Exceptions correctement reconnues lors d'un test à l'aveugle |
| [BTP](multi-agent-use-cases/construction-changes.md) | Quelle prestation a changé par rapport à l'état commandé ? | Modifications sans commande associée |
| [Logistique](multi-agent-use-cases/freight-handover.md) | À quel point de transfert la première divergence est-elle documentée ? | Délai jusqu'au dossier de preuves complet |
| [IT](multi-agent-use-cases/it-instructions.md) | Quelle consigne de travail devons-nous réviser après la mise à jour ? | Étapes obsolètes après la mise à jour |
| [Qualité](multi-agent-use-cases/quality-check.md) | L'action corrective a-t-elle été vérifiée sur le lot suivant ? | Actions sans revérification documentée |
| [Service client](multi-agent-use-cases/customer-promises.md) | Quelles engagements du dernier échange sont encore ouverts ? | Engagements au statut non résolu |

[Les douze paquets d'exercice (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/Company-Brain-fr-144.zip) · [Temps nécessaire et projet pilote](multi-agent-use-cases/pilot.md)

## Démarrage avec deux agents

1. Ouvrez un nouveau chat dans Company Brain. Sous le champ de saisie, sélectionnez l'agent de recherche approfondie. Copiez toute la consigne d'un exemple dans le champ de saisie et envoyez-la.
2. Ouvrez les appels d'outils et vérifiez que les deux sous-tâches sont terminées. Deux paragraphes seuls ne prouvent pas une délégation. Si la fonction est absente, lancez les deux vérifications dans des chats séparés et comparez vous-même les résultats.

Les captures montrent tout ou partie de la consigne. Copiez le texte complet du bloc de code. Le changement de fournisseur inclut une réponse réelle de l’environnement de test. Comparez vos résultats aux réponses attendues. Votre équipe décide de la validation.

[Comment fonctionne la collaboration des agents](multi-agent.md) · [Mettre en place une base de connaissances avec des fichiers d'exemple](knowledge-transfer.md)

## 1. Achats · Changement de fournisseur

Quels composants devons-nous repasser en revue lors d'un changement ?

**Documents pour le test pratique** · Nomenclature, avis de modification, liste de validation

**Consigne à copier**

```text
Quels composants devons-nous repasser en revue lors d'un changement ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La nomenclature S1 indique D7/A. La modification S2 remplace D7/A par D7/B. La validation S3 ne mentionne que D7/A.
Agent A · Associez les anciennes et les nouvelles références article. Signalez les associations non résolues.
Agent B · Déterminez à quelle référence article et à quelle révision chaque validation se rapporte.
Attendez les deux. Reliez les résultats par Article et révision. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-1.png" alt="Changement de fournisseur · Dans le chat avant l&#x27;envoi"><figcaption><p>Changement de fournisseur · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-fr-13.png" alt="Réponse obtenue lors du test de changement de fournisseur. Seule la référence D7/A figure dans la validation."><figcaption><p>Réponse obtenue lors du test de changement de fournisseur. Seule la référence D7/A figure dans la validation.</p></figcaption></figure>

**Réponse attendue** · La validation manque pour D7/B. Les achats demandent la nouvelle révision avant de commander.

* Responsable · Achats et direction qualité
* Indicateur · Articles sans preuve correspondante

## 2. Maintenance · Transmettre les connaissances avant le départ à la retraite

Laquelle des deux pompes identiques a été modifiée ?

**Documents pour le test pratique** · Procès-verbal de passation, carnet de maintenance, liste de pièces détachées

**Consigne à copier**

```text
Laquelle des deux pompes identiques a été modifiée ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La passation H1 mentionne P7-12 et P7-13. Le carnet de maintenance H2 note la modification de P7-13. Selon H3, seule la pompe modifiée nécessite D8 au lieu de D7.
Agent A · Recherchez les surnoms et les numéros de série associés. Signalez les cas douteux.
Agent B · Associez à chaque numéro de série la dernière modification documentée et la pièce détachée correspondante.
Attendez les deux. Reliez les résultats par Numéro de série. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-2.png" alt="Transmettre les connaissances avant le départ à la retraite · Dans le chat avant l&#x27;envoi"><figcaption><p>Transmettre les connaissances avant le départ à la retraite · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · P7-13 nécessite D8. L'intérimaire vérifie le numéro de série sur la machine avant de commander la pièce.

* Responsable · Responsable d'équipe
* Indicateur · Questions de l'intérimaire avant le bon choix de la pièce

## 3. Ventes · Appel d'offres

Quelle position ne pouvons-nous pas encore proposer de manière ferme ?

**Documents pour le test pratique** · Descriptif des prestations, fiches produit, avenants

**Consigne à copier**

```text
Quelle position ne pouvons-nous pas encore proposer de manière ferme ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La position 14 exige selon T1 au moins 60 litres par minute. La fiche technique T2 prouve 55 litres par minute. L'avenant T3 ne change que la couleur.
Agent A · Extrais toutes les exigences obligatoires avec le numéro de position et l'unité.
Agent B · Recherchez dans les fiches produit validées la valeur prouvée et l'unité.
Attendez les deux. Reliez les résultats par Position et unité. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-3.png" alt="Appel d&#x27;offres · Dans le chat avant l&#x27;envoi"><figcaption><p>Appel d&#x27;offres · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · Il manque 5 litres par minute pour la position 14. Les ventes cherchent une alternative avant d'engager la prestation.

* Responsable · Direction commerciale
* Indicateur · Exigences ouvertes avant remise de l'offre

## 4. Service · Réclamation

Le nouveau défaut a-t-il la même cause que le dernier ?

**Documents pour le test pratique** · Tickets d'incident, notes de version, rapports d'intervention

**Consigne à copier**

```text
Le nouveau défaut a-t-il la même cause que le dernier ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Le ticket F1 signale E7 sur le modèle M4 en version 3.2. Le rapport F2 décrit E7 sur M4 en version 3.1 après une coupure de câble. Un test pour la 3.2 manque.
Agent A · Comparez les symptômes, la série et le niveau logiciel. Traitez les similarités comme des indices.
Agent B · Vérifiez quelles actions ont été documentées pour ce niveau précis et si le défaut est revenu.
Attendez les deux. Reliez les résultats par Série et version. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-4.png" alt="Réclamation · Dans le chat avant l&#x27;envoi"><figcaption><p>Réclamation · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · Le code défaut correspond. Pour la version plus récente, la cause reste ouverte. Le service demande le protocole d'essai.

* Responsable · Direction du service
* Indicateur · Cas avec solution prouvée dès le premier échange

## 5. Cabinet d'avocats · Préparer un accord amiable

Quels montants ont réellement été proposés ?

**Documents pour le test pratique** · Courrier d'avocat, projet, note interne provenant d'un seul dossier

**Consigne à copier**

```text
Quels montants ont réellement été proposés ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Dossier L7 du 12 mai. Le courrier L1 propose 8200 EUR sous réserve d'acceptation. Le projet L2 mentionne 9000 EUR. La note interne L3 mentionne 9500 EUR.
Agent A · Listez uniquement les déclarations de la partie adverse avec montant, réserve, date et emplacement.
Agent B · Associez chaque montant à une source. Séparez la limite interne, le projet et le courrier reçu.
Attendez les deux. Reliez les résultats par Référence de dossier et statut du document. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-5.png" alt="Préparer un accord amiable · Dans le chat avant l&#x27;envoi"><figcaption><p>Préparer un accord amiable · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · Seuls 8200 EUR proviennent du courrier de la partie adverse. Le cabinet vérifie la réserve et écarte la limite interne de la réponse.

* Responsable · Avocate ou avocat en charge
* Indicateur · Projets classés à tort comme offres

## 6. Immobilier · Vérifier les charges

Quelle prestation a été facturée deux fois ?

**Documents pour le test pratique** · Contrat d'entretien, rapports du gardien, factures

**Consigne à copier**

```text
Quelle prestation a été facturée deux fois ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Bâtiment B en mars. Le contrat V1 inclut le déplacement pour l'entretien W4. Le rapport V2 confirme W4. La facture V3 facture en plus 85 EUR de déplacement.
Agent A · Déterminez pour chaque bâtiment les prestations incluses dans le forfait.
Agent B · Associez les prestations supplémentaires facturées aux rapports d'intervention.
Attendez les deux. Reliez les résultats par Bâtiment, période et prestation. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-6.png" alt="Vérifier les charges · Dans le chat avant l&#x27;envoi"><figcaption><p>Vérifier les charges · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · La gestion clarifie les 85 EUR avec le prestataire. Le rattachement à W4 justifie une question, pas encore une réduction.

* Responsable · Gestion immobilière
* Indicateur · Positions saisies en double à revérifier

## 7. Ressources humaines · Intégration

Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?

**Documents pour le test pratique** · Passation validée, consigne de travail, cas d'exception anonymisés

**Consigne à copier**

```text
Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La consigne A1 autorise l'envoi de remplacement après vérification de l'adresse. La passation A2 exige un contact en cas d'adresse de livraison différente. Le cas A3 mentionne une nouvelle adresse de livraison.
Agent A · À partir de la consigne de travail en vigueur, listez les étapes normales.
Agent B · Recherchez dans les comptes rendus de cas les caractéristiques ayant déclenché une question.
Attendez les deux. Reliez les résultats par Étape du processus. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-7.png" alt="Intégration · Dans le chat avant l&#x27;envoi"><figcaption><p>Intégration · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · La nouvelle collègue repère l'exception et clarifie l'adresse avant l'envoi. La responsable d'équipe complète la consigne après vérification.

* Responsable · Responsable d'équipe
* Indicateur · Exceptions correctement reconnues lors d'un test à l'aveugle

## 8. BTP · Vérifier un avenant

Quelle prestation a changé par rapport à l'état commandé ?

**Documents pour le test pratique** · Descriptif des prestations, ordre de modification, journal de chantier

**Consigne à copier**

```text
Quelle prestation a changé par rapport à l'état commandé ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Commande B8, position 6. Le descriptif B1 indique 40 m. L'ordre de modification B2 porte à 45 m. Le journal de chantier B3 documente le 14 mai 48 m.
Agent A · Listez séparément les quantités initialement commandées et les positions modifiées.
Agent B · Recherchez l'exécution réellement documentée avec la date. Signalez les preuves manquantes.
Attendez les deux. Reliez les résultats par Commande et position. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-8.png" alt="Vérifier un avenant · Dans le chat avant l&#x27;envoi"><figcaption><p>Vérifier un avenant · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · La direction des travaux recherche la commande pour les 3 m supplémentaires. Les 40 m initialement commandés sont la mauvaise base pour cette différence.

* Responsable · Direction de projet
* Indicateur · Modifications sans commande associée

## 9. Logistique · Dommage de transport

À quel point de transfert la première divergence est-elle documentée ?

**Documents pour le test pratique** · Liste de colisage, lettre de transport, protocole de réception, descriptions de photos

**Consigne à copier**

```text
À quel point de transfert la première divergence est-elle documentée ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Expédition S9. La liste de colisage P1 indique à 8h00 12 cartons. La lettre de transport P2 indique à 9h00 12. La réception P3 compte à 14h00 11. Un contrôle intermédiaire manque.
Agent A · Créez une chronologie par numéro d'expédition avec quantité et état.
Agent B · Vérifiez la première divergence et listez toutes les lacunes dans la chaîne de transfert. Ne déduisez aucune responsabilité.
Attendez les deux. Reliez les résultats par Numéro d'expédition et moment. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-9.png" alt="Dommage de transport · Dans le chat avant l&#x27;envoi"><figcaption><p>Dommage de transport · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · Le premier écart apparaît à 14 h 00. Il manque un carton. La logistique demande le justificatif de remise. Le moment de la perte reste inconnu.

* Responsable · Équipe réclamations
* Indicateur · Délai jusqu'au dossier de preuves complet

## 10. IT · Changement de version

Quelle consigne de travail devons-nous réviser après la mise à jour ?

**Documents pour le test pratique** · Notes de version, guides internes, dossiers de support nettoyés

**Consigne à copier**

```text
Quelle consigne de travail devons-nous réviser après la mise à jour ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La version R4 renomme dans la note I1 l'option Envoi immédiat en Envoi direct. Le guide I2 utilise Envoi immédiat à l'étape 3. Le ticket I3 renvoie à l'étape 3.
Agent A · Listez les paramètres modifiés avec l'appellation précédente et la nouvelle.
Agent B · Recherchez les guides et les dossiers contenant les anciennes appellations. Indiquez chaque étape concernée.
Attendez les deux. Reliez les résultats par Version et paramètre. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-10.png" alt="Changement de version · Dans le chat avant l&#x27;envoi"><figcaption><p>Changement de version · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · La rédaction met à jour l'étape 3 et vérifie le renvoi dans le dossier de support. Elle demande à une nouvelle personne de trouver l'option.

* Responsable · Responsable produit
* Indicateur · Étapes obsolètes après la mise à jour

## 11. Qualité · Écart récurrent

L'action corrective a-t-elle été vérifiée sur le lot suivant ?

**Documents pour le test pratique** · Protocoles de contrôle, liste d'actions, rapport de suivi

**Consigne à copier**

```text
L'action corrective a-t-elle été vérifiée sur le lot suivant ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Lot Q8, action M2. Le rapport Q1 exige un changement de filtre avant le 15 juin. Q2 signale terminé le 12 juin. Pour le lot suivant Q9, Q3 ne contient aucune mesure.
Agent A · Déterminez pour chaque écart l'action convenue et la date cible.
Agent B · Recherchez dans le rapport de suivi la preuve d'efficacité. Un seul accusé de clôture ne suffit pas.
Attendez les deux. Reliez les résultats par Lot et identifiant d'action. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-11.png" alt="Écart récurrent · Dans le chat avant l&#x27;envoi"><figcaption><p>Écart récurrent · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · Le changement de filtre est documenté. Le contrôle qualité réclame la mesure pour Q9 avant de confirmer l'efficacité.

* Responsable · Direction qualité
* Indicateur · Actions sans revérification documentée

## 12. Service client · Renouvellement de contrat

Quelles engagements du dernier échange sont encore ouverts ?

**Documents pour le test pratique** · Compte rendu d'échange, contrat, avenant, rapport de prestation

**Consigne à copier**

```text
Quelles engagements du dernier échange sont encore ouverts ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Client K4. Le compte rendu K1 mentionne le souhait d'un support quotidien. L'avenant K2 confirme des rapports hebdomadaires. La preuve de prestation K3 ne contient que le rapport mensuel.
Agent A · Distinguez le souhait client, la déclaration orale et l'engagement confirmé par écrit.
Agent B · Vérifiez pour quels engagements écrits une preuve de prestation existe.
Attendez les deux. Reliez les résultats par Identification client et prestation. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../.gitbook/assets/cb-workshop-fr-12.png" alt="Renouvellement de contrat · Dans le chat avant l&#x27;envoi"><figcaption><p>Renouvellement de contrat · Dans le chat avant l&#x27;envoi</p></figcaption></figure>

**Réponse attendue** · Le chargé de client relance sur les rapports hebdomadaires. Pour le support quotidien, il n'y a ici qu'un souhait.

* Responsable · Responsable compte client
* Indicateur · Engagements au statut non résolu

## De l'exemple au pilote personnel

Créez votre propre base de connaissances pour le test. N'y intégrez que des documents autorisés. Remplacez dans la consigne les données fictives par un renvoi à cette collection. Exigez pour chaque résultat le fichier et l'emplacement exact.

Supprimez une preuve dans une copie de test. La lacune est-elle détectée ? Testez aussi un cas avec des informations contradictoires. Faites vérifier à une seconde personne les affirmations par rapport aux originaux.

Mesurez les minutes par cas avant et après le test, y compris la vérification des sources et les reprises. À 24 cas par mois et 15 au lieu de 20 minutes par cas, l'équipe économise 120 minutes. C'est un exemple de calcul. Notez aussi les exceptions manquées et les fausses alertes.

[Comment fonctionne la collaboration des agents](multi-agent.md) · [Mettre en place une base de connaissances avec des fichiers d'exemple](knowledge-transfer.md)
