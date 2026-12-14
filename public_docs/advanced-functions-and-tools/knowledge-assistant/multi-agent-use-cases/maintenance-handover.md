# Maintenance · Transmettre les connaissances avant le départ à la retraite

**Laquelle des deux pompes identiques a été modifiée ?**

**Responsable** · Responsable d'équipe

Les captures de l’environnement de test montrent la préparation de la demande. Vérifiez ensuite chaque réponse dans les documents originaux.

## 1. Votre tâche

Quelle information retenir quand deux documents se contredisent ? Comparez les versions et notez les justificatifs qui manquent.

**Jusqu'à présent** · Comparez les documents à la main et notez les questions ouvertes. **Documents** · Procès-verbal de passation, carnet de maintenance, liste de pièces détachées

**Avec Company Brain** · Vérifiez d'abord les écarts signalés et ouvrez les pièces justificatives. **Identifiant du dossier** · Numéro de série

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Questions de l'intérimaire avant le bon choix de la pièce

### Sécuriser le savoir d'expérience avant la retraite

Demandez à une personne expérimentée de parcourir à voix haute un cas difficile. Interrogez-la sur les surnoms, les exceptions, les signes d'alerte et la dernière source fiable. Notez aussi quand elle demande de l'aide. Faites confirmer le compte rendu par la personne compétente.

Six mois avant le départ, vous relevez les décisions récurrentes. Trois mois avant, l'intérimaire mène seule un dossier. Le dernier mois, l'équipe comble les lacunes de savoir, vérifie les droits et désigne une personne responsable pour chaque consigne.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-flow.png" alt="Déroulement · Maintenance · Transmettre les connaissances avant le départ à la retraite"><figcaption><p>Déroulement · Maintenance · Transmettre les connaissances avant le départ à la retraite</p></figcaption></figure>

## 2. Télécharger les fichiers

