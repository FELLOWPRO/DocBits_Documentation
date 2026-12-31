# Classification et extraction

## Vue d'ensemble

**Classification et extraction** détermine comment DocBits reconnaît le type de document reçu (classification) et comment il en lit les valeurs et les tableaux (extraction). Les administrateurs l'utilisent pour ajuster la division, l'extraction de tableaux, la comparaison des montants et l'attribution automatique du type de document pour toute l'organisation. Les modifications concernent les documents traités ensuite.

Dans ces paramètres, vous pouvez :

* Contrôler comment les documents téléversés sont **divisés** et combien de pages sont traitées
* Définir les règles de **comparaison des montants**
* Configurer l'**extraction de tableaux**, y compris le modèle d'IA utilisé par fournisseur
* Activer ou désactiver le traitement des fichiers **ZUGFeRD** non pris en charge
* Définir des **règles de classification** qui attribuent automatiquement un type de document
* Consulter les **Modèles d'IA** et leurs libellés entraînés

La page comporte **Général** et **Règles de classification**, plus **Modèles d'IA** lorsque le module des modèles et libellés est activé pour votre organisation. Les modèles de classification personnalisés et les libellés dans **Modèles d'IA** sont distincts du sélecteur de niveau d'extraction sous **Général → Extraction**.

| Onglet | Contenu |
|---|---|
| Général | Division de documents, Traitement des documents, Formatage du montant, Extraction, Document électronique |
| Règles de classification | Règles regex qui classifient les documents selon le nom de source |
| Modèles d'IA | Modèles entraînés sur mesure avec leurs libellés, types de document et priorité |

## Accéder aux paramètres de classification et d'extraction

Allez dans **Paramètres** → **Traitement des documents** → **Classification et extraction**.

## Quel paramètre agit à quelle étape du processus ?

<figure><img src="../../../../.gitbook/assets/process-extraction-fr-20261028.png" alt="Processus du fichier aux données reconnues : entrée, type de document, valeurs extraites et résultat"><figcaption><p>La classification et l'extraction à chaque étape du processus. Le schéma est schématique ; les paramètres actifs de votre organisation déterminent le comportement réel.</p></figcaption></figure>

La classification répond à la question **“What kind of document is this?”**. L'extraction répond à la question **“What values does it contain?”**. Les paramètres de cette page agissent à différents points du traitement et ne doivent pas être compris comme un seul interrupteur IA.

1. **Prepare input:** pour les PDF, le texte existant ou l'OCR peut être utilisé ; les documents électroniques pris en charge peuvent fournir des valeurs structurées. Une division activée peut séparer un document entrant selon le code-barres ou les critères QR configurés.
2. **Determine document type:** les règles de classification et les modèles attribuent aux documents un type et, si nécessaire, un sous-type. Cette affectation doit être distinguée de l'extraction ultérieure des champs et des tableaux.
3. **Extract values:** les tableaux peuvent suivre différents chemins selon la configuration et les règles enregistrées applicables. Les champs d'en-tête ont leurs propres indicateurs de source. Le modèle d'IA sélectionné n'explique donc pas à lui seul chaque ligne ni chaque valeur de champ.
4. **Trace the result:** dans l'écran de validation, vérifiez quel onglet de tableau contient les lignes et quel indicateur de source possède un champ d'en-tête. Si une étape de traitement manque, lisez les journaux du document avant de modifier des paramètres.

### Distinguer le chemin des règles et le chemin de l'IA

Des règles de tableau enregistrées appropriées peuvent déterminer l'extraction de tableau pour le modèle ou le fournisseur concerné. Sans règles adaptées, le chemin IA peut être utilisé lorsque l'extraction de tableau IA est activée. Des colonnes individuelles peuvent avoir leurs propres options IA. Un champ d'en-tête rempli par l'IA ne signifie pas que le tableau a lui aussi été extrait par l'IA ; les champs d'en-tête et les tableaux sont décidés séparément.

Le guide de diagnostic [Quel chemin d'extraction a été utilisé ?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) explique les onglets, les identifiants de source et les journaux. La page [Modèle d'IA](ai-model.md) explique la norme de l'organisation et les dérogations liées aux modèles.

