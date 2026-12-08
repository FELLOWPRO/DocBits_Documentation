---
description: Configurez un modèle de données de base personnalisées ou un point de terminaison d'API dans DocBits.
---

# Données de base personnalisées

Les données de base personnalisées vous permettent de connecter DocBits à l'un de vos propres points de terminaison d'API et d'utiliser les données renvoyées comme données de référence (par exemple votre propre tableau de fournisseurs ou d'articles), en complément des données que DocBits gère pour vous. Avant de commencer, préparez avec votre administrateur d'intégration l'URL de l'API, les informations d'authentification et un exemple de réponse.

## Activer les données de base personnalisées

Les données de base personnalisées constituent un module. Pour l'activer, allez dans **Paramètres → Traitement des documents → Module → Document Integration** et activez l'interrupteur **Custom Master Data** dans la section **Document type configuration**.

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-fr.png" alt="Page Module des paramètres, section Intégration de documents, avec l'interrupteur des données de base personnalisées."><figcaption><p>L'interrupteur des données de base personnalisées dans la section Document type configuration de l'intégration de documents</p></figcaption></figure>

Pour en savoir plus sur les modules, consultez [Module](../../administration-and-setup/settings/document-processing/module/README.md).

## Ouvrir la boîte de dialogue Custom Master Data

Une fois le module actif, allez dans **Paramètres → Traitement des documents → Consultation des données de base**. Dans la liste des groupes de données de référence à gauche, cliquez sur l'icône **engrenage** à côté de **Données de l'API ERP** pour ouvrir la boîte de dialogue **Données de base personnalisées**. L'icône plus à côté de **Importé** sert aux téléversements CSV, pas aux points de terminaison d'API.

<figure><img src="../../.gitbook/assets/master-data-overview-20261207-fr.png" alt="Page Consultation des données de base avec la liste des groupes de données de référence à gauche."><figcaption><p>Consultation des données de base : l'icône en forme d'engrenage à côté de <strong>Données de l'API ERP</strong> ouvre la boîte de dialogue <strong>Données de base personnalisées</strong></p></figcaption></figure>

La boîte de dialogue répertorie vos tableaux de données de base personnalisées avec leur **Nom**, **Mode**, **Méthode De Classification Des Types De Document** et **Type De Corps**, et propose deux façons d'en ajouter un nouveau :

- **Créer un modèle** : définissez un préréglage réutilisable que vous pourrez choisir lors de la création de points de terminaison.
- **Créer un point de terminaison** : connectez un tableau de données de référence que DocBits alimente à partir de votre API.

<figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-fr.png" alt="Boîte de dialogue Données de base personnalisées avec les boutons Créer un modèle et Créer un point de terminaison et la liste des points de terminaison existants"><figcaption><p>La boîte de dialogue <strong>Données de base personnalisées</strong> avec <strong>Créer un modèle</strong> et <strong>Créer un point de terminaison</strong>. Les noms des points de terminaison sont des valeurs d'exemple.</p></figcaption></figure>

Chaque connexion existante propose quatre actions de ligne :

* **Edit** ouvre la configuration du point de terminaison.
* **Trigger Endpoint** exécute immédiatement l'appel d'API au lieu d'attendre la prochaine recherche automatique.
* **Clear data** supprime tous les enregistrements du jeu de données, y compris ceux provenant d'autres sources, par exemple un téléversement CSV. La configuration du point de terminaison est conservée, vous pouvez donc le déclencher à nouveau ; d'ici là, les recherches qui utilisent ce jeu de données ne renvoient aucun résultat.
* **Delete** supprime la connexion de DocBits. La source de données de votre côté reste inchangée.

## Créer un modèle

Cliquez sur **Créer un modèle** pour définir un préréglage réutilisable pour plusieurs points de terminaison. Les modèles se gèrent sur la page **Créer un préréglage** (**Paramètres → Lookup Master Data → Create Preset**).

La première étape est **Select Preset** : choisissez si le préréglage doit utiliser le fichier **ION API** de votre organisation ou **OAUTH2**. Avec ION API, vous téléversez le fichier JSON ION API de l'organisation à l'écran suivant ; avec OAUTH2, vous saisissez les identifiants lors de la configuration du préréglage.

