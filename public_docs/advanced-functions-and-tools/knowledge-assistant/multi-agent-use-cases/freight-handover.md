# Logistique · Dommage de transport

**À quel point de transfert la première divergence est-elle documentée ?**

**Responsable** · Équipe réclamations

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Liste de colisage, lettre de transport, protocole de réception, descriptions de photos

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Numéro d'expédition et moment

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Délai jusqu'au dossier de preuves complet

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-flow.png" alt="Déroulement · Logistique · Dommage de transport"><figcaption><p>Déroulement · Logistique · Dommage de transport</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB09-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB09-01.pdf | Liste de colisage P1 |
| CB09-02.pdf | Lettre de transport P2 |
| CB09-03.pdf | Réception de marchandise P3 |
| CB09-04.xlsx | Registre d'expédition |
| CB09-05.docx | Ordre de transport |
| CB09-06.csv | Consigne d'emballage |
| CB09-07.pdf | Description d'image |
| CB09-08.png | Liste de contrôle |
| CB09-09.md | Déclaration de dommage |
| CB09-10.docx | Passation de quart |
| CB09-11.pdf | Message non confirmé |
| CB09-12.pdf | Enquête en cours |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
À quel point de transfert la première divergence est-elle documentée ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-files.png" alt="Démarrage rapide dans le chat · À quel point de transfert la première divergence est-elle documentée ?"><figcaption><p>Démarrage rapide dans le chat · À quel point de transfert la première divergence est-elle documentée ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB09 · Logistique** · Fichiers 01 à 10

**CB09 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-kb.png" alt="CB09 · Logistique"><figcaption><p>CB09 · Logistique</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logistique · Dommage de transport. À quel point de transfert la première divergence est-elle documentée ? Identifiant du dossier · Numéro d'expédition et moment.

**Wiki Extraction Focus** · À quel point de transfert la première divergence est-elle documentée ? Classe tous les comptages par heure. Vérifie si le lieu exact de la perte peut être déduit de la dernière quantité confirmée.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-wiki.png" alt="Wiki Extraction Focus · Numéro d&#x27;expédition et moment"><figcaption><p>Wiki Extraction Focus · Numéro d&#x27;expédition et moment</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
À quel point de transfert la première divergence est-elle documentée ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**S9 → contient au départ → 12 cartons**

```text
L'envoi S9 a été emballé à 08 h avec 12 cartons. Le poste de colisage n'a signalé aucun dommage visible.
L'envoi S9 a été pris en charge à 09 h avec 12 cartons. Aucun manquant n'est constaté lors de la remise.
À destination, 11 cartons au total ont été comptés pour S9 à 14 h. La réception a consigné la différence.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Numéro d'expédition et moment.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-extract.png" alt="Extraire vos propres informations · Numéro d&#x27;expédition et moment"><figcaption><p>Extraire vos propres informations · Numéro d&#x27;expédition et moment</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB09 A · Source de données

```text
CB09 A · Dommage de transport
Créez une chronologie par numéro d'expédition avec quantité et état.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB09 · Logistique
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-A.png" alt="CB09 A · Source de données · Logistique"><figcaption><p>CB09 A · Source de données · Logistique</p></figcaption></figure>

### CB09 B · Règle de contrôle

```text
CB09 B · Dommage de transport
Vérifiez la première divergence et listez toutes les lacunes dans la chaîne de transfert. Ne déduisez aucune responsabilité.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB09 · Logistique
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-B.png" alt="CB09 B · Règle de contrôle · Logistique"><figcaption><p>CB09 B · Règle de contrôle · Logistique</p></figcaption></figure>

### CB09 C · Contre-vérification

```text
CB09 C · Dommage de transport
Classe tous les comptages par heure. Vérifie si le lieu exact de la perte peut être déduit de la dernière quantité confirmée. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB09 · Logistique   @CB09 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-C.png" alt="CB09 C · Contre-vérification · Logistique"><figcaption><p>CB09 C · Contre-vérification · Logistique</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
À quel point de transfert la première divergence est-elle documentée ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Expédition S9. La liste de colisage P1 indique à 8h00 12 cartons. La lettre de transport P2 indique à 9h00 12. La réception P3 compte à 14h00 11. Un contrôle intermédiaire manque.
Agent A · Créez une chronologie par numéro d'expédition avec quantité et état.
Agent B · Vérifiez la première divergence et listez toutes les lacunes dans la chaîne de transfert. Ne déduisez aucune responsabilité.
Attendez les deux. Reliez les résultats par Numéro d'expédition et moment. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-9.png" alt="Dans le chat avant l&#x27;envoi · Dommage de transport"><figcaption><p>Dans le chat avant l&#x27;envoi · Dommage de transport</p></figcaption></figure>