<figure><img src="../../../../.gitbook/assets/classify-overview-fr-1231.png" alt="Onglets Général, Règles de classification et Modèles d’IA avec les deux premières sections ouvertes."><figcaption><p>Dans Général, vérifiez comment DocBits sépare les documents et combien de pages il traite.</p></figcaption></figure>

## Général <a href="#general" id="general"></a>

{% hint style="warning" %}
Les paramètres de cette page s'appliquent à toute l'organisation et aux documents traités ensuite. Redémarrez un document pour le réextraire avec un paramètre modifié.
{% endhint %}

Dans **Général**, développez la section à modifier. Vérifiez d’abord l’organisation sélectionnée. La plupart des modifications sont enregistrées immédiatement. Si vous modifiez le **Motif du code-barres** et que le champ contient une valeur, validez le motif avant de l’enregistrer. Si vous changez la version de l’extraction de tableaux, DocBits vous demande de confirmer.

### Division de documents <a href="#document-splitting" id="document-splitting"></a>

**Diviser** détermine si un document téléversé est divisé en plusieurs documents lorsqu'un code-barres apparaît sur l'une de ses pages. La liste déroulante propose :

* Par défaut, DocBits traite le fichier comme un seul document.
* **Divisé par code-barres / QR code** – le document est divisé à chaque code-barres détecté.

<figure><img src="../../../../.gitbook/assets/classify-split-fr-1231.png" alt="Division par code-barres ou code QR avec les types CODE-128 et QR-CODE. Le motif est masqué."><figcaption><p>Le type de code et le motif déterminent les endroits où DocBits divise le fichier.</p></figcaption></figure>

Lorsque **Divisé par code-barres / QR code** est sélectionné, deux champs supplémentaires apparaissent :

* **Type de code-barres** – un ou plusieurs types de codes-barres à détecter, par exemple *CODE-128* ou *QR-CODE*.
* **Motif du code-barres** – une regex à laquelle la valeur du code-barres doit correspondre pour déclencher la division. Laissez le champ vide pour diviser sur n'importe quel code-barres des types sélectionnés. Le motif est validé avant d'être enregistré ; une expression invalide est signalée immédiatement.

Après une division réussie, le document parent est supprimé et les pages continuent sous forme de documents distincts qui partagent le même lot.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Illustration isométrique de huit feuilles dans un bac, avec un scanner qui lit un code-barres sur la feuille 6. Des intercalaires se dressent devant les feuilles 3 et 6 et répartissent les feuilles en trois documents, et un élastique entoure l'ensemble du bac."><figcaption><p>Exemple avec le motif <code>^INV\\d{6}$</code> : les codes des feuilles 3 et 6 correspondent et chacun démarre un nouveau document, le code de la feuille 4 ne correspond pas et ne divise rien, et l'élastique représente le lot que partagent les documents obtenus.</p></figcaption></figure>

### Traitement des documents <a href="#document-processing" id="document-processing"></a>

**Pages à traiter** limite le nombre de pages océrisées, classifiées et extraites par document.

<figure><img src="../../../../.gitbook/assets/classify-process-fr-1231.png" alt="Le champ Pages à traiter contient la valeur 10."><figcaption><p>Dans cet exemple, DocBits traite les dix premières pages. Pour traiter toutes les pages, laissez le champ vide ou saisissez 0.</p></figcaption></figure>

* Vide ou **0** signifie que toutes les pages sont traitées.
* Un nombre *N* limite l'OCR, la classification et l'extraction aux *N* premières pages. Le document complet est toujours stocké, affiché et exporté ; les pages au-delà de la limite sont affichées en lecture seule.

### Formatage du montant <a href="#amount-formatting" id="amount-formatting"></a>

Deux interrupteurs contrôlent la comparaison des montants avec les données de base et les bons de commande.

<figure><img src="../../../../.gitbook/assets/classify-amount-fr-1231.png" alt="Les deux options de comparaison des montants sont désactivées."><figcaption><p>La tolérance par défaut s’applique si vous ne choisissez ni l’arrondi ni la correspondance exacte.</p></figcaption></figure>

