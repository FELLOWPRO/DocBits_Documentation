# IT · Changement de version

**Quelle consigne de travail devons-nous réviser après la mise à jour ?**

**Responsable** · Responsable produit

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Notes de version, guides internes, dossiers de support nettoyés

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Version et paramètre

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Étapes obsolètes après la mise à jour

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-flow.png" alt="Déroulement · IT · Changement de version"><figcaption><p>Déroulement · IT · Changement de version</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB10-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB10-01.pdf | Note de version I1 |
| CB10-02.pdf | Consigne de travail I2 |
| CB10-03.pdf | Ticket de support I3 |
| CB10-04.xlsx | Répertoire des applications |
| CB10-05.docx | Règle de rédaction |
| CB10-06.csv | Plan de recette |
| CB10-07.pdf | Liste des modifications |
| CB10-08.png | Vue d'ensemble des formations |
| CB10-09.md | Répertoire des illustrations |
| CB10-10.docx | Passation |
| CB10-11.pdf | Note obsolète |
| CB10-12.pdf | Retour en attente |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Quelle consigne de travail devons-nous réviser après la mise à jour ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-files.png" alt="Démarrage rapide dans le chat · Quelle consigne de travail devons-nous réviser après la mise à jour ?"><figcaption><p>Démarrage rapide dans le chat · Quelle consigne de travail devons-nous réviser après la mise à jour ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB10 · IT** · Fichiers 01 à 10

**CB10 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-kb.png" alt="CB10 · IT"><figcaption><p>CB10 · IT</p></figcaption></figure>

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

**Knowledge Base Description** · CB10 · IT · Changement de version. Quelle consigne de travail devons-nous réviser après la mise à jour ? Identifiant du dossier · Version et paramètre.

**Wiki Extraction Focus** · Quelle consigne de travail devons-nous réviser après la mise à jour ? Détermine si le processus a changé lui-même ou seulement sa désignation. Recherche le point concerné dans l'instruction.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-wiki.png" alt="Wiki Extraction Focus · Version et paramètre"><figcaption><p>Wiki Extraction Focus · Version et paramètre</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Quelle consigne de travail devons-nous réviser après la mise à jour ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**R4 → remplace l'envoi immédiat par → Envoi direct**

```text
Depuis R4, l'option précédemment nommée Envoi immédiat s'appelle désormais Envoi direct. La fonction reste au même endroit.
L'étape 3 du guide pour R3 exige la sélection de l'option Envoi immédiat. Le guide a été rédigé avant le changement.
Après le passage à R4, le représentant ne trouve plus l'option indiquée à l'étape 3.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Version et paramètre.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-extract.png" alt="Extraire vos propres informations · Version et paramètre"><figcaption><p>Extraire vos propres informations · Version et paramètre</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB10 A · Source de données

```text
CB10 A · Changement de version
Listez les paramètres modifiés avec l'appellation précédente et la nouvelle.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-A.png" alt="CB10 A · Source de données · IT"><figcaption><p>CB10 A · Source de données · IT</p></figcaption></figure>

### CB10 B · Règle de contrôle

```text
CB10 B · Changement de version
Recherchez les guides et les dossiers contenant les anciennes appellations. Indiquez chaque étape concernée.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-B.png" alt="CB10 B · Règle de contrôle · IT"><figcaption><p>CB10 B · Règle de contrôle · IT</p></figcaption></figure>

### CB10 C · Contre-vérification

```text
CB10 C · Changement de version
Détermine si le processus a changé lui-même ou seulement sa désignation. Recherche le point concerné dans l'instruction. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB10 · IT   @CB10 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-C.png" alt="CB10 C · Contre-vérification · IT"><figcaption><p>CB10 C · Contre-vérification · IT</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Quelle consigne de travail devons-nous réviser après la mise à jour ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La version R4 renomme dans la note I1 l'option Envoi immédiat en Envoi direct. Le guide I2 utilise Envoi immédiat à l'étape 3. Le ticket I3 renvoie à l'étape 3.
Agent A · Listez les paramètres modifiés avec l'appellation précédente et la nouvelle.
Agent B · Recherchez les guides et les dossiers contenant les anciennes appellations. Indiquez chaque étape concernée.
Attendez les deux. Reliez les résultats par Version et paramètre. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-10.png" alt="Dans le chat avant l&#x27;envoi · Changement de version"><figcaption><p>Dans le chat avant l&#x27;envoi · Changement de version</p></figcaption></figure>

