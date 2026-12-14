# Service · Réclamation

**Le nouveau défaut a-t-il la même cause que le dernier ?**

**Responsable** · Direction du service

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Tickets d'incident, notes de version, rapports d'intervention

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Série et version

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Cas avec solution prouvée dès le premier échange

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-flow.png" alt="Déroulement · Service · Réclamation"><figcaption><p>Déroulement · Service · Réclamation</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB04-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB04-01.pdf | Ticket d'incident F1 |
| CB04-02.pdf | Rapport d'intervention F2 |
| CB04-03.pdf | Plan de test F3 |
| CB04-04.xlsx | Répertoire des appareils |
| CB04-05.docx | Accord de service |
| CB04-06.csv | Note de version |
| CB04-07.pdf | Historique du support |
| CB04-08.png | Fiche de diagnostic |
| CB04-09.md | Note de maintenance |
| CB04-10.docx | Transmission |
| CB04-11.pdf | Note non vérifiée |
| CB04-12.pdf | Question en attente |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Le nouveau défaut a-t-il la même cause que le dernier ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-files.png" alt="Démarrage rapide dans le chat · Le nouveau défaut a-t-il la même cause que le dernier ?"><figcaption><p>Démarrage rapide dans le chat · Le nouveau défaut a-t-il la même cause que le dernier ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB04 · Service** · Fichiers 01 à 10

**CB04 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-kb.png" alt="CB04 · Service"><figcaption><p>CB04 · Service</p></figcaption></figure>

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

**Knowledge Base Description** · CB04 · Service · Réclamation. Le nouveau défaut a-t-il la même cause que le dernier ? Identifiant du dossier · Série et version.

**Wiki Extraction Focus** · Le nouveau défaut a-t-il la même cause que le dernier ? Confronte la supposition de rupture de câble à la version respective. Nomme l'essai manquant.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-wiki.png" alt="Wiki Extraction Focus · Série et version"><figcaption><p>Wiki Extraction Focus · Série et version</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Le nouveau défaut a-t-il la même cause que le dernier ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**M4 → signale → E7**

```text
L'appareil M4 affiche E7 après le démarrage. La version 3.2 est installée. Un redémarrage n'a pas supprimé le message.
Sur l'appareil précédent M4 en version 3.1, E7 est apparu après une rupture de câble. Après le remplacement, le message a disparu.
Un test spécifique est prévu pour le M4 en version 3.2. Le poste de test est réservé. Aucun protocole n'est encore disponible.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Série et version.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-extract.png" alt="Extraire vos propres informations · Série et version"><figcaption><p>Extraire vos propres informations · Série et version</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB04 A · Source de données

```text
CB04 A · Réclamation
Comparez les symptômes, la série et le niveau logiciel. Traitez les similarités comme des indices.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB04 · Service
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-A.png" alt="CB04 A · Source de données · Service"><figcaption><p>CB04 A · Source de données · Service</p></figcaption></figure>

### CB04 B · Règle de contrôle

```text
CB04 B · Réclamation
Vérifiez quelles actions ont été documentées pour ce niveau précis et si le défaut est revenu.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB04 · Service
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-B.png" alt="CB04 B · Règle de contrôle · Service"><figcaption><p>CB04 B · Règle de contrôle · Service</p></figcaption></figure>

### CB04 C · Contre-vérification

```text
CB04 C · Réclamation
Confronte la supposition de rupture de câble à la version respective. Nomme l'essai manquant. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB04 · Service   @CB04 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-C.png" alt="CB04 C · Contre-vérification · Service"><figcaption><p>CB04 C · Contre-vérification · Service</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Le nouveau défaut a-t-il la même cause que le dernier ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Le ticket F1 signale E7 sur le modèle M4 en version 3.2. Le rapport F2 décrit E7 sur M4 en version 3.1 après une coupure de câble. Un test pour la 3.2 manque.
Agent A · Comparez les symptômes, la série et le niveau logiciel. Traitez les similarités comme des indices.
Agent B · Vérifiez quelles actions ont été documentées pour ce niveau précis et si le défaut est revenu.
Attendez les deux. Reliez les résultats par Série et version. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-4.png" alt="Dans le chat avant l&#x27;envoi · Réclamation"><figcaption><p>Dans le chat avant l&#x27;envoi · Réclamation</p></figcaption></figure>