| Autoriser l’arrondi | Exiger une correspondance exacte | Écart admis lors de la comparaison des montants |
| --- | --- | --- |
| désactivé | désactivé | ±0,05 (comportement par défaut) |
| activé | désactivé | ±0,5 |
| désactivé | activé | aucun, les montants doivent correspondre exactement |

Un seul des deux interrupteurs peut être actif à la fois ; activer l'un désactive l'autre. Choisissez la correspondance exacte uniquement si vos données de base et vos bons de commande portent les mêmes montants au centime près.

### Extraction de tableaux <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**Prerequisites for a working table extraction**

* Le type de document dispose de **table columns** (Paramètres → Traitement des documents → Types de documents → [Table Columns](../../global-settings/document-types/table-columns/README.md)). Sans colonnes, il n'y a rien dans quoi extraire.
* **Extraction de table** ou **Extraction de table AI** est activé ci-dessous, pour toute l'organisation.
* Le document contient du texte lisible : l'OCR a été exécuté, ou l'E-Text est utilisé pour les PDF nativement numériques ([Paramètres OCR](../ocr-settings.md)).
* L'entraînement et les dérogations de modèle d'IA s'appliquent **per layout**, et non par nom de fournisseur. Un tableau entraîné s'applique à tous les documents que DocBits associe à cette mise en page. Ils proviennent généralement d'un seul fournisseur, mais peuvent aussi provenir d'un autre fournisseur avec une mise en page très similaire.
{% endhint %}

Vous pouvez extraire des tableaux des documents en activant soit **Extraction de table**, soit **Extraction de table AI**. Un tableau entraîné (qu'il soit basé sur l'IA ou manuel) est toujours lié à une mise en page reconnue.

<figure><img src="../../../../.gitbook/assets/classify-table-fr-1231.png" alt="Section Extraction avec les deux options d’extraction de tableaux activées."><figcaption><p>La première option utilise les règles. La seconde, intitulée « Extraction de table AI », permet d’utiliser l’intelligence artificielle.</p></figcaption></figure>

**Extraction de table** – active l'extraction de tableaux basée sur des règles. Les tableaux sont entraînés par mise en page sur l'écran de validation (*Go to table extraction view*).\
En savoir plus sur l'entraînement [ici](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**Extraction de table AI** – utilise l'IA pour extraire les tableaux de n'importe quel fournisseur sans entraînement. Si les résultats pour une mise en page ne sont pas assez précis, entraînez le tableau sur un document ayant cette mise en page ; les règles enregistrées prennent alors le pas sur l'IA pour cette mise en page.

**Utiliser la vision par extraction de tableaux (IA)** – choisissez l'entrée de l'extraction de tableaux par IA dans une liste déroulante à quatre modes. Il s'agit d'une sélection de mode, et non d'un interrupteur marche/arrêt distinct. Changer le mode sélectionné enregistre immédiatement le paramètre :

* **Désactivé (texte uniquement)** – Seul le texte OCR est utilisé.
* **Images uniquement** – Seule l'image de la page est lue.
* **Hybride (texte et images)** – La couche de texte et l'image de la page sont combinées dans la même requête.
* **Automatique (décision par document)** – DocBits choisit, pour chaque document, l'entrée texte seule ou hybride.

<figure><img src="../../../../.gitbook/assets/classify-vision-fr-1231.png" alt="Menu de vision avec le mode Désactivé (texte uniquement) sélectionné."><figcaption><p>DocBits peut analyser le texte, les images ou les deux. En mode automatique, il choisit la méthode pour chaque document.</p></figcaption></figure>

