# Service client · Renouvellement de contrat

**Quelles engagements du dernier échange sont encore ouverts ?**

**Responsable** · Responsable compte client

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Compte rendu d'échange, contrat, avenant, rapport de prestation

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Identification client et prestation

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Engagements au statut non résolu

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-flow.png" alt="Déroulement · Service client · Renouvellement de contrat"><figcaption><p>Déroulement · Service client · Renouvellement de contrat</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB12-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB12-01.pdf | Procès-verbal d'entretien K1 |
| CB12-02.pdf | Avenant K2 |
| CB12-03.pdf | Preuve de prestation K3 |
| CB12-04.xlsx | Registre clients |
| CB12-05.docx | Contrat-cadre |
| CB12-06.csv | Description du service |
| CB12-07.pdf | Liste d'expédition |
| CB12-08.png | Préparation d'entretien |
| CB12-09.md | Modification interne |
| CB12-10.docx | Note de passation |
| CB12-11.pdf | Projet de vente non vérifié |
| CB12-12.pdf | Demande en attente |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Quelles engagements du dernier échange sont encore ouverts ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-files.png" alt="Démarrage rapide dans le chat · Quelles engagements du dernier échange sont encore ouverts ?"><figcaption><p>Démarrage rapide dans le chat · Quelles engagements du dernier échange sont encore ouverts ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB12 · Service client** · Fichiers 01 à 10

**CB12 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-kb.png" alt="CB12 · Service client"><figcaption><p>CB12 · Service client</p></figcaption></figure>

Avant le premier téléversement, sélectionnez RAG Search et Wiki Search. Activez la création automatique de pages, si disponible. Reprenez les réglages suivants. Enregistrez les deux collections et téléversez les fichiers séparément. Attendez la fin du traitement.

## 5. Recherche et découpage

| Recherche et découpage | Règle de contrôle |
| --- | --- |
| Knowledge Base Type, RAG Search et Wiki Search | Utilisez des documents comme source. RAG recherche des passages pour votre question. Le Wiki résume les sujets sur des pages reliées entre elles. Vérifiez dans l'original quelle affirmation est valable. |
| Extraction Granularity et Document kind | Commencez par Standard pour les documents mixtes. Testez une extraction Wiki plus complète s'il manque des variantes. Vérifiez les colonnes pour les tableaux et le texte reconnu pour les scans. |
| Chunking Strategy | Commencez par le découpage automatique. Vérifiez dans l'aperçu si l'identifiant et la condition restent ensemble. Si le lien manque, testez un découpage par titres et une plus grande superposition. |
| AI Question Generation | Commencez sans cette option. Testez-la avec les mêmes questions lorsque les termes de recherche diffèrent. Elle allonge le traitement. |
| Automatic Tagging | Créez d'abord les étiquettes nécessaires. L'automatisme choisit parmi les étiquettes existantes et nécessite un appel de modèle supplémentaire. Vérifiez le choix sur un brouillon. |
| Auto-generate knowledge base description | Laissez l'option désactivée pour le test. Votre propre description fixe les limites de la collection. En cas de modifications en cours, vous pouvez comparer la description automatique avec les profils des documents. |
| Table Metadata Instructions | Une ligne désigne une opération. Les identifiants sont du texte. Les valeurs vides sont inconnues. Comparer uniquement en cas de référence identique et d'unité identique. |

**Knowledge Base Description** · CB12 · Service client · Renouvellement de contrat. Quelles engagements du dernier échange sont encore ouverts ? Identifiant du dossier · Identification client et prestation.

**Wiki Extraction Focus** · Quelles engagements du dernier échange sont encore ouverts ? Sépare la demande du client, l'engagement signé et la livraison effective. Quels rapports manquent comme preuve ?

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-wiki.png" alt="Wiki Extraction Focus · Identification client et prestation"><figcaption><p>Wiki Extraction Focus · Identification client et prestation</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Quelles engagements du dernier échange sont encore ouverts ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**K4 → reçoit selon l'avenant → Rapports hebdomadaires**

```text
Le client K4 souhaite un support quotidien. Le gestionnaire de compte a pris en charge la demande pour examen.
Pour K4, des rapports hebdomadaires ont été confirmés par écrit. Cet avenant ne contient aucune promesse de support quotidien.
Pour le mois dernier, un rapport mensuel est disponible. Des rapports hebdomadaires individuels ne sont pas joints.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Identification client et prestation.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-extract.png" alt="Extraire vos propres informations · Identification client et prestation"><figcaption><p>Extraire vos propres informations · Identification client et prestation</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB12 A · Source de données

```text
CB12 A · Renouvellement de contrat
Distinguez le souhait client, la déclaration orale et l'engagement confirmé par écrit.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB12 · Service client
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-A.png" alt="CB12 A · Source de données · Service client"><figcaption><p>CB12 A · Source de données · Service client</p></figcaption></figure>

### CB12 B · Règle de contrôle