### CB04 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB04 D · Réclamation
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Série et version. CB04 A, CB04 B, CB04 C. Le nouveau défaut a-t-il la même cause que le dernier ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB04 · Service   @CB04 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-D.png" alt="Agent principal · Série et version"><figcaption><p>Agent principal · Série et version</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB04 D · Trie les nouveaux signalements E7 par version. Liste séparément les causes non vérifiées. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB04-task.png" alt="Contrôle récurrent · Service"><figcaption><p>Contrôle récurrent · Service</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quelle version provoque la nouvelle erreur ? | CB04-01.pdf · L'appareil M4 affiche E7 après le démarrage. La version 3.2 est installée. Un redémarrage n'a pas supprimé le message. |
| 2. Quelle cause a été trouvée sur l'appareil précédent ? | CB04-02.pdf · Sur l'appareil précédent M4 en version 3.1, E7 est apparu après une rupture de câble. Après le remplacement, le message a disparu. |
| 3. Quelle preuve manque pour la nouvelle version ? | CB04-03.pdf · Un test spécifique est prévu pour le M4 en version 3.2. Le poste de test est réservé. Aucun protocole n'est encore disponible. |
| 4. Quel numéro de série porte l'appareil actuel ? | CB04-04.xlsx · Le M4 du site Est porte le numéro de série 430. L'appareil précédent portait le numéro 419. |
| 5. Quelles informations la direction technique reçoit-elle ? | CB04-05.docx · En cas d'incidents répétés, la direction technique reçoit les numéros de dossier et les niveaux de version des deux appareils. |
| 6. Qu'est-ce qui a changé au démarrage ? | CB04-06.csv · Depuis la version 3.2, l'auto-test est déclenché plus tôt au démarrage. La description de E7 reste identique. |
| 7. Combien de fois le message est-il apparu en une vacation ? | CB04-07.pdf · La cliente a signalé l'incident à 10 h. Le message est apparu trois fois en une seule vacation. |
| 8. Qu'est-ce qui manque en plus du niveau de version connu ? | CB04-08.png · L'analyse nécessite le journal de démarrage et le niveau de version. Le niveau de version a déjà été relevé. |
| 9. Quel composant a été remplacé en avril ? | CB04-09.md · L'appareil 430 a reçu un nouveau pupitre de commande en avril. Aucun remplacement de câble n'est consigné. |
| 10. Qu'est-ce que le service client demande en premier pour E7 ? | CB04-10.docx · Pour E7, toujours demander le numéro de version en premier. Des codes d'erreur identiques avaient eu par le passé des causes différentes. |
| 11. Quelle cause a été confirmée sur l'appareil actuel ? | Non étayé dans les documents d'exercice. |
| 12. À quel jour l'incident actuel a-t-il été définitivement résolu ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB04-02.pdf · Rapport d'intervention F2

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB04-11.pdf · Note non vérifiée · Supposition du service de garde. Probablement une rupture de câble à nouveau. L'appareil n'a pas encore été examiné.

**Écart ou justificatif manquant** · CB04-12.pdf · Question en attente · Merci d'ajouter le prochain résultat de test au ticket. Ensuite, la suite du traitement pourra être décidée.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

Le ticket F1 signale E7 sur le modèle M4 en version 3.2. Le rapport F2 décrit E7 sur M4 en version 3.1 après une coupure de câble. Un test pour la 3.2 manque.

Le code défaut correspond. Pour la version plus récente, la cause reste ouverte. Le service demande le protocole d'essai.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Direction du service

**Identifiant du dossier** · Série et version

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Cas avec solution prouvée dès le premier échange

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