**Utiliser l'extraction structurée (IA)** – l'interrupteur définit la valeur par défaut de l'organisation pour la sortie structurée. Les colonnes demandées dépendent de la sélection Use AI à trois états ; les dérogations de modèle et l'entraînement fournisseur comptent aussi. Lisez le [guide complet de configuration, d'aperçu et d'exemple](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) pour Structured Output for Tables.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-fr-20261104.png" alt="Contrôles actuels d'extraction. Structured Output est désactivé dans cette configuration existante, aucun aperçu de schéma n'est donc affiché."><figcaption><p>Contrôles actuels d'extraction. Structured Output est désactivé dans cette configuration existante, aucun aperçu de schéma n'est donc affiché.</p></figcaption></figure>

**Extraction de tableaux pour le calcul des coûts** – lorsque cette option est activée, DocBits peut extraire les éléments de coût des tableaux au niveau des lignes et les classer en conséquence.\
Explication détaillée disponible [ici](table-extraction-for-costing-element.md).

**Extraction automatique du code fiscal** – lorsque cette option est activée, le système remplit automatiquement le champ **Tax Code** sur l'écran de validation, à condition qu'un champ de code fiscal soit configuré.\
Plus d'informations sur ce paramètre [ici](auto-extract-tax-code.md).

**Enregistrer les règles d’extraction (administrateurs)** – seuls les administrateurs peuvent cliquer sur *Save Rules* dans l'entraînement de tableau. Activez cette option lorsque des utilisateurs enregistrent régulièrement des règles qui cassent l'extraction d'un fournisseur.

**Extraire les champs masqués** – les champs marqués comme masqués dans les paramètres de champ sont également extraits. Utilisez cette option lorsqu'une valeur est nécessaire à une règle ou à un export mais ne doit pas être affichée sur l'écran de validation.

**Modèle d’IA** – définit le modèle de l'organisation pour l'extraction des champs et des tableaux. Le menu propose Full, Fast, Nexus, Nexus Flash, Auto et Auto Nexus. Vérifiez la disponibilité, la qualité, la durée d'exécution et le coût avec des documents représentatifs. Un niveau n'est pas toujours le plus précis ou le plus rapide pour chaque document. Les dérogations de modèle peuvent remplacer le paramètre de l'organisation. Le tableau sous le sélecteur montre :

* Quels **fournisseurs** utilisent quel modèle d'IA
* S'ils utilisent l'extraction structurée (IA) et l'E-Text
* Des options pour supprimer une entrée et ainsi réinitialiser le fournisseur au réglage par défaut

Ce paramètre est expliqué en détail [ici](ai-model.md).

#### Pourquoi le tableau est-il différent d'un fournisseur à l'autre ?

Le traitement des tableaux dépend des règles et paramètres enregistrés dans le contexte du fournisseur ou du modèle concerné :

* **Saved rules** (entraînement de tableau) : position du tableau et mappage de ses colonnes sur la mise en page de ce fournisseur.
* **AI table tags and formatting rules** : indications que l'utilisateur a enregistrées pour le tableau IA de cette mise en page.
* **Template-specific AI model:** la sélection effectuée sur l'écran de validation est enregistrée par organisation et par modèle d'extraction courant. Elle ne modifie pas automatiquement tous les modèles du même fournisseur. Sans dérogation, le paramètre d'organisation applicable est utilisé.

Ainsi, le fournisseur A, qui dispose de règles enregistrées, affiche un tableau déterministe dans l'onglet *Extracted table* de l'écran de validation, tandis que le fournisseur B, sans règles, obtient le *AI Extracted table*. Pour que le fournisseur B se comporte comme A, entraînez une fois le tableau de B. Pour réinitialiser un fournisseur, supprimez ses règles sur l'écran de validation ou réinitialisez ses données d'entraînement dans le tableau AI Model. Cela suppose que DocBits associe A et B à des mises en page différentes : si les deux partagent une mise en page, ils partagent aussi les règles enregistrées, et la suppression des règles concerne les deux.

<a id="preference-keys"></a>

#### Clés de préférence

Chaque interrupteur de cette section est stocké sous forme de préférence d'organisation. Utilisez la clé lorsque vous définissez la valeur via l'API (`/preferences/set_preference`), un script ou le DocBits MCP (`get_preference` / `set_preference`).

