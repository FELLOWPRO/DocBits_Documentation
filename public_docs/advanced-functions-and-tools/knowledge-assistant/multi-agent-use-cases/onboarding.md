# Ressources humaines · Intégration

**Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?**

**Responsable** · Responsable d'équipe

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Passation validée, consigne de travail, cas d'exception anonymisés

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Étape du processus

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Exceptions correctement reconnues lors d'un test à l'aveugle

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-flow.png" alt="Déroulement · Ressources humaines · Intégration"><figcaption><p>Déroulement · Ressources humaines · Intégration</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB07-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB07-01.pdf | Consigne de travail A1 |
| CB07-02.pdf | Remise contrôlée A2 |
| CB07-03.pdf | Cas d'exercice A3 |
| CB07-04.xlsx | Vue d'ensemble du processus |
| CB07-05.docx | Plan d'intégration |
| CB07-06.csv | Description des rôles |
| CB07-07.pdf | Cas de comparaison |
| CB07-08.png | Protocole de traitement |
| CB07-09.md | Note de modification |
| CB07-10.docx | Retour d'expérience |
| CB07-11.pdf | Ancienne liste de contrôle |
| CB07-12.pdf | Demande de confirmation en attente |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-files.png" alt="Démarrage rapide dans le chat · Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?"><figcaption><p>Démarrage rapide dans le chat · Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB07 · Ressources humaines** · Fichiers 01 à 10

**CB07 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-kb.png" alt="CB07 · Ressources humaines"><figcaption><p>CB07 · Ressources humaines</p></figcaption></figure>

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

**Knowledge Base Description** · CB07 · Ressources humaines · Intégration. Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ? Identifiant du dossier · Étape du processus.

**Wiki Extraction Focus** · Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ? Vérifie quand l'ancienne instruction était en vigueur et qui doit confirmer l'adresse divergente.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-wiki.png" alt="Wiki Extraction Focus · Étape du processus"><figcaption><p>Wiki Extraction Focus · Étape du processus</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**E5 → exige → Vérification de l'adresse**

```text
L'envoi de remplacement commence par la vérification de l'adresse de livraison par rapport à la commande. Ensuite, l'expédition est préparée.
En cas d'adresse de livraison divergente avant l'expédition, consulter le responsable d'équipe. Cette exception a été ajoutée lors de l'intégration.
Pour la commande de remplacement E5, une nouvelle adresse de livraison a été signalée le matin. La commande contient encore l'adresse précédente.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Étape du processus.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-extract.png" alt="Extraire vos propres informations · Étape du processus"><figcaption><p>Extraire vos propres informations · Étape du processus</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB07 A · Source de données

```text
CB07 A · Intégration
À partir de la consigne de travail en vigueur, listez les étapes normales.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB07 · Ressources humaines
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-A.png" alt="CB07 A · Source de données · Ressources humaines"><figcaption><p>CB07 A · Source de données · Ressources humaines</p></figcaption></figure>

### CB07 B · Règle de contrôle

```text
CB07 B · Intégration
Recherchez dans les comptes rendus de cas les caractéristiques ayant déclenché une question.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB07 · Ressources humaines
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-B.png" alt="CB07 B · Règle de contrôle · Ressources humaines"><figcaption><p>CB07 B · Règle de contrôle · Ressources humaines</p></figcaption></figure>

### CB07 C · Contre-vérification

```text
CB07 C · Intégration
Vérifie quand l'ancienne instruction était en vigueur et qui doit confirmer l'adresse divergente. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB07 · Ressources humaines   @CB07 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-C.png" alt="CB07 C · Contre-vérification · Ressources humaines"><figcaption><p>CB07 C · Contre-vérification · Ressources humaines</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La consigne A1 autorise l'envoi de remplacement après vérification de l'adresse. La passation A2 exige un contact en cas d'adresse de livraison différente. Le cas A3 mentionne une nouvelle adresse de livraison.
Agent A · À partir de la consigne de travail en vigueur, listez les étapes normales.
Agent B · Recherchez dans les comptes rendus de cas les caractéristiques ayant déclenché une question.
Attendez les deux. Reliez les résultats par Étape du processus. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-7.png" alt="Dans le chat avant l&#x27;envoi · Intégration"><figcaption><p>Dans le chat avant l&#x27;envoi · Intégration</p></figcaption></figure>

