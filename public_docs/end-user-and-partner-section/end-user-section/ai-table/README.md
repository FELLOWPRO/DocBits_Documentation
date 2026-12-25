# AI Table

Utilisez AI Table pour vérifier les lignes extraites, corriger les colonnes et enregistrer des instructions adaptées à une mise en page fournisseur. Choisissez ci-dessous le guide correspondant à votre tâche. Structured Output dispose de son propre guide de configuration, avec Par défaut/Oui/Non, des dérogations, l'aperçu et un exemple complet.

* [Paramètres et dérogations](configuration.md)
* [Structured Output pour les tableaux](structured-output.md)
* [Colonnes et corrections](columns-and-corrections.md)
* [Instructions IA](ai-instructions.md)
* [Étiquettes de tableau AI](ai-table-tags.md)
* [Expliquer l'extraction et diagnostiquer](explain-extraction.md)
* [Assistant et droits](assistant-and-permissions.md)
* [Vidéos](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Illustration isométrique d'un lecteur de tableau : une tête de lecture avec une cartouche d'instructions parcourt le tableau d'un document, un panneau de raccordement branche chaque colonne renvoyée sur une colonne configurée, et les colonnes configurées se dressent comme des bacs dotés chacun d'un bouton Use AI à trois positions."><figcaption><p>L'IA lit le tableau et renvoie des colonnes. Chaque colonne renvoyée est associée à une colonne de tableau configurée (une colonne renvoyée sans association reste masquée), chaque colonne configurée a son propre réglage « Utiliser l'IA » (Par défaut, Oui ou Non), et les instructions IA ainsi que <strong>Enregistrer comme formation</strong> déterminent la façon dont les documents suivants de la mise en page fournisseur sont lus.</p></figcaption></figure>

## Quand obtenez-vous le tableau AI

* Un administrateur a activé **Extraction de table AI** (Paramètres → Traitement des documents → Classification et extraction, voir [Paramètres pour les administrateurs](.#settings-for-admins)). Si l'option est désactivée, la zone du tableau affiche _La table AI s'affichera ici. Activer dans …_.
* Vérifiez le texte lisible ou l'entrée Vision sélectionnée. Des règles de tableau classiques enregistrées peuvent encore déterminer le chemin de tableau effectif ; vérifiez [quel chemin d'extraction a réellement été utilisé](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* Chaque colonne dispose de sa propre sélection « Utiliser l'IA » à trois états. Vérifiez la source effective et les règles enregistrées pour la mise en page ainsi que cette sélection ; activer Structured Output ne remplace pas tous les tableaux issus de règles.

Le niveau d'IA qui lit le tableau (Fast, Full, Nexus) est défini par organisation et peut être remplacé pour chaque mise en page, voir [Modèle d'IA spécifique au fournisseur](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## Le tableau AI en un coup d'œil

<figure><img src="../../../.gitbook/assets/ai-table-overview-fr.png" alt="Tableau extrait par l'IA avec ses en-têtes de colonnes et quatre lignes"><figcaption><p>Les deux onglets, le tableau extrait par l'IA et ses en-têtes de colonnes.</p></figcaption></figure>

* **Onglets.** _TABLEAU EXTRAIT IA_ est ce que l'IA a lu. _TABLEAU EXTRAIT_ est le tableau classique issu des règles entraînées. L'onglet IA s'ouvre par défaut lorsque le document possède un tableau AI.
* **En-tête de colonne.** Chaque colonne affiche son nom, un petit symbole d'**origine** (survolez-le : _IA · cartographie_, _IA · synonyme_, etc. indiquent comment l'IA a associé la colonne), un menu **trois points** et, pour une colonne associée, un **bouton de nom** sur lequel vous pouvez cliquer pour changer la colonne concernée.
* **Boutons de ligne.** Le **x** au début d'une ligne supprime cette ligne. Un clic droit sur une ligne ouvre _Sélectionner comme coût supplémentaire_ / _Remove as additional cost_.
* **Barre d'outils du bas.** Les icônes en bas de l'écran ajoutent ou masquent des colonnes et des lignes, voir [Barre d'outils du bas](columns-and-corrections.md#barre-doutils-du-pied-de-page).
* **Carte d'instructions IA** sous le tableau : prompt, colonnes supplémentaires, **Test de changement**, **Appliquer**, **Enregistrer comme formation**, **Supprimer**, **Exporter**, voir [Donner des instructions à l'IA](.#give-the-ai-instructions).

{% hint style="info" %}
Les commandes de colonne ne fonctionnent que si vous pouvez modifier le document. Si elles sont grisées, le document est en lecture seule ou verrouillé dans une autre session. Lorsque le bandeau rouge indique que le document est verrouillé par votre propre utilisateur dans une autre session, **Déverrouiller** reprend le verrou.
{% endhint %}

## Réextraire le tableau AI <a id="re-extract-the-ai-table"></a>

Il n'existe pas de bouton unique pour relancer l'IA. Le résultat dépend de ce que vous modifiez :

| Vous voulez | Utilisez | Ce qui se passe |
| --- | --- | --- |
| Que l'IA lise le tableau autrement | **Prompt pour l'IA** ou **Colonnes supplémentaires pour l'IA**, puis **Appliquer** | L'IA relit le tableau de ce document. |
| Modifier l'association des colonnes, les colonnes masquées ou **Extract From** | Les commandes de colonne | DocBits reconstruit le tableau à partir du résultat IA enregistré. Pas de nouvelle exécution de l'IA. |
| Voir d'abord le résultat | **Test de changement** (apparaît après une modification) | Affiche une comparaison. Rien n'est écrit. |
| Extraire sans les règles enregistrées | **Supprimer** dans la carte d'instructions IA | Supprime les règles de tableau enregistrées de cette mise en page, y compris pour les documents suivants, et réextrait le tableau. |
| Utiliser un autre modèle d'IA, l'extraction structurée ou E-Text | **Plus d'options** (administrateurs uniquement) | Enregistre le réglage pour cette mise en page et redémarre le document. |
| Retraiter tout le document | [Redémarrer le document](../dashboard/row-actions.md) | Relit tous les champs et le tableau avec les paramètres actuels et l'entraînement enregistré. |

{% hint style="info" %}
**Appliquer** ne lance pas de nouvelle exécution de l'IA si le prompt et les colonnes supplémentaires sont inchangés. Même après **Supprimer** ou un redémarrage, DocBits peut réutiliser une réponse IA enregistrée pour ce document si son contenu, les instructions et les paramètres sont identiques. Le tableau peut alors rester le même.
{% endhint %}

Étapes : [Réextraire le tableau AI étape par étape](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Paramètres pour les administrateurs <a id="settings-for-admins"></a>

Continuez ici : [Paramètres et dérogations](configuration.md).

### Utiliser l'IA par colonne

Continuez ici : [Structured Output pour les tableaux](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Modifier une colonne

Continuez ici : [Colonnes et corrections](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## Donner des instructions à l'IA <a id="give-the-ai-instructions"></a>

Continuez ici : [Instructions IA](ai-instructions.md).


## Voir ce que l'IA a fait

Continuez ici : [Expliquer l'extraction et diagnostiquer](explain-extraction.md).


## Exemples pratiques

Continuez ici : [Expliquer l'extraction et diagnostiquer](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## L'Assistant et le tableau AI

Continuez ici : [Assistant et droits](assistant-and-permissions.md).


## Qui peut faire quoi

Continuez ici : [Assistant et droits](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Série de vidéos

Continuez ici : [Vidéos](videos.md#video-series).


## Vidéo administrateur : modifier une colonne

Continuez ici : [Vidéos](videos.md#admin-column).

## Pages associées

* [Étiquettes et instructions de tableau AI](ai-table-tags.md)
* [Formation des champs de ligne / formation des tableaux](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Modèle d'IA spécifique au fournisseur](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [Quel chemin d'extraction a été utilisé ?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