### CB10 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB10 D · Changement de version
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Version et paramètre. CB10 A, CB10 B, CB10 C. Quelle consigne de travail devons-nous réviser après la mise à jour ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB10 · IT   @CB10 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-D.png" alt="Agent principal · Version et paramètre"><figcaption><p>Agent principal · Version et paramètre</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB10 D · Vérifie lors des nouvelles versions les termes dans les instructions et rassemble les étapes concernées. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB10-task.png" alt="Contrôle récurrent · IT"><figcaption><p>Contrôle récurrent · IT</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Comment s'appelle l'option depuis R4 ? | CB10-01.pdf · Depuis R4, l'option précédemment nommée Envoi immédiat s'appelle désormais Envoi direct. La fonction reste au même endroit. |
| 2. Quelle étape contient l'ancienne dénomination ? | CB10-02.pdf · L'étape 3 du guide pour R3 exige la sélection de l'option Envoi immédiat. Le guide a été rédigé avant le changement. |
| 3. À quoi renvoie le ticket ? | CB10-03.pdf · Après le passage à R4, le représentant ne trouve plus l'option indiquée à l'étape 3. |
| 4. Qui maintient le guide ? | CB10-04.xlsx · La boîte de dialogue d'expédition est associée au module Commandes. La rédaction produit est responsable. |
| 5. Que faut-il vérifier en plus du déroulement ? | CB10-05.docx · Après chaque renommage, la rédaction vérifie, en plus du déroulement, également les légendes d'images et les mots-clés de recherche. |
| 6. Que la personne testante doit-elle trouver sans aide ? | CB10-06.csv · Une nouvelle personne doit trouver l'option avec le guide révisé sans aide. L'observation est consignée dans la fiche de test. |
| 7. Qu'est-ce qui reste inchangé selon la liste des modifications ? | CB10-07.pdf · La modification est consignée sous la tâche U4. Le raccourci clavier reste identique. |
| 8. Quel guide utilise le cours d'introduction ? | CB10-08.png · Le cours d'introduction renvoie à I2. La prochaine formation commence lundi. |
| 9. Quelle version montre l'ancienne image ? | CB10-09.md · La capture dans la section Expédition montre encore la version R3. La rédaction a prévu un remplacement. |
| 10. Quel lien l'équipe vérifie-t-elle en plus ? | CB10-10.docx · Après le remplacement du guide, ouvrir aussi le lien dans le ticket I3. La réponse du support renvoie à la même section. |
| 11. Qui a validé le nouveau guide ? | Non étayé dans les documents d'exercice. |
| 12. Combien de personnes ont testé avec succès la nouvelle étape ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB10-01.pdf · Note de version I1

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB10-11.pdf · Note obsolète · Rien n'a été modifié dans la boîte de dialogue. Cette affirmation provient d'une préversion sans validation finale.

**Écart ou justificatif manquant** · CB10-12.pdf · Retour en attente · Le guide révisé est en attente de vérification. Le résultat du test manque encore.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

La version R4 renomme dans la note I1 l'option Envoi immédiat en Envoi direct. Le guide I2 utilise Envoi immédiat à l'étape 3. Le ticket I3 renvoie à l'étape 3.

La rédaction met à jour l'étape 3 et vérifie le renvoi dans le dossier de support. Elle demande à une nouvelle personne de trouver l'option.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Responsable produit

**Identifiant du dossier** · Version et paramètre

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Étapes obsolètes après la mise à jour

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
