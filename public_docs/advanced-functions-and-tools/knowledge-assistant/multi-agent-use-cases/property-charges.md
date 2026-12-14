# Immobilier · Vérifier les charges

**Quelle prestation a été facturée deux fois ?**

**Responsable** · Gestion immobilière

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Contrat d'entretien, rapports du gardien, factures

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Bâtiment, période et prestation

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Positions saisies en double à revérifier

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-flow.png" alt="Déroulement · Immobilier · Vérifier les charges"><figcaption><p>Déroulement · Immobilier · Vérifier les charges</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB06-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB06-01.pdf | Contrat de maintenance V1 |
| CB06-02.pdf | Rapport d'intervention V2 |
| CB06-03.pdf | Facture V3 |
| CB06-04.xlsx | Répertoire des sites |
| CB06-05.docx | Grille tarifaire |
| CB06-06.csv | Description des prestations |
| CB06-07.pdf | Rapport du gardien |
| CB06-08.png | Liste mensuelle |
| CB06-09.md | Avenant |
| CB06-10.docx | Note de transmission |
| CB06-11.pdf | Projet de vérification |
| CB06-12.pdf | Demande au prestataire |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Quelle prestation a été facturée deux fois ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-files.png" alt="Démarrage rapide dans le chat · Quelle prestation a été facturée deux fois ?"><figcaption><p>Démarrage rapide dans le chat · Quelle prestation a été facturée deux fois ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB06 · Immobilier** · Fichiers 01 à 10

**CB06 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-kb.png" alt="CB06 · Immobilier"><figcaption><p>CB06 · Immobilier</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Immobilier · Vérifier les charges. Quelle prestation a été facturée deux fois ? Identifiant du dossier · Bâtiment, période et prestation.

**Wiki Extraction Focus** · Quelle prestation a été facturée deux fois ? Vérifie si une deuxième intervention est documentée. Sépare l'anomalie d'un double calcul confirmé.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-wiki.png" alt="Wiki Extraction Focus · Bâtiment, période et prestation"><figcaption><p>Wiki Extraction Focus · Bâtiment, période et prestation</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Quelle prestation a été facturée deux fois ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**W4 → concerne → Bâtiment B**

```text
Maison B. La forfaitisation pour la maintenance W4 comprend en mars un déplacement sur site. Les interventions supplémentaires nécessitent une affectation propre.
Le technicien documente en mars une visite à la Maison B pour la maintenance W4. Un second déplacement n'est pas mentionné.
Maison B, mars. En plus de la forfaitisation, un déplacement de 85 EUR est facturé pour W4.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Bâtiment, période et prestation.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-extract.png" alt="Extraire vos propres informations · Bâtiment, période et prestation"><figcaption><p>Extraire vos propres informations · Bâtiment, période et prestation</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB06 A · Source de données

```text
CB06 A · Vérifier les charges
Déterminez pour chaque bâtiment les prestations incluses dans le forfait.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB06 · Immobilier
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-A.png" alt="CB06 A · Source de données · Immobilier"><figcaption><p>CB06 A · Source de données · Immobilier</p></figcaption></figure>

### CB06 B · Règle de contrôle

```text
CB06 B · Vérifier les charges
Associez les prestations supplémentaires facturées aux rapports d'intervention.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB06 · Immobilier
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-B.png" alt="CB06 B · Règle de contrôle · Immobilier"><figcaption><p>CB06 B · Règle de contrôle · Immobilier</p></figcaption></figure>

### CB06 C · Contre-vérification

```text
CB06 C · Vérifier les charges
Vérifie si une deuxième intervention est documentée. Sépare l'anomalie d'un double calcul confirmé. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB06 · Immobilier   @CB06 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-C.png" alt="CB06 C · Contre-vérification · Immobilier"><figcaption><p>CB06 C · Contre-vérification · Immobilier</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Quelle prestation a été facturée deux fois ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
Bâtiment B en mars. Le contrat V1 inclut le déplacement pour l'entretien W4. Le rapport V2 confirme W4. La facture V3 facture en plus 85 EUR de déplacement.
Agent A · Déterminez pour chaque bâtiment les prestations incluses dans le forfait.
Agent B · Associez les prestations supplémentaires facturées aux rapports d'intervention.
Attendez les deux. Reliez les résultats par Bâtiment, période et prestation. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-6.png" alt="Dans le chat avant l&#x27;envoi · Vérifier les charges"><figcaption><p>Dans le chat avant l&#x27;envoi · Vérifier les charges</p></figcaption></figure>

