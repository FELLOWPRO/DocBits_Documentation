# Cabinet d'avocats · Préparer un accord amiable

**Quels montants ont réellement été proposés ?**

**Responsable** · Avocate ou avocat en charge

Utilisez exclusivement le dossier fictif L7 pour le cabinet. Conservez les deux collections en interne et limitez l'accès à l'équipe compétente. Séparez les notes internes et les limites de négociation de la correspondance avant toute réponse externe.

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Courrier d'avocat, projet, note interne provenant d'un seul dossier

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Référence de dossier et statut du document

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Projets classés à tort comme offres

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-flow.png" alt="Déroulement · Cabinet d&#x27;avocats · Préparer un accord amiable"><figcaption><p>Déroulement · Cabinet d&#x27;avocats · Préparer un accord amiable</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB05-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB05-01.pdf | Courrier L1 |
| CB05-02.pdf | Projet L2 |
| CB05-03.pdf | Note interne L3 |
| CB05-04.xlsx | Répertoire des dossiers |
| CB05-05.docx | Mandat |
| CB05-06.csv | Mémorandum de créance |
| CB05-07.pdf | Courrier entrant |
| CB05-08.png | Répertoire documentaire |
| CB05-09.md | Procès-verbal de réunion |
| CB05-10.docx | Note de transmission |
| CB05-11.pdf | Aperçu obsolète |
| CB05-12.pdf | Demande en attente |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Quels montants ont réellement été proposés ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-files.png" alt="Démarrage rapide dans le chat · Quels montants ont réellement été proposés ?"><figcaption><p>Démarrage rapide dans le chat · Quels montants ont réellement été proposés ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB05 · Cabinet d'avocats** · Fichiers 01 à 10

**CB05 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-kb.png" alt="CB05 · Cabinet d&#x27;avocats"><figcaption><p>CB05 · Cabinet d&#x27;avocats</p></figcaption></figure>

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

**Knowledge Base Description** · CB05 · Cabinet d'avocats · Préparer un accord amiable. Quels montants ont réellement été proposés ? Identifiant du dossier · Référence de dossier et statut du document.

**Wiki Extraction Focus** · Quels montants ont réellement été proposés ? Travaille exclusivement dans le dossier d'exercice interne L7. Vérifie l'expéditeur, l'envoi et la réserve. Ne communique jamais de montants internes dans un courrier externe.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-wiki.png" alt="Wiki Extraction Focus · Référence de dossier et statut du document"><figcaption><p>Wiki Extraction Focus · Référence de dossier et statut du document</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Quels montants ont réellement été proposés ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**L1 → appartient à → L7**

```text
Dossier L7 du 12 mai. La partie adverse propose 8200 EUR. L'offre est soumise à l'accord de sa direction générale.
Dossier L7. Projet de réponse à 9000 EUR. Le fichier se trouve dans le dossier des projets. Aucun envoi n'a été effectué.
Dossier L7. La limite de négociation interne est de 9500 EUR. Réservé au cabinet compétent. Aucune transmission à la partie adverse.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Référence de dossier et statut du document.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-extract.png" alt="Extraire vos propres informations · Référence de dossier et statut du document"><figcaption><p>Extraire vos propres informations · Référence de dossier et statut du document</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB05 A · Source de données

```text
CB05 A · Préparer un accord amiable
Listez uniquement les déclarations de la partie adverse avec montant, réserve, date et emplacement.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB05 · Cabinet d'avocats
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-A.png" alt="CB05 A · Source de données · Cabinet d&#x27;avocats"><figcaption><p>CB05 A · Source de données · Cabinet d&#x27;avocats</p></figcaption></figure>

### CB05 B · Règle de contrôle

```text
CB05 B · Préparer un accord amiable
Associez chaque montant à une source. Séparez la limite interne, le projet et le courrier reçu.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB05 · Cabinet d'avocats
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-B.png" alt="CB05 B · Règle de contrôle · Cabinet d&#x27;avocats"><figcaption><p>CB05 B · Règle de contrôle · Cabinet d&#x27;avocats</p></figcaption></figure>

### CB05 C · Contre-vérification

```text
CB05 C · Préparer un accord amiable
Travaille exclusivement dans le dossier d'exercice interne L7. Vérifie l'expéditeur, l'envoi et la réserve. Ne communique jamais de montants internes dans un courrier externe. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB05 · Cabinet d'avocats   @CB05 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-C.png" alt="CB05 C · Contre-vérification · Cabinet d&#x27;avocats"><figcaption><p>CB05 C · Contre-vérification · Cabinet d&#x27;avocats</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Quels montants ont réellement été proposés ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Dossier L7 du 12 mai. Le courrier L1 propose 8200 EUR sous réserve d'acceptation. Le projet L2 mentionne 9000 EUR. La note interne L3 mentionne 9500 EUR.
Agent A · Listez uniquement les déclarations de la partie adverse avec montant, réserve, date et emplacement.
Agent B · Associez chaque montant à une source. Séparez la limite interne, le projet et le courrier reçu.
Attendez les deux. Reliez les résultats par Référence de dossier et statut du document. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-5.png" alt="Dans le chat avant l&#x27;envoi · Préparer un accord amiable"><figcaption><p>Dans le chat avant l&#x27;envoi · Préparer un accord amiable</p></figcaption></figure>

