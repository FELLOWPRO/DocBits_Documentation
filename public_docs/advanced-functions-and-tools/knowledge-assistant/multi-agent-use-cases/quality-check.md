# Qualité · Écart récurrent

**L'action corrective a-t-elle été vérifiée sur le lot suivant ?**

**Responsable** · Direction qualité

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Protocoles de contrôle, liste d'actions, rapport de suivi

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Lot et identifiant d'action

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Actions sans revérification documentée

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-flow.png" alt="Déroulement · Qualité · Écart récurrent"><figcaption><p>Déroulement · Qualité · Écart récurrent</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB11-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB11-01.pdf | Rapport de contrôle Q1 |
| CB11-02.pdf | Procès-verbal des mesures Q2 |
| CB11-03.pdf | Rapport subséquent Q3 |
| CB11-04.xlsx | Registre de lots |
| CB11-05.docx | Convention de contrôle |
| CB11-06.csv | Plan de contrôle |
| CB11-07.pdf | Entrée de maintenance |
| CB11-08.png | Liste d'échantillons |
| CB11-09.md | Mention de modification |
| CB11-10.docx | Passation |
| CB11-11.pdf | Rapport mensuel non vérifié |
| CB11-12.pdf | Libération en attente |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
L'action corrective a-t-elle été vérifiée sur le lot suivant ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-files.png" alt="Démarrage rapide dans le chat · L&#x27;action corrective a-t-elle été vérifiée sur le lot suivant ?"><figcaption><p>Démarrage rapide dans le chat · L&#x27;action corrective a-t-elle été vérifiée sur le lot suivant ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB11 · Qualité** · Fichiers 01 à 10

**CB11 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-kb.png" alt="CB11 · Qualité"><figcaption><p>CB11 · Qualité</p></figcaption></figure>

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

**Knowledge Base Description** · CB11 · Qualité · Écart récurrent. L'action corrective a-t-elle été vérifiée sur le lot suivant ? Identifiant du dossier · Lot et identifiant d'action.

**Wiki Extraction Focus** · L'action corrective a-t-elle été vérifiée sur le lot suivant ? Distingue la clôture des travaux de l'attestation d'entrée en vigueur. Vérifie le champ pour Q9.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-wiki.png" alt="Wiki Extraction Focus · Lot et identifiant d&#x27;action"><figcaption><p>Wiki Extraction Focus · Lot et identifiant d&#x27;action</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
L'action corrective a-t-elle été vérifiée sur le lot suivant ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**M2 → concerne → Q8**

```text
Lot Q8, mesure M2. Le filtre doit être remplacé avant le 15 juin. Pour le lot suivant, une valeur de mesure est requise.
Le remplacement du filtre pour Q8 a été déclaré terminé le 12 juin. L'effet est vérifié séparément.
Dans le rapport pour le lot Q9, le champ valeur de mesure est vide. L'échantillon est réservé pour contrôle.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Lot et identifiant d'action.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-extract.png" alt="Extraire vos propres informations · Lot et identifiant d&#x27;action"><figcaption><p>Extraire vos propres informations · Lot et identifiant d&#x27;action</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB11 A · Source de données

```text
CB11 A · Écart récurrent
Déterminez pour chaque écart l'action convenue et la date cible.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB11 · Qualité
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-A.png" alt="CB11 A · Source de données · Qualité"><figcaption><p>CB11 A · Source de données · Qualité</p></figcaption></figure>

### CB11 B · Règle de contrôle

```text
CB11 B · Écart récurrent
Recherchez dans le rapport de suivi la preuve d'efficacité. Un seul accusé de clôture ne suffit pas.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB11 · Qualité
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-B.png" alt="CB11 B · Règle de contrôle · Qualité"><figcaption><p>CB11 B · Règle de contrôle · Qualité</p></figcaption></figure>

### CB11 C · Contre-vérification

```text
CB11 C · Écart récurrent
Distingue la clôture des travaux de l'attestation d'entrée en vigueur. Vérifie le champ pour Q9. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB11 · Qualité   @CB11 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-C.png" alt="CB11 C · Contre-vérification · Qualité"><figcaption><p>CB11 C · Contre-vérification · Qualité</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
L'action corrective a-t-elle été vérifiée sur le lot suivant ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Lot Q8, action M2. Le rapport Q1 exige un changement de filtre avant le 15 juin. Q2 signale terminé le 12 juin. Pour le lot suivant Q9, Q3 ne contient aucune mesure.
Agent A · Déterminez pour chaque écart l'action convenue et la date cible.
Agent B · Recherchez dans le rapport de suivi la preuve d'efficacité. Un seul accusé de clôture ne suffit pas.
Attendez les deux. Reliez les résultats par Lot et identifiant d'action. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-11.png" alt="Dans le chat avant l&#x27;envoi · Écart récurrent"><figcaption><p>Dans le chat avant l&#x27;envoi · Écart récurrent</p></figcaption></figure>