<figure><img src="../../.gitbook/assets/site-extra-custom-master-data-preset-fr.png" alt="Page Créer un préréglage avec l'étape de choix du préréglage proposant ION API et OAUTH2."><figcaption><p>Créer un préréglage : Select Preset, ION API ou OAUTH2</p></figcaption></figure>

À l'étape **Configure Preset**, donnez au préréglage un nom sans espaces, choisissez le type de corps et la méthode de requête, puis saisissez l'URL de base et l'URL de l'appel d'API. Les autres onglets décrivent l'appel lui-même :

- **Params** : paramètres de requête sous forme de paires clé/valeur.
- **Headers** : champs d'en-tête HTTP sous forme de paires clé/valeur.
- **Authorization** : le type d'authentification et ses données JSON ; le champ de téléversement accepte un fichier JSON d'authentification.
- **Body** : le corps de la requête, envoyé pour les méthodes qui en utilisent un.

Poursuivez avec **Select Tabledata Path** et **Create Table with Response** comme décrit ci-dessous pour un point de terminaison, puis terminez avec **Done**. Le préréglage enregistré apparaît ensuite à l'étape **Select Preset** de l'assistant de point de terminaison.

## Créer un point de terminaison

Cliquez sur **Create Endpoint** pour connecter un tableau de données de référence. L'assistant comporte quatre étapes.

### Étape 1 : Select Preset

Choisissez le point de départ : **Vide** pour tout configurer vous-même, **ION API** pour préremplir l'authentification à partir du fichier ION API de votre organisation, **OAuth2** pour préremplir l'authentification OAuth2, ou l'un de vos modèles enregistrés.

<figure><img src="../../.gitbook/assets/site-extra-custom-master-data-template-fr.png" alt="Page de création avec l'étape de choix du préréglage proposant Vide, ION API, OAuth2 et les modèles enregistrés."><figcaption><p>Créer un point de terminaison : Select Preset, Vide, ION API, OAuth2 ou un modèle enregistré</p></figcaption></figure>

### Étape 2 : Configure API Endpoint

Saisissez un **Endpoint Name** sans espaces ; ce nom devient le nom de votre tableau de données de référence.

Activez **Dynamic Lookup Population Based on Document Fields** si la recherche doit dépendre du document en cours de traitement. DocBits remplit alors les espaces réservés de l'appel d'API (dans l'URL, les paramètres de requête ou les en-têtes) avec des valeurs tirées du document courant, de sorte que l'appel puisse renvoyer des données correspondant à ce document.

Sélectionnez le **Body Type** et la **Method** de l'appel, puis saisissez la **Base URL**. Les onglets ci-dessous décrivent l'appel :

- **Params** : paramètres de requête sous forme de paires clé/valeur ; avec le remplissage dynamique de la recherche, les valeurs peuvent provenir de champs du document.
- **Headers** : champs d'en-tête HTTP sous forme de paires clé/valeur, ajoutés avec **Add New**.
- **Authorization** : le type d'authentification et ses données JSON. Les types disponibles dépendent du préréglage sélectionné.
- **Body** : le corps de la requête pour les méthodes qui en envoient un. **Beautify** met en forme le JSON pour une lecture plus facile.

Utilisez **Continue** pour passer à l'étape suivante ; **Back** revient à l'étape précédente sans perdre vos saisies.

### Étape 3 : Select Tabledata Path

Saisissez le **chemin JSON**, en notation pointée, du champ de la réponse de l'API qui contient les données du tableau. La page affiche la réponse de l'API à côté des données extraites afin que vous puissiez vérifier si le chemin sélectionne les bonnes entrées. Pour en savoir plus sur la notation pointée, consultez [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Étape 4 : Create Table with Response

Associez les valeurs de la réponse aux colonnes que vous souhaitez créer : saisissez un nom pour la colonne et la valeur correspondante de la réponse, puis cliquez sur **Add**. Utilisez **Test Extraction** pour vérifier que DocBits lit les valeurs attendues avant d'enregistrer.

Enfin, cliquez sur **Done** pour que votre nouveau tableau de données de référence soit créé et alimenté.

Pour savoir comment rechercher et utiliser les données de référence après la configuration, consultez [Recherche de données de référence](../../administration-and-setup/settings/document-processing/master-data-lookup.md).
