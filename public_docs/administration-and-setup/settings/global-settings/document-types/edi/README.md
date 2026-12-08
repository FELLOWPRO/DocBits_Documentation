# Documents électroniques et configuration EDI

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits Tutoriel sur la facture électronique : traiter XRechnung / ZUGFeRD (Factur-X), valider les données et automatiser les flux de travail
{% endembed %}

Les documents électroniques tels que XRechnung, ZUGFeRD/Factur-X, CFDI ou FatturaPA arrivent en XML ou en PDF hybride. DocBits lit le fichier, extrait les données de la facture et génère un PDF lisible. Les paramètres **E-Doc** contiennent les règles de chaque format utilisé par votre organisation.

**Quand avez-vous besoin de cette page ?** Dans la plupart des cas, les règles par défaut suffisent et vous n'avez rien à modifier. Ouvrez l'administration E-Doc lorsqu'un champ est lu au mauvais endroit, qu'un type de document tel qu'un avoir n'est pas reconnu, ou que votre client souhaite une modification de mise en page du PDF lisible. Modifier des règles est une tâche pour les administrateurs qui connaissent le format XML concerné. Les pages E-Doc n'affichent Nouveau, Tout réinitialiser par défaut et Supprimer qu'aux administrateurs ; les autres actions sont visibles pour tous les utilisateurs qui peuvent ouvrir la page : limitez donc l'accès à la page aux personnes autorisées à modifier des règles.

{% hint style="warning" %}
**Effet sur les documents en cours :** la version active d'une règle s'applique à tous les nouveaux documents électroniques de ce format dans votre organisation. Testez d'abord les modifications sur un brouillon avec un document d'exemple et n'activez le brouillon que lorsque le résultat est correct. Les documents déjà traités ne sont pas modifiés par l'activation d'une nouvelle version.
{% endhint %}

## Ouvrir l'administration E-Doc

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sélectionnez le type de document, par exemple **Facture**, puis ouvrez **E-Doc** dans le pied de sa carte. Le lien n'apparaît que pour les types de documents qui prennent en charge les documents électroniques.

Les formats sont regroupés par pays. Chaque pays affiche son drapeau, son nom et le nombre de formats qu'il contient.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-fr.png" alt="L'administration E-Doc avec les formats regroupés par pays, chaque pays affichant son drapeau, son nom et son nombre de formats"><figcaption><p>Les formats sont regroupés par pays et repliés au départ.</p></figcaption></figure>

Sélectionnez un pays pour ouvrir ses formats. Dans un pays, la version la plus récente vient en premier. Les formats combinés comme Factur-X / ZUGFeRD se trouvent sous l'Allemagne. Le champ de recherche parcourt en même temps les noms de formats et de pays ; DocBits mémorise votre recherche par utilisateur et par type de document.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-fr.png" alt="L'Allemagne ouverte dans l'administration E-Doc, listant les formats allemands avec leur nombre d'étapes"><figcaption><p>Ouvrez un pays pour voir ses formats.</p></figcaption></figure>

## Les formats et leurs étapes

Chaque format affiche ses étapes sous forme de trois cartes reliées par des flèches, dans l'ordre où DocBits les exécute :

| Étape | Ce qu'elle fait |
| --- | --- |
| **Transformation** | Met en correspondance le XML entrant avec le XML DocBits. |
| **Chemins d'extraction** | Définit les valeurs que DocBits récupère dans le XML transformé. |
| **Aperçu** | Définit la mise en page du PDF lisible que DocBits génère. |

Les autres attributs du format, par exemple le descripteur de structure (Structure Descriptor) des formats EDI, sont listés sous les cartes. Chaque carte indique si l'étape est **Par défaut** ou **Personnalisée**, son type (XSLT ou JSON), son numéro de version et sa date. Un pays et un format affichent un badge **personnalisé** avec le nombre d'étapes personnalisées qu'ils contiennent.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-fr.png" alt="Un format déplié dans l'administration E-Doc avec les cartes Transformation, Chemins d'extraction et Aperçu reliées par des flèches"><figcaption><p>Les trois étapes d'un format : Transformation, Chemins d'extraction et Aperçu.</p></figcaption></figure>