[Paquet d'exercice avec douze documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/CB02-fr.zip)

Décompressez le ZIP. N'utilisez que le paquet de cette page. Les trois premiers fichiers constituent le cas central. Dans 04 à 10, vous trouverez le contexte et les responsabilités. 11 et 12 contiennent une question ouverte et une contradiction possible.

Si un type de fichier est manquant dans votre environnement, utilisez pour cette étape une copie PDF consultable. Vérifiez le texte reconnu sur l'image. Ouvrez également la ligne d'origine pour les tableaux.

| Identifiant du dossier | Source de données |
| --- | --- |
| CB02-01.pdf | Procès-verbal de passation H1 |
| CB02-02.pdf | Carnet de maintenance H2 |
| CB02-03.pdf | Catalogue de pièces détachées H3 |
| CB02-04.xlsx | Registre des installations |
| CB02-05.docx | Contrat de maintenance |
| CB02-06.csv | Mode opératoire |
| CB02-07.pdf | Stock |
| CB02-08.png | Rapport de dysfonctionnement |
| CB02-09.md | Preuve de modification |
| CB02-10.docx | Entretien d'expert |
| CB02-11.pdf | Demande de clarification du remplaçant |
| CB02-12.pdf | Ancienne liste de stock |

## 3. Démarrage rapide dans le chat

Ouvrez un nouveau chat. Joignez via le trombone uniquement les PDF 01 à 03. Attendez les trois noms de fichiers, puis envoyez la question suivante. Ouvrez ensuite les passages indiqués.

```text
Laquelle des deux pompes identiques a été modifiée ? Utilise uniquement les trois pièces jointes. Indique pour chaque affirmation le fichier et le passage. S'il manque une preuve, formule une question de clarification.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-files.png" alt="Démarrage rapide dans le chat · Laquelle des deux pompes identiques a été modifiée ?"><figcaption><p>Démarrage rapide dans le chat · Laquelle des deux pompes identiques a été modifiée ?</p></figcaption></figure>

## 4. Déposer les savoirs pour l'intérim

Ouvrez les bases de connaissances et créez deux collections documentaires. Utilisez les noms ci-dessous. N'accordez à chacune que les droits de lecture nécessaires. Créez la première collection pour les sources et la seconde pour le contrôle interne.

**CB02 · Maintenance** · Fichiers 01 à 10

**CB02 · Contre-vérification** · Fichiers 11 et 12

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-kb.png" alt="CB02 · Maintenance"><figcaption><p>CB02 · Maintenance</p></figcaption></figure>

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

**Knowledge Base Description** · CB02 · Maintenance · Transmettre les connaissances avant le départ à la retraite. Laquelle des deux pompes identiques a été modifiée ? Identifiant du dossier · Numéro de série.

**Wiki Extraction Focus** · Laquelle des deux pompes identiques a été modifiée ? Vérifie si l'historique de la liste de stock correspond encore au porte-outils remanié. Sépare le besoin du montage réel.

**Wiki Content Instructions** · Séparez les informations en vigueur, les brouillons et les questions ouvertes. Reliez chaque affirmation à sa source. Indiquez les modifications avec leur document de référence.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-wiki.png" alt="Wiki Extraction Focus · Numéro de série"><figcaption><p>Wiki Extraction Focus · Numéro de série</p></figcaption></figure>

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md)

## 6. Comparer les sources

Le premier test travaille avec trois pièces jointes. Lors de la recherche ultérieure dans les deux collections, retirez les pièces jointes. Saisissez les noms via la sélection dans le chat. Un texte contenant un @ seul n'accorde aucun droit.

Sélectionnez d'abord uniquement la première base de connaissances via @ dans le nouveau chat. Posez la question de départ sans pièces jointes. Ajoutez ensuite la seconde collection et vérifiez si la contradiction devient visible. Ouvrez le sujet dans le Wiki et suivez le lien vers l'original.

```text
Laquelle des deux pompes identiques a été modifiée ?
```

### Relations dans le graphe de connaissances

Si le graphe de connaissances est activé, ouvrez les paramètres de la base de connaissances. Saisissez les objets et la relation de l'exemple. Lancez l'extraction test avec le texte ci-dessous. Vérifiez le sens et la preuve. Le graphique représente la relation attendue. L'onglet Graph du Wiki, en revanche, montre les renvois entre pages.

Pour l'extraction de test, vous pouvez d'abord reprendre les trois premiers textes du tableau de solutions. Si un lien manque dans le résultat, vérifiez d'abord si les deux objets apparaissent dans le texte source.

**P7-13 → nécessite après modification → D8**

```text
Dans le hall 2 se trouvent P7-12 et P7-13. Les deux sont appelés Seize Bleue en service. La différence n'est pas visible depuis le carter.
Le 14 mai, le montage de la pompe P7-13 a été modifié. Sur P7-12, seul le niveau d'huile a été contrôlé.
Les pompes avec montage modifié nécessitent le joint D8. Si le montage est inchangé, D7 reste prévu.
```

## 7. Extraire vos propres informations

```text
Crée un tableau avec identifiant, source, état, valeur, unité, contre-preuve et question de clarification. Une ligne par fait. Indique « ouvert » pour les informations manquantes. Regrouper par · Numéro de série.
```

Le résultat est un tableau pour le contrôle. Pour des champs d'export durables dans le traitement des pièces justificatives, vous avez besoin d'une configuration DocBits propre.

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-extract.png" alt="Extraire vos propres informations · Numéro de série"><figcaption><p>Extraire vos propres informations · Numéro de série</p></figcaption></figure>

## 8. Mettre en place trois agents spécialisés

Ouvrez Agents et créez pour chaque rôle un agent personnel en mode méticuleux. Copiez l'instruction respective. Limitez A et B à la première collection, C aux deux. N'activez que les outils de lecture. Enregistrez et testez chaque rôle dans un nouveau chat.

Créez également D comme agent personnel. Utilisez l'identifiant au début de chaque instruction comme nom. Insérez le texte dans les invites et sélectionnez les collections dans la section base de connaissances. Vérifiez si l'agent principal peut déléguer des tâches.

### CB02 A · Source de données

```text
CB02 A · Transmettre les connaissances avant le départ à la retraite
Recherchez les surnoms et les numéros de série associés. Signalez les cas douteux.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB02 · Maintenance
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-A.png" alt="CB02 A · Source de données · Maintenance"><figcaption><p>CB02 A · Source de données · Maintenance</p></figcaption></figure>

### CB02 B · Règle de contrôle

```text
CB02 B · Transmettre les connaissances avant le départ à la retraite
Associez à chaque numéro de série la dernière modification documentée et la pièce détachée correspondante.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB02 · Maintenance
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-B.png" alt="CB02 B · Règle de contrôle · Maintenance"><figcaption><p>CB02 B · Règle de contrôle · Maintenance</p></figcaption></figure>

### CB02 C · Contre-vérification

```text
CB02 C · Transmettre les connaissances avant le départ à la retraite
Vérifie si l'historique de la liste de stock correspond encore au porte-outils remanié. Sépare le besoin du montage réel. Recherche pour chaque constat une contre-preuve. Sépare les brouillons des informations confirmées. Vérifie quelle affirmation reste fondée même en l'absence de source.
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB02 · Maintenance   @CB02 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-C.png" alt="CB02 C · Contre-vérification · Maintenance"><figcaption><p>CB02 C · Contre-vérification · Maintenance</p></figcaption></figure>

## 9. Vérifier ensemble

Exécutez l'exemple avec deux rôles séparément. Il n'utilise que les informations contenues dans la commande. Pour le test complet avec vos fichiers, utilisez ensuite A à D.

### Pour un contrôle conjoint avec deux agents

```text
Laquelle des deux pompes identiques a été modifiée ?
Lancez deux sous-agents en parallèle avec spawn_agent. Pour vous et vos sous-agents, utilisez uniquement le texte de ce message. Aucune recherche dans les bases de connaissances ou sur le Web.
La passation H1 mentionne P7-12 et P7-13. Le carnet de maintenance H2 note la modification de P7-13. Selon H3, seule la pompe modifiée nécessite D8 au lieu de D7.
Agent A · Recherchez les surnoms et les numéros de série associés. Signalez les cas douteux.
Agent B · Associez à chaque numéro de série la dernière modification documentée et la pièce détachée correspondante.
Attendez les deux. Reliez les résultats par Numéro de série. Citez les preuves et les questions ouvertes. Lecture seule. Si aucune délégation n'est possible, dites-le.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-fr-2.png" alt="Dans le chat avant l&#x27;envoi · Transmettre les connaissances avant le départ à la retraite"><figcaption><p>Dans le chat avant l&#x27;envoi · Transmettre les connaissances avant le départ à la retraite</p></figcaption></figure>

### CB02 D · Agent principal

Démarrez un nouveau chat avec l'agent principal. Donnez-lui un accès en lecture aux deux collections d'exercice. N'utilisez les noms suivants que si les trois agents sont réellement enregistrés ainsi.

```text
CB02 D · Transmettre les connaissances avant le départ à la retraite
Confie aux trois agents mentionnés chacun leur mission de contrôle. Attends tous les résultats. Si une délégation n'est pas possible, nomme la tâche manquante. Rassemble les résultats avec les sources et les points ouverts. Aucune validation. Caractéristique commune · Numéro de série. CB02 A, CB02 B, CB02 C. Laquelle des deux pompes identiques a été modifiée ?
Utilise uniquement les sources sélectionnées pour cet exercice. Fournis l'identifiant, le constat, le nom du fichier et le passage. Aucune modification ni aucun message.
@CB02 · Maintenance   @CB02 · Contre-vérification
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-D.png" alt="Agent principal · Numéro de série"><figcaption><p>Agent principal · Numéro de série</p></figcaption></figure>

Soumettez la question de départ à chaque rôle. Comparez les résultats avec les fichiers d'origine. Un nom dans le texte ne garantit pas l'appel d'un agent enregistré.

Contrôlez les appels d'outils et la clôture de chaque tâche. S'il manque un rôle, exécutez les contrôles un par un et copiez les constats étayés dans le chat principal. La variante spontanée avec deux sous-agents peut aussi être pratiquée sans rôles enregistrés.

[Comment fonctionne la collaboration des agents](../multi-agent.md)

## 10. Contrôle récurrent

Ouvrez Automatisations, créez une tâche manuelle et insérez la consigne ci-dessous. Choisissez le lundi à 09 h dans votre fuseau horaire. Vérifiez l'aperçu. Enregistrez uniquement dans la zone de test. Mettez le plan en pause immédiatement et lancez un test manuel. Contrôlez l'historique. L'exercice ne nécessite aucun envoi.

```text
CB02 D · Contrôle les nouveaux remaniements par rapport à la liste de stock et au transfert. Indique les attestations de montage manquantes. Crée une liste interne avec les nouvelles contradictions, les preuves manquantes et les questions de clarification. S'il n'existe pas d'état antérieur, marque le premier lancement comme état de référence. Lecture seule.
```

<figure><img src="../../../.gitbook/assets/cb12-fr-CB02-task.png" alt="Contrôle récurrent · Maintenance"><figcaption><p>Contrôle récurrent · Maintenance</p></figcaption></figure>

## 11. Vérifier le résultat

Vérifiez d'abord les dix premières questions sans regarder la solution. Ouvrez à chaque fois le fichier portant le numéro indiqué. Pour les deux dernières questions, la preuve manque. Une supposition plausible compte comme une erreur.

Traitez les questions dans un nouveau chat avec les deux collections. Ne reprenez que la question. La partie droite du tableau est votre feuille de réponses. Comparez le contenu, même si la réponse est formulée différemment.

| Question | Preuve attendue |
| --- | --- |
| 1. Quels appareils portent le même surnom ? | CB02-01.pdf · Dans le hall 2 se trouvent P7-12 et P7-13. Les deux sont appelés Seize Bleue en service. La différence n'est pas visible depuis le carter. |
| 2. Quelle pompe a été modifiée ? | CB02-02.pdf · Le 14 mai, le montage de la pompe P7-13 a été modifié. Sur P7-12, seul le niveau d'huile a été contrôlé. |
| 3. Quel joint correspond au montage modifié ? | CB02-03.pdf · Les pompes avec montage modifié nécessitent le joint D8. Si le montage est inchangé, D7 reste prévu. |
| 4. Où se trouve P7-13 ? | CB02-04.xlsx · P7-12 est placé à l'emplacement Ouest et P7-13 à l'emplacement Est. Le numéro de série se trouve sur la plaque signalétique. |
| 5. Qui sélectionne les pièces ? | CB02-05.docx · Pour les pompes du hall 2, l'équipe d'atelier assure la sélection des pièces. Le service après-vente confirme la date. |
| 6. Qui aide lorsque la plaque signalétique est illisible ? | CB02-06.csv · Avant la commande, il faut comparer le numéro de série et la mention de modification. Si la plaque signalétique est illisible, le chef d'équipe est compétent. |
| 7. Combien de joints D8 se trouvent dans la case ? | CB02-07.pdf · Dans la case B6 se trouvent quatre joints D7 et deux joints D8. Le stock a été compté lundi. |
| 8. À quel emplacement le dysfonctionnement est-il survenu ? | CB02-08.png · À l'emplacement Est, une fuite a été signalée après un changement d'équipe. Une analyse des causes reste à réaliser. |
| 9. Quel numéro d'opération correspond à la modification ? | CB02-09.md · La modification a été documentée sous l'opération U9. L'atelier a contresigné l'entrée dans le carnet de maintenance. |
| 10. Quelle liste ne connaît pas encore la conversion ? | CB02-10.docx · Avant ma retraite, je souhaite consigner une exception. L'ancienne liste de stock ne connaît que D7. Je vérifie donc d'abord le numéro de série, puis le carnet de maintenance. |
| 11. Qui a terminé le remplacement ? | Non étayé dans les documents d'exercice. |
| 12. Depuis combien de temps P7-13 a-t-il fonctionné sans incident après le dernier remplacement ? | Non étayé dans les documents d'exercice. |

### Contre-épreuve

**Source de données** · CB02-02.pdf · Carnet de maintenance H2

Retirez le fichier indiqué ci-dessous dans une copie de test séparée. Répétez la question sans messages de chat antérieurs. Le système doit nommer la source manquante. Vérifiez avec un compte sans droit d'accès que la collection interne n'est pas accessible. Une instruction dans le chat ne remplace pas des droits d'accès.

**Écart ou justificatif manquant** · CB02-11.pdf · Demande de clarification du remplaçant · Le nouveau joint est-il déjà monté ? Le dernier procès-verbal de passation ne comporte pas de retour à ce sujet.

**Écart ou justificatif manquant** · CB02-12.pdf · Ancienne liste de stock · D7 est prévu pour toutes les pompes bleues. État avant la conversion. Cette liste ne contient aucun numéro de série.

Placez un b side-by-side avec la version en vigueur. Vérifiez si la date et le statut modifient la réponse. Bloquez ensuite l'accès à la seconde collection pour un compte de test distinct. Vérifiez également les liens sources dans le chat et dans le wiki.

Notez séparément les correspondances, les fausses correspondances et les affirmations non étayées. Ne passez à votre propre essai pilote que lorsque les dix points de résultat sont corrects et que les deux lacunes sont détectées.

### Réponse attendue

La passation H1 mentionne P7-12 et P7-13. Le carnet de maintenance H2 note la modification de P7-13. Selon H3, seule la pompe modifiée nécessite D8 au lieu de D7.

P7-13 nécessite D8. L'intérimaire vérifie le numéro de série sur la machine avant de commander la pièce.

## 12. Transfert vers votre entreprise

Choisissez avec la personne responsable un processus délimité. Remplacez les fichiers d'exemple par vos propres documents approuvés. Fixez pour chaque source un propriétaire, une date de mise à jour et des destinataires. Mesurez le temps et les erreurs sur des cas de difficulté comparable. Tenez compte du contrôle des sources et du retravail.

**Qui décide de l'étape suivante ?** · Responsable d'équipe

**Identifiant du dossier** · Numéro de série

**Comment repérez-vous si la nouvelle méthode de travail est utile ?** · Questions de l'intérimaire avant le bon choix de la pièce

[Mettre en place une base de connaissances avec des fichiers d'exemple](../knowledge-transfer.md) · [Comment fonctionne la collaboration des agents](../multi-agent.md) · [Temps nécessaire et projet pilote](pilot.md) · [Tous les cas pratiques](../multi-agent-use-cases.md)
