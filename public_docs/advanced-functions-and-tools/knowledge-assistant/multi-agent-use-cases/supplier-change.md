# Achats · Changement de fournisseur

**Quels composants devons-nous repasser en revue lors d'un changement ?**

**Responsable** · Achats et direction qualité

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Nomenclature, avis de modification, liste de validation

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Article et révision

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Articles sans preuve correspondante

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-flow.png" alt="Déroulement · Achats · Changement de fournisseur"><figcaption><p>Déroulement · Achats · Changement de fournisseur</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB01-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB01-01.pdf | Nomenclature S1 |
| CB01-02.pdf | Avis de modification S2 |
| CB01-03.pdf | Liste d'homologation S3 |
| CB01-04.xlsx | Fiche article |
| CB01-05.docx | Contrat-cadre |
| CB01-06.csv | Offre de prix |
| CB01-07.pdf | Réception marchandises |
| CB01-08.png | Instruction d'essai |
| CB01-09.md | Plan de livraison |
| CB01-10.docx | Note de passation |
| CB01-11.pdf | Demande de clarification à Südform |
| CB01-12.pdf | Projet non vérifié |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Quels composants devons-nous repasser en revue lors d'un changement ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-files.png" alt="Démarrage rapide dans le chat · Quels composants devons-nous repasser en revue lors d&#x27;un changement ?"><figcaption><p>Démarrage rapide dans le chat · Quels composants devons-nous repasser en revue lors d&#x27;un changement ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB01 · Achats** · Fichiers 01 à 10

**CB01 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-kb.png" alt="CB01 · Achats"><figcaption><p>CB01 · Achats</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Achats · Changement de fournisseur. Quels composants devons-nous repasser en revue lors d'un changement ? Identifiant du dossier · Article et révision.

**Wiki Extraction Focus** · Quels composants devons-nous repasser en revue lors d'un changement ? Recherche une approbation portant exactement la même révision et le même fournisseur. L'ancienne approbation suffit-elle ?

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-wiki.png" alt="Wiki Extraction Focus · Article et révision"><figcaption><p>Wiki Extraction Focus · Article et révision</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Quels composants devons-nous repasser en revue lors d'un changement ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**D7/B → remplace → D7/A**

```text
Le groupe de montage G4 contient le joint D7/A. Une pièce est prévue par ensemble.
À partir du lot 41, D7/B remplace le joint D7/A précédent dans G4. Le plan reste inchangé.
Seul l'article D7 en révision A est vérifié et homologué. L'homologation vaut pour le fournisseur habituel Nordwerk.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Article et révision.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-extract.png" alt="Extraire vos propres informations · Article et révision"><figcaption><p>Extraire vos propres informations · Article et révision</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB01 A · Source de données

```text
CB01 A · Changement de fournisseur
Associez les anciennes et les nouvelles références article. Signalez les associations non résolues.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB01 · Achats
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-A.png" alt="CB01 A · Source de données · Achats"><figcaption><p>CB01 A · Source de données · Achats</p></figcaption></figure>

### CB01 B · Règle de contrôle

```text
CB01 B · Changement de fournisseur
Déterminez à quelle référence article et à quelle révision chaque validation se rapporte.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB01 · Achats
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-B.png" alt="CB01 B · Règle de contrôle · Achats"><figcaption><p>CB01 B · Règle de contrôle · Achats</p></figcaption></figure>

### CB01 C · Contre-vérification

```text
CB01 C · Changement de fournisseur
Recherche une approbation portant exactement la même révision et le même fournisseur. L'ancienne approbation suffit-elle ? Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB01 · Achats   @CB01 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-C.png" alt="CB01 C · Contre-vérification · Achats"><figcaption><p>CB01 C · Contre-vérification · Achats</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Quels composants devons-nous repasser en revue lors d'un changement ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La nomenclature S1 indique D7/A. La modification S2 remplace D7/A par D7/B. La validation S3 ne mentionne que D7/A.
Agent A · Associez les anciennes et les nouvelles références article. Signalez les associations non résolues.
Agent B · Déterminez à quelle référence article et à quelle révision chaque validation se rapporte.
Attendez les deux. Reliez les résultats par Article et révision. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-1.png" alt="Dans le chat avant l&#x27;envoi · Changement de fournisseur"><figcaption><p>Dans le chat avant l&#x27;envoi · Changement de fournisseur</p></figcaption></figure>

