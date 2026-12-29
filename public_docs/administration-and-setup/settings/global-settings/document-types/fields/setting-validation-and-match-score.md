# Paramétrage de la validation et du score de correspondance

**Validation forcée**, **OCR** et **Score de correspondance** déterminent quand la valeur d’un champ nécessite l’attention d’une personne. Ce sont des paramètres distincts, définissables pour chaque champ d’un type de document.

Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez **Champs** sur la carte du type de document et utilisez **Recherche par nom** pour trouver un champ, par exemple `invoice_id` (affiché comme **Numéro de facture**). Cliquez sur **Enregistrer les paramètres** après chaque modification.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-fr.png" alt="Paramètres de champs avec des colonnes distinctes pour la validation forcée, l’OCR et le score de correspondance."><figcaption><p>La validation forcée, l’OCR et le score de correspondance sont des colonnes distinctes dans la ligne du champ.</p></figcaption></figure>

## Validation forcée

Lorsque la **Validation forcée** est activée, un utilisateur doit confirmer la valeur du champ dans l’écran de validation. Jusque-là, le champ est signalé comme « requiert une validation » et le document n’est pas prêt. Utilisez-la pour les valeurs dont une erreur coûte cher, comme les montants ou les coordonnées bancaires.

* Elle est distincte de **Obligatoire**. **Obligatoire** vérifie uniquement que le champ a une valeur ; marquer un champ comme obligatoire n’active pas la validation forcée.
* La case à cocher est verrouillée pour les champs **Masqués** ; activer **Masqué** désactive aussi la validation forcée.
* Elle ne crée ni règle de comparaison ni expression régulière. Les contrôles personnalisés se configurent séparément, voir [Règles de validation personnalisées](../custom-validation-rules.md).

## Seuil OCR

La valeur **OCR** est la confiance de reconnaissance minimale (0 à 100) qu’une valeur doit atteindre. Si la confiance d’une valeur extraite est inférieure et que personne n’a encore confirmé le champ, DocBits signale le champ par un message de « faible confiance » afin qu’un utilisateur le vérifie.

## Seuil du score de correspondance

La valeur **Score de correspondance** est le score de correspondance minimal (0 à 100) qu’une valeur doit atteindre. Si le score d’une valeur extraite est inférieur et que personne n’a encore confirmé le champ, DocBits signale le champ par un message de « faible score de correspondance ».

## Valeurs par défaut et valeurs par champ

* Chaque ligne de champ porte ses propres valeurs **OCR** et **Score de correspondance**, fixé à 50 sauf modification. Les curseurs du haut inscrivent leur valeur dans toutes les lignes à la fois et remplacent les valeurs propres aux champs.
* Une valeur dans une ligne de champ s’applique à ce champ uniquement ; il n’y a pas d’héritage depuis les curseurs.
* Un seuil plus élevé produit plus d’avertissements et plus de contrôles manuels ; un seuil plus bas en produit moins. Commencez par les valeurs par défaut et ne modifiez un seuil que pour les champs qui provoquent régulièrement des valeurs erronées ou des avertissements inutiles.
* **Restaurer les valeurs par défaut** réinitialise tous les paramètres de champs du type de document (et pas seulement les seuils), immédiatement et sans confirmation. N’y recourez que si vous souhaitez abandonner tous vos paramètres personnalisés.

Un champ est contrôlé dans cet ordre : **Obligatoire** (valeur manquante), puis **Validation forcée**, puis les seuils OCR et Score de correspondance.

Pour les autres colonnes, voir [Champs](README.md) et [Configuration des propriétés de champ](configuring-field-properties-1.md).

**Quand une correspondance est-elle fiable ?** · [Diagnostic](../../../../../practice/50-cases.md#set-6)