| Paramètre | Clé de préférence | Valeurs | Valeur par défaut | Portée |
|---|---|---|---|---|
| Diviser | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organisation |
| Type de code-barres | `SPLIT_DOCUMENT_BARCODE_TYPE` | liste des noms de types de codes-barres | vide | Organisation |
| Motif du code-barres | `SPLIT_DOCUMENT_BARCODE_PATTERN` | chaîne regex | vide | Organisation |
| Pages à traiter | `RESTRICT_TO_PAGES` | nombre ; vide ou `0` = toutes les pages | `150` (voir les remarques) | Organisation |
| Autoriser l'arrondi lors de la comparaison des montants | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organisation |
| Exiger une correspondance exacte pour la comparaison des montants | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organisation |
| Extraction de table | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organisation |
| Extraction de table AI | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organisation |
| Utiliser la vision par extraction de tableaux (IA) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto` ; si non défini, la préférence héritée détermine le mode | vide, équivaut à `off` (voir les remarques) | Organisation |
| Vision pour les tableaux (ancien réglage) | `TABLE_EXTRACTION_USE_VISION` | `true` / `false` ; équivaut en pratique à `vision` | `false` | Organisation |
| Utiliser l'extraction structurée (IA) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | valeur de l'environnement (voir les remarques) | Organisation ; dérogation possible par mise en page |
| Extraction de tableaux pour le calcul des coûts | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organisation |
| Extraction automatique du code fiscal | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organisation |
| Enregistrer les règles d’extraction (administrateurs) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organisation |
| Extraire les champs masqués | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organisation |
| Modèle d’IA | `AI_MODEL` | nom du niveau : Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (défini via le sélecteur AI Model ; les valeurs techniques stockées sont gérées par DocBits) | valeur de l'environnement (voir les remarques) | Organisation ; dérogation possible par mise en page |
| Version de l’extraction de tableaux (confirmation) | `TBL_EXT_VERSION` | chaîne de version | – | Organisation |
| Paramètres OCR → Utiliser les données de l’IA pour les tableaux si disponibles | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organisation |
| Paramètres OCR → Utiliser le texte électronique si disponible | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organisation ; dérogation possible par mise en page |

Remarques :

* Les préférences booléennes sont stockées sous forme des chaînes `true` / `false`. Une clé non définie utilise la valeur par défaut de ce paramètre ; l'interface affiche **Extraire les champs masqués** comme activé lorsqu'il n'est pas défini. Ne partez pas du principe que toute clé absente signifie false. Pour la plupart de ces clés, DocBits convertit `1` ou `0` en `true` / `false`. Ce n'est pas le cas de toutes : `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` et `CHARGES_TABLE_EXTRACTION`, par exemple, sont stockées exactement telles qu'elles sont envoyées. Envoyez toujours `true` ou `false`.
* `RESTRICT_TO_PAGES` : tant que votre organisation n'a pas enregistré sa propre valeur, la valeur par défaut de `150` pages s'applique. Une valeur vide enregistrée ou `0` signifie toutes les pages.
* `AI_MODEL` et `USE_STRUCTURED_EXTRACTION` n'ont pas de valeur par défaut fixe : tant que votre organisation n'a pas enregistré sa propre valeur, la valeur par défaut de votre environnement DocBits s'applique. La page des paramètres affiche la valeur en vigueur. Pour une nouvelle mise en page sans règles de tableau enregistrées, DocBits peut activer automatiquement l'extraction structurée et l'enregistrer pour cette mise en page, voir [Structured Output pour les tableaux](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* `TABLE_EXTRACTION_VISION_MODE` non défini est résolu à partir de l'ancien interrupteur `TABLE_EXTRACTION_USE_VISION` : `true` donne `vision`, toute autre valeur donne `off`.
* La modification d'une clé prend effet pour les documents traités ensuite. Redémarrez un document pour le réextraire avec le nouveau paramètre.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` et `USE_ETEXT_IF_AVAILABLE` peuvent faire l'objet d'une dérogation pour une seule mise en page : un administrateur ouvre un document ayant cette mise en page sur l'écran de validation et modifie le réglage sous **More options**. La dérogation prend alors le pas sur la préférence de l'organisation et le document redémarre. Voir [Modèle d'IA propre au fournisseur](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) et [Structured Output pour les tableaux](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Avec le [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md), `get_preference` lit une clé et `set_preference` l'écrit. L'écriture exige des droits d'administrateur de l'organisation.

### Document électronique <a href="#electronic-document" id="electronic-document"></a>

**Traiter les documents non pris en charge ZUGFeRD PDF** – si cette option est activée, les versions **ZUGFeRD** non prises en charge sont traitées comme des PDF standard et le XML intégré est ignoré.

La liste des versions **ZUGFeRD** prises en charge se trouve [ici](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/classify-edoc-fr-1231.png" alt="Option de traitement des PDF ZUGFeRD non pris en charge activée."><figcaption><p>Si la version de ZUGFeRD est incompatible, DocBits traite le PDF sans utiliser le XML intégré.</p></figcaption></figure>

## Règles de classification <a href="#classification-rules" id="classification-rules"></a>

L'onglet **Règles de classification** liste les règles qui attribuent automatiquement un type de document pendant le traitement. Chaque règle compare un **regex pattern** au nom de source du document et, en cas de correspondance, définit le type de document et éventuellement un sous-type de document.

Basculez vers cet onglet en cliquant sur **Règles de classification** en haut de la page.

<figure><img src="../../../../.gitbook/assets/classify-rules-fr-1231.png" alt="Recherche par colonne, bouton Ajouter et en-têtes du tableau des règles de classification."><figcaption><p>Recherchez une règle existante ou cliquez sur Ajouter pour en créer une.</p></figcaption></figure>

Le tableau contient une ligne par règle, avec les colonnes suivantes :

* **Type** – où le motif est appliqué. Deux types existent : **Barcode** et **E-Mail**.
* **Motif** – la regex enregistrée pour la règle.
* **Type de document** – le type de document attribué lorsque le motif correspond.
* **Sous-type de document** – le sous-type de document attribué lorsque le motif correspond.
* **Sous-organisation** – la sous-organisation à laquelle la règle est limitée. Vide signifie que la règle s'applique à toutes les sous-organisations.
* **Actions** – le menu de ligne avec *Edit* et *Delete*.

Le champ de recherche au-dessus du tableau filtre toutes les colonnes, y compris les libellés affichés des colonnes de liste déroulante.

### Ajouter une nouvelle règle de classification

1.  Cliquez sur **Ajouter** au-dessus du tableau.

    <figure><img src="../../../../.gitbook/assets/classify-rule-fr-1231.png" alt="Formulaire Configurer la règle de classification avec le champ Motif et le bouton Afficher l’aide."><figcaption><p>Le type de règle détermine la source à comparer au motif. Le type de document indique la catégorie à attribuer en cas de correspondance.</p></figcaption></figure>
2. Renseignez les champs :
   * **Motif** (obligatoire) – la regex que la règle recherche.
   * **Type** (obligatoire) – **Barcode** ou **E-Mail**. Cela détermine le nom de source auquel le motif est comparé.
   * **Sous-organisation** *(facultatif)* – limite la règle à une seule sous-organisation.
   * **Type de document** – le type de document attribué lorsque le motif correspond.
   * **Sous-type de document** *(facultatif)* – un type plus spécifique ; la liste dépend du type de document sélectionné. Changer le type de document efface le sous-type de document.
3.  Cliquez sur **Enregistrer**.

La boîte de dialogue valide le motif avant l'enregistrement. Un motif déjà utilisé par une autre règle est refusé avec *Pattern already exists* ; un motif vide est refusé avec le message de champ obligatoire.

#### Aide sur les motifs

L'interrupteur **Afficher l'aide** sous le champ de motif ouvre une référence intégrée présentant les formats de nom de source auxquels le motif est comparé :

* **O365** – `Courriel partagé + Dossier › Courriel partagé › Dossier › Courriel › Identifiant`
* **Gmail** – `Courriel + Dossier › Dossier › Courriel › Identifiant`

<figure><img src="../../../../.gitbook/assets/classify-help-fr-1231.png" alt="Formats des noms de source O365 et Gmail et exemples d’expressions régulières."><figcaption><p>Vérifiez l’ordre des champs selon le service de messagerie. Le deux-points sépare les champs du nom de source.</p></figcaption></figure>

Exemples donnés dans le panneau :

* `.*@acme\.de.*` – n'importe quelle source de cette boîte aux lettres
* `^ap@acme\.de:.*` – une boîte aux lettres précise, n'importe quel dossier

Astuce : ancrez avec `^` / `$` pour des correspondances exactes, échappez les points avec `\.`, et utilisez `:` comme séparateur de champs. Le premier ensemble de champs présent dans le nom de source l'emporte.

Si vous utilisez le type **E-Mail**, le motif est comparé aux noms de boîte aux lettres et de dossier du courrier importé, et non au contenu du document.

### Modifier une règle de classification

1.  Cliquez sur les trois points dans la colonne **Actions** de la règle à modifier.
2.  Sélectionnez **Edit**. La boîte de dialogue s'ouvre avec les valeurs actuelles de la règle.
3. Modifiez le motif, le type, la sous-organisation, le type de document ou le sous-type de document.
4.  Cliquez sur **Enregistrer**.

La même validation que lors de l'ajout s'applique : le motif ne doit être ni vide ni identique à celui d'une autre règle.

### Supprimer une règle de classification

1. Cliquez sur les trois points dans la colonne **Actions**.
2. Sélectionnez **Delete**.

La règle est retirée immédiatement de la liste. Supprimer une règle ne modifie pas les documents déjà classifiés avec elle.

## Modèles d'IA <a href="#ai-models" id="ai-models"></a>

L'onglet **Modèles d'IA** affiche les modèles entraînés sur mesure disponibles pour la classification des documents et leurs libellés. Il n'apparaît que lorsque le module des modèles et libellés est activé pour votre organisation.

<figure><img src="../../../../.gitbook/assets/classify-models-fr-1231.png" alt="Onglet Modèles d’IA avec le message « Aucun enregistrement trouvé ! »."><figcaption><p>La liste est vide si votre organisation ne dispose pas encore de modèles personnalisés.</p></figcaption></figure>

Si aucun modèle personnalisé n'est disponible pour l'organisation, l'onglet affiche *Aucun enregistrement trouvé !*.

### Modèles

Chaque modèle est une entrée dépliable avec :

* Le **model name** et un badge **Default** sur le modèle utilisé lorsque rien d'autre ne s'applique.
* Le nombre de **labels** entraînés pour ce modèle.
* Par modèle, une fois déplié : **Type**, **First page only** et **Version**.

Sous ces informations sont listés les libellés du modèle.

### Libellés

Les libellés sont ce que le modèle apprend. Chaque libellé associe un motif reconnu par le modèle à un type de document.

* **Name** – le nom du libellé.
* **Next model** – un modèle qui poursuit le traitement de la sortie de ce libellé.
* **DOC TYPE** – le type de document attribué par le libellé.
* **Sous-type de document** – un type plus spécifique pour le libellé.
* **Priority** – l'ordre dans lequel les libellés sont évalués ; les nombres les plus bas d'abord.

Le champ de recherche au-dessus du tableau des libellés filtre les libellés du modèle sélectionné.

### Modifier un libellé

Cliquez sur l'icône de crayon d'une ligne de libellé pour ouvrir la boîte de dialogue de modification. Elle propose **Next model** et **Type de document** ; renseignez l'un des deux, car la boîte de dialogue exige soit un modèle suivant, soit un type de document. Cliquez sur **Enregistrer** pour appliquer la modification.

## Pages connexes

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output pour les tableaux](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [Modèle d'IA](ai-model.md) – les six niveaux d'extraction et comment un fournisseur obtient son propre modèle
* [Extraction automatique du code fiscal](auto-extract-tax-code.md)
* [Extraction de tableaux pour le calcul des coûts](table-extraction-for-costing-element.md)
* [Paramètres OCR](../ocr-settings.md)