### CB06 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB06 D · Vérifier les charges
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Bâtiment, période et prestation. CB06 A, CB06 B, CB06 C. Quelle prestation a été facturée deux fois ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB06 · Immobilier   @CB06 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-D.png" alt="Agent principal · Bâtiment, période et prestation"><figcaption><p>Agent principal · Bâtiment, période et prestation</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB06 D · Vérifie par objet et par mois quelle intervention est déjà incluse dans la forfaitisation. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB06-task.png" alt="Contrôle récurrent · Immobilier"><figcaption><p>Contrôle récurrent · Immobilier</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quel déplacement est inclus dans la forfaitisation ? | CB06-01.pdf · Maison B. La forfaitisation pour la maintenance W4 comprend en mars un déplacement sur site. Les interventions supplémentaires nécessitent une affectation propre. |
| 2. Combien de déplacements le rapport documente-t-il ? | CB06-02.pdf · Le technicien documente en mars une visite à la Maison B pour la maintenance W4. Un second déplacement n'est pas mentionné. |
| 3. Quel montant est facturé en supplément ? | CB06-03.pdf · Maison B, mars. En plus de la forfaitisation, un déplacement de 85 EUR est facturé pour W4. |
| 4. Quelle identification porte la Maison B ? | CB06-04.xlsx · La Maison B appartient à la propriété Lindenhof. L'identification du site est B04. |
| 5. Combien coûte un déplacement commandé séparément ? | CB06-05.docx · Un déplacement supplémentaire commandé séparément coûte 85 EUR. La commande doit indiquer le motif. |
| 6. Comment les pièces de rechange sont-elles facturées ? | CB06-06.csv · La maintenance W4 comprend l'inspection visuelle et une inscription dans le registre des installations. Les pièces de rechange sont facturées séparément. |
| 7. Quelle opération figure dans le rapport du gardien ? | CB06-07.pdf · Le gardien a ouvert la local technique au service de maintenance. La visite a été enregistrée sous W4. |
| 8. Quelle opération concerne la Maison C ? | CB06-08.png · En mars, W4 à la Maison B et W5 à la Maison C sont enregistrés. Les opérations concernent des sites différents. |
| 9. À partir de quel mois la modification s'applique-t-elle ? | CB06-09.md · À partir d'avril, une nouvelle forfaitisation s'applique. Pour mars, l'accord précédent reste applicable. |
| 10. Quels sont les trois critères à vérifier ? | CB06-10.docx · Avant toute question, vérifier conjointement le site, le mois et le numéro de maintenance. Les prix de déplacement seuls ne constituent pas une preuve de double facturation. |
| 11. Qui a commandé un second déplacement ? | Non étayé dans les documents d'exercice. |
| 12. Quand un avoir est-il parvenu ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB06-01.pdf · Contrat de maintenance V1

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB06-11.pdf · Projet de vérification · Dans le projet, le déplacement pour W4 a été marqué comme déplacement supplémentaire. Aucune commande distincte n'est jointe au projet.

**Écart ou justificatif manquant** · CB06-12.pdf · Demande au prestataire · Merci d'affecter la ligne de déplacement à une intervention. Aucune réponse n'a encore été enregistrée.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

Bâtiment B en mars. Le contrat V1 inclut le déplacement pour l'entretien W4. Le rapport V2 confirme W4. La facture V3 facture en plus 85 EUR de déplacement.

La gestion clarifie les 85 EUR avec le prestataire. Le rattachement à W4 justifie une question, pas encore une réduction.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Gestion immobilière

**Identifiant du dossier** · Bâtiment, période et prestation

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Positions saisies en double à revérifier

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