Sélectionnez une carte pour ouvrir cette étape. Le menu à trois points d'une carte propose les actions suivantes :

| Action | Quand | Ce qu'elle fait |
| --- | --- | --- |
| **Personnaliser** | Étape par défaut | Crée la copie propre à votre organisation (version 1 de votre étape personnalisée) et l'ouvre. L'étape par défaut reste inchangée. |
| **Modifier** | Étape personnalisée | Ouvre l'étape. |
| **Réinitialiser par défaut** | Étape personnalisée | Supprime votre étape personnalisée avec **toutes ses versions**, de sorte que l'étape par défaut s'applique à nouveau. Cette action est irréversible. |
| **Supprimer** | Vue administrateur | Supprime l'étape personnalisée avec toutes ses versions. Une étape par défaut ne peut pas être supprimée. Cette action est irréversible. |

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-fr.png" alt="Menu à trois points de la carte Transformation du format EDI avec l'action Personnaliser"><figcaption><p>Le menu à trois points d'une étape par défaut propose <strong>Personnaliser</strong>.</p></figcaption></figure>

Au-dessus des cartes, **Nouveau** ajoute un attribut supplémentaire pour le format, et **Tout réinitialiser par défaut** (affiché uniquement lorsqu'il existe des étapes personnalisées) supprime toutes les étapes personnalisées du format avec toutes leurs versions. L'interface n'affiche **Nouveau**, **Tout réinitialiser par défaut** et **Supprimer** qu'aux administrateurs.

## Modifier une étape

La page de détail a la même structure pour les trois étapes :

* L'en-tête affiche le format et une liste déroulante avec ses versions, y compris le statut de chaque version. Depuis cette liste, vous pouvez activer, modifier ou supprimer une version.
* **Éditeur**, **Code** et **Flux** permettent de basculer entre l'éditeur visuel, la feuille de style ou le JSON sous-jacent, et le résultat du pipeline.
* **Document d'exemple** propose les derniers documents de ce format ; vous pouvez aussi coller un ID ou une URL de document.
* **Exécuter toutes les étapes** exécute transformation, extraction et aperçu pour le document d'exemple en une seule fois. Une exécution est limitée à 5 Mo par valeur et à 20 exécutions par minute pour votre organisation ; patientez un instant si DocBits signale trop de requêtes.
* **Enregistrer** (ou **Ctrl + S**) enregistre un brouillon. Enregistrer est désactivé tant que le XML (XSLT) ou le JSON est invalide, afin que les erreurs soient détectées avant d'être enregistrées.
* Si vous quittez une étape avec des modifications non enregistrées, DocBits vous demande si vous souhaitez annuler, ignorer ou enregistrer les modifications.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-fr.png" alt="Liste déroulante des versions de la transformation EDI ouverte dans l'en-tête, avec v4 Actif, v3 Approuvé et v2 Approuvé, leurs dates, des coches pour activer et des crayons pour modifier"><figcaption><p>La liste déroulante des versions affiche chaque version avec son statut et propose d'activer ou de modifier.</p></figcaption></figure>

Modifier une version active ou déjà utilisée ne la change pas : DocBits crée une copie en brouillon et ouvre celle-ci. Une étape par défaut n'est jamais modifiée : la première modification crée la copie propre à votre organisation. Un brouillon inutilisé est modifié directement. Une étape écrite à la main n'est pas encore un modèle de l'éditeur : l'onglet **Éditeur** l'indique et propose **Créer une nouvelle version et convertir**, et l'onglet **Code** affiche la même proposition dans une bannière (**Convertir en modèle de l'éditeur**). La conversion crée une nouvelle version, et l'original reste disponible.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-fr.png" alt="Onglet Éditeur de l'étape Aperçu du format EDI avec le message Cette étape n'est pas encore un modèle de l'éditeur et les boutons Afficher le code et Créer une nouvelle version et convertir"><figcaption><p>Une étape écrite à la main propose d'être convertie en modèle de l'éditeur.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-fr.png" alt="La page de détail d'une transformation avec la liste déroulante des versions, les onglets Éditeur, Code et Flux, le sélecteur de document d'exemple et la feuille de style dans l'éditeur de code"><figcaption><p>La page de détail : liste déroulante des versions dans l'en-tête, onglets Éditeur, Code et Flux, document d'exemple et l'étape elle-même.</p></figcaption></figure>

### Transformation

L'**Éditeur** affiche le XML source à gauche, le mapping au milieu et le XML résultant à droite. Sélectionnez un élément dans l'arborescence source et déposez-le sur un champ, ou ajoutez une valeur de texte fixe.

Un champ peut être construit à partir de plusieurs parties, et chaque partie peut avoir une condition : **existe**, **est absent**, **égal à**, **différent de** ou une expression XPath libre, reliées par **tous** ou **au moins un**. Les trois zones peuvent être redimensionnées, et la zone de résultat propose une liste **Champs** et la vue **XML**.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-fr.png" alt="Onglet Éditeur de la transformation EDI avec l'arborescence du XML source à gauche, le mapping avec conditions au milieu et le résultat avec les vues Champs et XML à droite ; aucun document d'exemple n'est encore sélectionné"><figcaption><p>L'éditeur de transformation : XML source, mapping avec conditions et résultat.</p></figcaption></figure>

### Chemins d'extraction

L'éditeur des chemins d'extraction affiche le XML DocBits à gauche, les champs au milieu et le chemin utilisé par chaque champ à droite. Sélectionnez un champ et définissez son chemin ; les entrées existantes, y compris les anciennes entrées plates, continuent de fonctionner.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-fr.png" alt="L'éditeur des chemins d'extraction avec l'arborescence XML DocBits à gauche, la liste des champs au milieu et le XPath de chaque champ à droite"><figcaption><p>L'éditeur des chemins d'extraction : XML DocBits, champs et leurs chemins.</p></figcaption></figure>

### Aperçu

L'éditeur d'aperçu organise le PDF avec des blocs en glisser-déposer et affiche le résultat à côté. Taille de page, marges, taille de police, couleurs et espacement des blocs sont définis pour tout le document et s'appliquent à chaque bloc.

### Flux

**Flux** montre l'ensemble du pipeline pour le document d'exemple choisi : ce que la transformation a produit, les valeurs trouvées par les chemins d'extraction et la façon dont l'aperçu les affiche. Utilisez-le pour vérifier un changement de bout en bout sans quitter la page.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-fr.png" alt="Onglet Flux de la transformation EDI montrant le pipeline XML source, Transformation, XML DocBits, Chemins d'extraction avec Champs et tableaux, et Aperçu avec Document d'aperçu ; la zone de détail demande de choisir d'abord un document d'exemple"><figcaption><p>L'onglet Flux montre l'ensemble du pipeline. Choisissez un document d'exemple pour voir les données à chaque étape.</p></figcaption></figure>

## Règles effectives et activation

Votre organisation peut avoir sa propre version d'une règle, qui prévaut alors sur la règle par défaut pour ce format. Une version nouvelle ou modifiée est un **brouillon** jusqu'à ce que vous l'activiez depuis la liste déroulante des versions dans l'en-tête ; seule la version active s'exécute. Pour revenir à une version personnalisée antérieure, activez-la à nouveau. Pour revenir à la règle standard, utilisez **Réinitialiser par défaut**, qui supprime aussi vos versions personnalisées.

Si un avoir électronique apparaît comme Invoice, suivez le [guide de dépannage de la classification](credit-note-recognized-as-invoice.md). Il couvre la source par défaut ou propre à l'organisation, les codes de type, les chemins d'extraction et l'activation en toute sécurité.

## Guides par pays

Pour chaque pays, les guides par pays indiquent les libellés exacts des formats, la syntaxe XML, les versions et les composants de règle disponibles : [Formats eDocs, versions et guides par pays](supported-electronic-documents/README.md). Les fichiers d'exemple et les captures d'écran d'export se trouvent dans [Exemples de factures électroniques](e-invoice-examples/README.md).

## Pages liées

* [Paramètres EDI](edi/README.md)
* [Guide du fichier de transformation EDI](edi/edi-transformation-file-guide.md)
* [Documents électroniques pris en charge](supported-electronic-documents/README.md)

Les captures d'écran de cette page montrent l'interface en français.