### CB07 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB07 D · Intégration
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Étape du processus. CB07 A, CB07 B, CB07 C. Comment une nouvelle collègue repère-t-elle que le processus standard ne suffit pas ici ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB07 · Ressources humaines   @CB07 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-D.png" alt="Agent principal · Étape du processus"><figcaption><p>Agent principal · Étape du processus</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB07 D · Vérifie les commandes de remplacement pour changements d'adresse et retours manquants. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB07-task.png" alt="Contrôle récurrent · Ressources humaines"><figcaption><p>Contrôle récurrent · Ressources humaines</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quelle étape précède la préparation de l'expédition ? | CB07-01.pdf · L'envoi de remplacement commence par la vérification de l'adresse de livraison par rapport à la commande. Ensuite, l'expédition est préparée. |
| 2. Quand faut-il solliciter le responsable d'équipe ? | CB07-02.pdf · En cas d'adresse de livraison divergente avant l'expédition, consulter le responsable d'équipe. Cette exception a été ajoutée lors de l'intégration. |
| 3. Qu'est-ce qui distingue ce cas du déroulement standard ? | CB07-03.pdf · Pour la commande de remplacement E5, une nouvelle adresse de livraison a été signalée le matin. La commande contient encore l'adresse précédente. |
| 4. Qui reçoit la demande ? | CB07-04.xlsx · Le service client reçoit la demande. L'équipe expédition traite la remise au transporteur. |
| 5. Quand l'exception est-elle exercée ? | CB07-05.docx · Le deuxième jour de travail, l'intérimaire exerce d'abord une commande standard, puis un cas d'exception. |
| 6. Qui vérifie les écarts ? | CB07-06.csv · Le responsable d'équipe vérifie les écarts. L'intérimaire ne peut préparer la livraison qu'après le retour documenté. |
| 7. Pour quelle commande les adresses correspondaient-elles ? | CB07-07.pdf · Pour la commande de remplacement E4, les deux adresses correspondaient. L'équipe a pu préparer l'expédition normalement. |
| 8. Sur quelle liste figure E5 ? | CB07-08.png · E5 a été déplacé sur la liste d'attente pour clarification d'adresse. Une étiquette d'expédition n'a pas été générée. |
| 9. Sous quelle rubrique se trouve l'adresse de livraison ? | CB07-09.md · Dans le nouveau formulaire, l'adresse figure sous Livraison. L'adresse de facturation est affichée séparément. |
| 10. Que vérifie la collègue avant l'impression ? | CB07-10.docx · Pour les demandes urgentes, on oublie facilement cette exception. La collègue expérimentée compare les deux adresses avant chaque impression. |
| 11. Qui a validé la nouvelle adresse pour E5 ? | Non étayé dans les documents d'exercice. |
| 12. Quel numéro d'expédition E5 a-t-il reçu ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB07-02.pdf · Remise contrôlée A2

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB07-11.pdf · Ancienne liste de contrôle · Pour les livraisons de remplacement urgentes, imprimer immédiatement l'étiquette. Version historique antérieure à la mise en place du contrôle d'adresse.

**Écart ou justificatif manquant** · CB07-12.pdf · Demande de confirmation en attente · La confirmation pour E5 a été demandée. Aucun avis d'expédition n'est encore disponible.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

La consigne A1 autorise l'envoi de remplacement après vérification de l'adresse. La passation A2 exige un contact en cas d'adresse de livraison différente. Le cas A3 mentionne une nouvelle adresse de livraison.

La nouvelle collègue repère l'exception et clarifie l'adresse avant l'envoi. La responsable d'équipe complète la consigne après vérification.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Responsable d'équipe

**Identifiant du dossier** · Étape du processus

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Exceptions correctement reconnues lors d'un test à l'aveugle

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