### CB11 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB11 D · Écart récurrent
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Lot et identifiant d'action. CB11 A, CB11 B, CB11 C. L'action corrective a-t-elle été vérifiée sur le lot suivant ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB11 · Qualité   @CB11 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-D.png" alt="Agent principal · Lot et identifiant d&#x27;action"><figcaption><p>Agent principal · Lot et identifiant d&#x27;action</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB11 D · Vérifie pour les mesures clôturées la valeur mesurée du lot suivant. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB11-task.png" alt="Contrôle récurrent · Qualité"><figcaption><p>Contrôle récurrent · Qualité</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Jusqu'à quand le remplacement est-il prévu ? | CB11-01.pdf · Lot Q8, mesure M2. Le filtre doit être remplacé avant le 15 juin. Pour le lot suivant, une valeur de mesure est requise. |
| 2. Quand la mesure a-t-elle été déclarée terminée ? | CB11-02.pdf · Le remplacement du filtre pour Q8 a été déclaré terminé le 12 juin. L'effet est vérifié séparément. |
| 3. Quelle indication manque dans le rapport subséquent ? | CB11-03.pdf · Dans le rapport pour le lot Q9, le champ valeur de mesure est vide. L'échantillon est réservé pour contrôle. |
| 4. Sur quelle ligne les deux lots ont-ils été fabriqués ? | CB11-04.xlsx · Q9 suit immédiatement Q8. Les deux lots ont été fabriqués sur la ligne 4. |
| 5. Qu'est-ce qui doit être disponible pour la clôture ? | CB11-05.docx · Pour la clôture du contrôle d'efficacité, une valeur de mesure et une évaluation sont requises. |
| 6. Qui évalue le résultat ? | CB11-06.csv · Le laboratoire prend en charge la mesure. L'assurance qualité évalue le résultat. |
| 7. Quel insert a été monté ? | CB11-07.pdf · Lors du remplacement du filtre, l'insert F8 a été monté. L'entrée de maintenance documente uniquement l'exécution. |
| 8. Quel échantillon appartient à Q9 ? | CB11-08.png · L'échantillon pour Q9 porte l'identifiant L6. La liste ne contient aucune valeur de laboratoire. |
| 9. Quels deux états doivent être maintenus séparément ? | CB11-09.md · Depuis juin, la liste des mesures distingue exécuté et efficace. Les deux champs doivent être maintenus séparément. |
| 10. Quel document faut-il demander en cas de champ de mesure vide ? | CB11-10.docx · En cas de champs de mesure vides, l'équipe qualité exige le protocole de laboratoire. Un champ vide n'est pas une valeur nulle. |
| 11. Quelle valeur de mesure a été constatée pour Q9 ? | Non étayé dans les documents d'exercice. |
| 12. Qui a confirmé définitivement l'efficacité ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB11-03.pdf · Rapport subséquent Q3

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB11-11.pdf · Rapport mensuel non vérifié · M2 est efficace. Cette affirmation a été reprise de la mention « terminé ». Aucune mesure n'est jointe.

**Écart ou justificatif manquant** · CB11-12.pdf · Libération en attente · L'évaluation finale attend les documents de laboratoire. Une confirmation manque.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

Lot Q8, action M2. Le rapport Q1 exige un changement de filtre avant le 15 juin. Q2 signale terminé le 12 juin. Pour le lot suivant Q9, Q3 ne contient aucune mesure.

Le changement de filtre est documenté. Le contrôle qualité réclame la mesure pour Q9 avant de confirmer l'efficacité.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Direction qualité

**Identifiant du dossier** · Lot et identifiant d'action

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Actions sans revérification documentée

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