### CB09 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB09 D · Dommage de transport
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Numéro d'expédition et moment. CB09 A, CB09 B, CB09 C. À quel point de transfert la première divergence est-elle documentée ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB09 · Logistique   @CB09 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-D.png" alt="Agent principal · Numéro d&#x27;expédition et moment"><figcaption><p>Agent principal · Numéro d&#x27;expédition et moment</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB09 D · Signale les nouveaux écarts de quantité par envoi et le dernier comptage complet. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB09-task.png" alt="Contrôle récurrent · Logistique"><figcaption><p>Contrôle récurrent · Logistique</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Combien de cartons indique le poste de colisage ? | CB09-01.pdf · L'envoi S9 a été emballé à 08 h avec 12 cartons. Le poste de colisage n'a signalé aucun dommage visible. |
| 2. Quand S9 a-t-il été pris en charge par le transporteur ? | CB09-02.pdf · L'envoi S9 a été pris en charge à 09 h avec 12 cartons. Aucun manquant n'est constaté lors de la remise. |
| 3. Combien de cartons ont été comptés à destination ? | CB09-03.pdf · À destination, 11 cartons au total ont été comptés pour S9 à 14 h. La réception a consigné la différence. |
| 4. Quelle commande correspond à S9 ? | CB09-04.xlsx · L'envoi S9 va de l'entrepôt est à l'entrepôt ouest. La référence de la commande est K21. |
| 5. Quel dépôt est prévu pour le transbordement ? | CB09-05.docx · Pour S9, un transbordement est prévu au dépôt centre. Le récépissé de remise doit être rattaché au dossier. |
| 6. Qu'est-ce qui compte comme unité de comptage ? | CB09-06.csv · Un carton correspond à une unité de comptage. Les palettes sont enregistrées séparément. |
| 7. Quelle face de la palette manque sur la photo ? | CB09-07.pdf · La photo du poste de colisage montre des cartons scellés. L'arrière de la palette n'est pas visible. Un comptage complet n'est pas possible à partir de l'image. |
| 8. Quel récépissé manque entre le départ et l'arrivée ? | CB09-08.png · Les documents P1, P2 et P3 sont disponibles. Le récépissé intermédiaire du dépôt manque. |
| 9. Pour quel motif la procédure de vérification a-t-elle été ouverte ? | CB09-09.md · La réception a ouvert à 14 h une procédure de vérification en raison du manquant. Aucun dommage sur le contenu n'est documenté. |
| 10. Quel service la logistique doit-elle contacter ? | CB09-10.docx · La logistique doit demander le récépissé de remise au dépôt. L'heure de la constatation doit être distinguée du moment de la perte. |
| 11. À quelle heure le carton a-t-il réellement été perdu ? | Non étayé dans les documents d'exercice. |
| 12. Qui a causé la perte ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB09-02.pdf · Lettre de transport P2

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB09-11.pdf · Message non confirmé · Il manquerait un carton depuis le départ. Le message ne contient aucune preuve de comptage.

**Écart ou justificatif manquant** · CB09-12.pdf · Enquête en cours · L'enquête sur l'envoi S9 est en cours. Une attribution des responsabilités manque dans les dossiers.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

Expédition S9. La liste de colisage P1 indique à 8h00 12 cartons. La lettre de transport P2 indique à 9h00 12. La réception P3 compte à 14h00 11. Un contrôle intermédiaire manque.

Le premier écart apparaît à 14 h 00. Il manque un carton. La logistique demande le justificatif de remise. Le moment de la perte reste inconnu.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Équipe réclamations

**Identifiant du dossier** · Numéro d'expédition et moment

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Délai jusqu'au dossier de preuves complet

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
