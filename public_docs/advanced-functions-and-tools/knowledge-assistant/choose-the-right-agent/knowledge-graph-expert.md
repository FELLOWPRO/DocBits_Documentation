# Expert du graphe de connaissances · Suivre des dépendances

Demo Nord fournit P7 et P8. En septembre, seules les livraisons de P7 prennent fin. Quelles lignes de production auront alors besoin d’une solution de remplacement ?

## Comment préparer l'exercice

[Télécharger le pack d'exercices (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/P7-V57-fr.zip)

Le ZIP contient six PDF fictifs et un fichier CSV. Décompressez-le. Pour une première tentative, K57.pdf suffit. Pour comparer les cinq agents, vous avez besoin d'une base de connaissances d’exercice dédiée.

**Fichiers** · R57.pdf

1. Ouvrez les bases de connaissances dans Company Brain. Créez une base de connaissances documentaire et nommez-la P7 Demo · V57. Utilisez un espace de test à accès restreint.
2. Ouvrez les paramètres avancés avant le téléversement. Activez la recherche RAG pour les passages de texte et, pour l'exercice Wiki, activez en plus la création automatique de pages Wiki. Pour les relations, suivez d'abord le guide du graphe de connaissances.

## Activer le graphe de connaissances

L'entrée est absente dans le chat ? Vérifiez d'abord l'organisation, puis la base de connaissances individuelle. Vous avez besoin des droits d'administration appropriés. Si vous ne voyez pas la zone organisationnelle, contactez votre administration.

### 1. Activer au niveau de l'organisation

Ouvrez les paramètres dans Company Brain et passez à Organisation. Recherchez le graphe de connaissances dans les fonctions. Vérifiez que vous vous trouvez dans l'organisation souhaitée. L'interrupteur s'applique à toute l'organisation.

Si certaines options apparaissent en anglais, cherchez **Knowledge graph** dans l’organisation et **Advanced** dans la base de connaissances.

<figure><img src="../../../.gitbook/assets/cb-select-fr-setting.png" alt="Activer au niveau de l&#x27;organisation"><figcaption><p>Activer au niveau de l&#x27;organisation</p></figcaption></figure>

Activez l'interrupteur et attendez la confirmation. Selon l'interface, la modification peut prendre jusqu'à 30 secondes. Rouvrez ensuite Company Brain et vérifiez la sélection des agents. Une boîte de dialogue déjà ouverte peut encore afficher l'ancien état.

Si l’agent reste introuvable, ouvrez les bases de connaissances, attendez que la liste s’affiche et cliquez sur Nouveau chat depuis cette page. Vérifiez à nouveau le menu.

### 2. Activer l'extraction dans la base de connaissances

Ouvrez les paramètres de la base de connaissances d'exercice. Dépliez Avancé, sélectionnez Graphe de connaissances et activez l'extraction des entités et des relations. Les entités sont ici fournisseur, pompe, site et ligne.

<figure><img src="../../../.gitbook/assets/cb-select-fr-graph.png" alt="Activer l&#x27;extraction dans la base de connaissances"><figcaption><p>Activer l&#x27;extraction dans la base de connaissances</p></figcaption></figure>

### 3. Sélectionner les types de relations

Saisissez les trois types de relations un par un en bas. Cliquez sur la suggestion après chaque terme. Vérifiez que trois entrées distinctes avec une petite croix restent affichées. Un texte saisi seul peut disparaître en quittant le champ.

`livre` · `utilise` · `exploite`

Les trois termes ci-dessous décrivent des relations dans l'exemple. Pour vos propres fichiers, utilisez les désignations habituelles qui y sont employées. La recherche automatique de nouveaux types de relations n'est pas nécessaire pour cet exercice.

<figure><img src="../../../.gitbook/assets/cb-select-fr-tags.png" alt="Sélectionner les types de relations"><figcaption><p>Sélectionner les types de relations</p></figcaption></figure>

### 4. Tester avec un texte d'exemple

Copiez le paragraphe suivant de R57 dans le champ de texte d'exemple. Lancez l'extraction. Vérifiez la liste des relations de gauche à droite. Si seul un message d'erreur général apparaît, vérifiez d'abord les types de relations sélectionnés.

```text
Demo Nord livre P7. L'usine Nord utilise P7 dans la ligne L1. L'usine Sud utilise P7 dans la ligne L2. L'usine Ouest utilise exclusivement P8 dans la ligne L3. La conversion concerne les lignes qui utilisent P7. Il n'y a aucune information sur les sous-fournisseurs.
```

Lors du test, quatre relations étaient visibles. L'une relie Demo Nord à P7. Les lignes figuraient dans le texte. Vérifiez si le graphe contient aussi la liaison du site vers la ligne. Une lacune dans le graphe ne prouve pas un dysfonctionnement.

Enregistrez les paramètres et ajoutez les fichiers. Vérifiez sur les documents déjà existants si des relations ont été générées. Si nécessaire, testez un nouveau traitement sur une copie d'exercice séparée.

Dans le Wiki, la vue graphe affiche des renvois entre les pages. Pour la question métier, vous avez besoin des relations extraites des documents. Demandez les sources si une liaison n'apparaît que dans le résumé.

Enregistrez la base de connaissances. Ajoutez les sept fichiers décompressés comme documents et lancez le traitement. Vérifiez la liste des fichiers. Un texte consultable ne signifie pas que le Wiki et le graphe sont également prêts.

## Essayer dans le chat

1. Ouvrez un nouveau chat. Sous le champ de saisie, cliquez sur l'agent actuel et sélectionnez le nom dans le tableau. Saisissez @V57 et sélectionnez la base de connaissances dans la liste de résultats. Un seul résultat de fichier limite la question à ce fichier.
2. Vérifiez le nom au-dessus du champ de saisie avant l'envoi. Supprimez les sources étrangères avec la croix. Limitez également l'accès via les autorisations.
3. Configurez l'extraction comme décrit ci-dessous. Demandez le chemin du fournisseur vers le produit, puis vers l'usine et la ligne de production. Ouvrez R57 et vérifiez chaque liaison individuellement.

**Expert du graphe de connaissances** ↔ Wissensgraph-Experte

Si vous ne voyez que des fichiers individuels, vérifiez que vous êtes dans la bonne organisation et que vous disposez de droits de lecture sur la base de connaissances. Parmi les résultats, sélectionnez la collection avec l'icône de dossier.

```text
Quels sites et quelles lignes sont liés à Demo Nord via P7 ? Montre les relations avec les sources. Réponds en français en trois phrases courtes au maximum avec les sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-fr-in5.png" alt="Question de départ · Expert du graphe de connaissances"><figcaption><p>Question de départ · Expert du graphe de connaissances</p></figcaption></figure>

## Réponse issue du test

La capture d'écran montre un test avec les originaux allemands des fichiers d'exercice. Le téléchargement contient la version dans votre langue. Les identifiants de fichiers et les chiffres restent identiques. La formulation et les passages cités peuvent différer.

<figure><img src="../../../.gitbook/assets/cb-select-fr-out5.png" alt="Expert du graphe de connaissances · R57.pdf"><figcaption><p>Expert du graphe de connaissances · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-fr-proof.png" alt="Vérifier les appels d&#x27;outils"><figcaption><p>Vérifier les appels d&#x27;outils</p></figcaption></figure>

Ouvrez la source indiquée et comparez la réponse à la solution de contrôle. S'il manque un lien vers la source, ouvrez le fichier directement dans la base de connaissances. Une réponse seule ne montre pas encore quel outil l'agent a effectivement utilisé.

### Solution de contrôle

Demo Nord livre P7. L'usine Nord utilise P7 en L1 et l'usine Sud en L2. L'usine Ouest utilise P8 en L3. Le fait que Demo Nord soit un fournisseur commun ne suffit pas à considérer L3 comme une ligne concernée.

### En cas de problème

Sans R57, les informations sur les lignes de production manquent. Une recherche textuelle peut fournir une réponse, même si une arête manque dans le graphe. Vérifiez les appels d'outils et la liste des relations avant de considérer une liaison comme extraite.

## Dix questions à copier

La première question correspond au test. Les neuf autres questions sont des exercices pour votre propre base de connaissances. Les références aux sources dans les enregistrements concernent les données d'exemple.

1. Quels sites et quelles lignes sont liés à Demo Nord via P7 ? Montre les relations avec les sources.
2. Quels produits Demo Nord livre-t-il selon les sources ?
3. Quelle ligne du site Nord utilise P7 ?
4. Quelle pompe est utilisée dans L2 ?
5. Pourquoi L3 ne fait-il pas partie du changement pour P7 ?
6. Quels sites dépendent du même type de pompe ?
7. Quelles preuves sont associées à P7 ?
8. Quelle relation existe entre Demo Nord et le site Ouest ?
9. Pour quelles relations une preuve relative au sous-fournisseur manque-t-elle ?
10. Quelles lignes le service achats devrait-il contacter en cas de panne de P7 ?

## Quand vous devriez changer

Pour le calcul de la valeur de commande, utilisez l'agent tableur. Pour les règles ou les responsabilités, ouvrez le wiki.

[Standard](standard.md) · [Thorough](thorough.md) · [Questions au wiki](wiki-questioner.md) · [Analyste de données DocBits](docbits-data-analyst.md)

## Poursuivre le travail en équipe

Pour des contrôles récurrents, vous pouvez configurer un agent personnalisé avec les accès en lecture nécessaires. Testez la consigne d'abord dans le chat. Limitez une future automatisation à un brouillon interne et vérifiez l'historique avant chaque utilisation régulière.

### Consigne pour l'agent personnalisé

```text
Pour chaque notification fournisseur, déterminez les produits, usines et lignes de production concernés. Indiquez la source pour chaque liaison. Signalez les liaisons indirectes et les justificatifs manquants pour la direction d'usine.
```

[Collaboration de plusieurs agents](../multi-agent.md) · [Configurer des agents personnalisés](../agents.md) · [Automatisations](../automations.md) · [Base de connaissances et recherche](../knowledge-bases-and-search.md)

[Retour à la sélection](../choose-the-right-agent.md)