### CB01 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB01 D · Changement de fournisseur
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Article et révision. CB01 A, CB01 B, CB01 C. Quels composants devons-nous repasser en revue lors d'un changement ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB01 · Achats   @CB01 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-D.png" alt="Agent principal · Article et révision"><figcaption><p>Agent principal · Article et révision</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB01 D · Vérifie à chaque nouvelle révision l'approbation et dresse la liste des articles non éclaircis. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB01-task.png" alt="Contrôle récurrent · Achats"><figcaption><p>Contrôle récurrent · Achats</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quelle révision figure dans la nomenclature d'origine ? | CB01-01.pdf · Le groupe de montage G4 contient le joint D7/A. Une pièce est prévue par ensemble. |
| 2. À partir de quel lot D7/B est-il prévu ? | CB01-02.pdf · À partir du lot 41, D7/B remplace le joint D7/A précédent dans G4. Le plan reste inchangé. |
| 3. Quelle révision couvre l'homologation documentée ? | CB01-03.pdf · Seul l'article D7 en révision A est vérifié et homologué. L'homologation vaut pour le fournisseur habituel Nordwerk. |
| 4. Que désigne la lettre après la barre oblique ? | CB01-04.xlsx · Le joint D7 appartient au groupe de marchandises 04. La lettre après la barre oblique désigne la révision. |
| 5. Qui confirme la vérification ? | CB01-05.docx · Le nouveau fournisseur Südform annonce par écrit les modifications avant la première livraison. Le service qualité confirme la vérification par révision. |
| 6. Quelle quantité minimale s'applique au prix proposé ? | CB01-06.csv · Südform propose D7/B à partir de 200 pièces à 46 EUR la pièce. Le délai de livraison est de 15 jours ouvrés. |
| 7. Quel est le statut de la livraison d'échantillons ? | CB01-07.pdf · Lors de la livraison d'échantillons M8, cinq pièces marquées D7/B sont parvenues. La livraison est bloquée. |
| 8. Quel rapport exige la procédure de laboratoire ? | CB01-08.png · Pour chaque nouvelle révision, le laboratoire d'essais doit établir un rapport matière. Une simple comparaison dimensionnelle ne suffit pas. |
| 9. Pour quelle ligne le premier lot modifié est-il destiné ? | CB01-09.md · Le lot 41 est planifié pour la ligne 3. Avant la mise à disposition, les achats vérifient le marquage de blocage. |
| 10. Quel surnom les achats utilisent-ils ? | CB01-10.docx · Aux achats, l'article est souvent appelé Anneau 7. Pour les demandes au laboratoire, toujours indiquer la révision complète. |
| 11. Quand le rapport matière demandé est-il arrivé ? | Non étayé dans les documents d'exercice. |
| 12. Qui a signé l'homologation de série pour D7/B ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB01-03.pdf · Liste d'homologation S3

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB01-11.pdf · Demande de clarification à Südform · Merci d'envoyer le rapport matière pour D7/B. La réception marchandises attend une confirmation écrite.

**Écart ou justificatif manquant** · CB01-12.pdf · Projet non vérifié · Proposition pour le rapport mensuel. Toutes les variantes de D7 sont homologuées. Ce texte est un projet sans signature.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

La nomenclature S1 indique D7/A. La modification S2 remplace D7/A par D7/B. La validation S3 ne mentionne que D7/A.

La validation manque pour D7/B. Les achats demandent la nouvelle révision avant de commander.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Achats et direction qualité

**Identifiant du dossier** · Article et révision

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Articles sans preuve correspondante

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