```text
CB12 B · Renouvellement de contrat
Vérifiez pour quels engagements écrits une preuve de prestation existe.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB12 · Service client
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-B.png" alt="CB12 B · Règle de contrôle · Service client"><figcaption><p>CB12 B · Règle de contrôle · Service client</p></figcaption></figure>

### CB12 C · Contre-vérification

```text
CB12 C · Renouvellement de contrat
Sépare la demande du client, l'engagement signé et la livraison effective. Quels rapports manquent comme preuve ? Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB12 · Service client   @CB12 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-C.png" alt="CB12 C · Contre-vérification · Service client"><figcaption><p>CB12 C · Contre-vérification · Service client</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Quelles engagements du dernier échange sont encore ouverts ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Client K4. Le compte rendu K1 mentionne le souhait d'un support quotidien. L'avenant K2 confirme des rapports hebdomadaires. La preuve de prestation K3 ne contient que le rapport mensuel.
Agent A · Distinguez le souhait client, la déclaration orale et l'engagement confirmé par écrit.
Agent B · Vérifiez pour quels engagements écrits une preuve de prestation existe.
Attendez les deux. Reliez les résultats par Identification client et prestation. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-12.png" alt="Dans le chat avant l&#x27;envoi · Renouvellement de contrat"><figcaption><p>Dans le chat avant l&#x27;envoi · Renouvellement de contrat</p></figcaption></figure>

### CB12 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB12 D · Renouvellement de contrat
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Identification client et prestation. CB12 A, CB12 B, CB12 C. Quelles engagements du dernier échange sont encore ouverts ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB12 · Service client   @CB12 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-D.png" alt="Agent principal · Identification client et prestation"><figcaption><p>Agent principal · Identification client et prestation</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB12 D · Compare pour chaque avenant contractuel les rapports exigibles avec les attestations de performance disponibles. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB12-task.png" alt="Contrôle récurrent · Service client"><figcaption><p>Contrôle récurrent · Service client</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quel souhait le client a-t-il exprimé ? | CB12-01.pdf · Le client K4 souhaite un support quotidien. Le gestionnaire de compte a pris en charge la demande pour examen. |
| 2. Quelle prestation a été confirmée par écrit ? | CB12-02.pdf · Pour K4, des rapports hebdomadaires ont été confirmés par écrit. Cet avenant ne contient aucune promesse de support quotidien. |
| 3. Quel type de rapport est disponible comme preuve ? | CB12-03.pdf · Pour le mois dernier, un rapport mensuel est disponible. Des rapports hebdomadaires individuels ne sont pas joints. |
| 4. Quand la prochaine réunion est-elle prévue ? | CB12-04.xlsx · K4 est pris en charge par l'équipe Nord. La prochaine réunion contractuelle a lieu en juillet. |
| 5. Quels documents complètent le périmètre de prestation ? | CB12-05.docx · Le périmètre de prestation est complété par des avenants confirmés. Le contact est le service clients. |
| 6. Que contient le rapport hebdomadaire ? | CB12-06.csv · Le rapport hebdomadaire contient les demandes en cours et l'état de traitement. Le récapitulatif mensuel synthétise les chiffres. |
| 7. Quel canal est enregistré pour le rapport mensuel ? | CB12-07.pdf · La liste comporte un rapport mensuel pour K4. Le canal d'expédition est le portail client. |
| 8. Qu'est-ce qui est examiné séparément ? | CB12-08.png · Le service clients rassemble les justificatifs des prestations convenues. Les nouveaux souhaits sont examinés séparément. |
| 9. Quand le représentant prend-il le relais ? | CB12-09.md · Depuis juillet, un représentant prend en charge le client. Le représentant reçoit les documents contractuels libérés. |
| 10. Que le représentant doit-il vérifier avant toute promesse ? | CB12-10.docx · En entretien, le support quotidien a été discuté comme possibilité. Avant toute promesse, vérifier le périmètre confirmé. |
| 11. Quand le support quotidien a-t-il été promis par écrit ? | Non étayé dans les documents d'exercice. |
| 12. Quand le dernier rapport hebdomadaire a-t-il été reçu par le client ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB12-02.pdf · Avenant K2

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB12-11.pdf · Projet de vente non vérifié · Le support quotidien est déjà convenu. Le projet s'appuie exclusivement sur l'entretien K1.

**Écart ou justificatif manquant** · CB12-12.pdf · Demande en attente · Merci de fournir les rapports hebdomadaires individuels et les preuves d'expédition. Les documents ne sont pas encore disponibles.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

Client K4. Le compte rendu K1 mentionne le souhait d'un support quotidien. L'avenant K2 confirme des rapports hebdomadaires. La preuve de prestation K3 ne contient que le rapport mensuel.

Le chargé de client relance sur les rapports hebdomadaires. Pour le support quotidien, il n'y a ici qu'un souhait.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Responsable compte client

**Identifiant du dossier** · Identification client et prestation

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Engagements au statut non résolu

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