### CB05 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB05 D · Préparer un accord amiable
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Référence de dossier et statut du document. CB05 A, CB05 B, CB05 C. Quels montants ont réellement été proposés ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB05 · Cabinet d'avocats   @CB05 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-D.png" alt="Agent principal · Référence de dossier et statut du document"><figcaption><p>Agent principal · Référence de dossier et statut du document</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB05 D · Compare en interne les nouveaux courriers dans L7 avec les brouillons. Demande les approbations manquantes. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB05-task.png" alt="Contrôle récurrent · Cabinet d&#x27;avocats"><figcaption><p>Contrôle récurrent · Cabinet d&#x27;avocats</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quel montant figure dans le courrier reçu ? | CB05-01.pdf · Dossier L7 du 12 mai. La partie adverse propose 8200 EUR. L'offre est soumise à l'accord de sa direction générale. |
| 2. Quel montant figure uniquement dans le projet de réponse ? | CB05-02.pdf · Dossier L7. Projet de réponse à 9000 EUR. Le fichier se trouve dans le dossier des projets. Aucun envoi n'a été effectué. |
| 3. Quel chiffre est exclusivement destiné à la discussion interne ? | CB05-03.pdf · Dossier L7. La limite de négociation interne est de 9500 EUR. Réservé au cabinet compétent. Aucune transmission à la partie adverse. |
| 4. Quelle équipe prend en charge L7 ? | CB05-04.xlsx · L'affaire L7 concerne la facturation d'une prestation de planification. L'équipe Ouest est compétente. |
| 5. Que comprend la préparation ? | CB05-05.docx · Le cabinet doit classer la correspondance et préparer les questions. Une acceptation sera discutée séparément. |
| 6. Quel est le montant de la créance initiale ? | CB05-06.csv · Le client a réclamé 12000 EUR pour la prestation de planification. La créance doit être enregistrée séparément des propositions de règlement amiable. |
| 7. Quand L1 est-il parvenu ? | CB05-07.pdf · Le courrier L1 est parvenu le 12 mai. Il ne contient aucune confirmation d'accord distincte. |
| 8. Dans quelle zone se trouve L3 ? | CB05-08.png · L1 se trouve dans les courriers entrants. L2 se trouve sous Projets. L3 se trouve dans la zone protégée du traitement des dossiers. |
| 9. Quelle question est prioritaire ? | CB05-09.md · Lors de la prochaine réunion, la réserve mentionnée dans L1 doit être clarifiée. La gestion des dossiers doit vérifier la réception d'une confirmation. |
| 10. Quel classement sert à la vérification ? | CB05-10.docx · Les montants du dossier de projets sont souvent confondus avec des offres. Merci de toujours vérifier avec les courriers entrants. |
| 11. À quel jour L2 a-t-il été envoyé ? | CB05-02.pdf · Dossier L7. Projet de réponse à 9000 EUR. Le fichier se trouve dans le dossier des projets. Aucun envoi n'a été effectué. Non étayé dans les documents d'exercice. |
| 12. Qui a confirmé l'accord de la partie adverse ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB05-01.pdf · Courrier L1

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB05-11.pdf · Aperçu obsolète · L'ancien aperçu indique 9000 EUR comme offre reçue. Cette attribution a été reprise d'un nom de fichier et n'est pas vérifiée.

**Écart ou justificatif manquant** · CB05-12.pdf · Demande en attente · L'accord de la direction générale de la partie adverse est-il obtenu ? Aucune réponse n'est classée au dossier.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

Dossier L7 du 12 mai. Le courrier L1 propose 8200 EUR sous réserve d'acceptation. Le projet L2 mentionne 9000 EUR. La note interne L3 mentionne 9500 EUR.

Seuls 8200 EUR proviennent du courrier de la partie adverse. Le cabinet vérifie la réserve et écarte la limite interne de la réponse.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Avocate ou avocat en charge

**Identifiant du dossier** · Référence de dossier et statut du document

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Projets classés à tort comme offres

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
