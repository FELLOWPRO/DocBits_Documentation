# Objectif et utilisation

Les **paramètres de champs** déterminent, par type de document, la manière dont chaque champ est traité pendant le traitement et la validation : s’il doit être renseigné, si les utilisateurs peuvent le voir ou le modifier, si une personne doit le confirmer, et quel niveau de confiance la reconnaissance doit atteindre pour qu’une valeur soit acceptée sans avertissement.

Ouvrez la page sous **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Champs** sur la carte du type de document.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_fields_overview-fr.png" alt="Page de configuration des champs du type de document Facture avec les curseurs de reconnaissance en haut et le groupe de champs de la facture en dessous"><figcaption><p>Paramètres de champs du type de document Facture : curseurs de reconnaissance en haut, une ligne par champ en dessous.</p></figcaption></figure>

## Quand modifier les paramètres de champs

* Une valeur est régulièrement absente ou erronée et les utilisateurs ne doivent pas pouvoir terminer un document sans elle : marquez le champ **Obligatoire**.
* Une valeur doit toujours être contrôlée par une personne, par exemple un montant qui est payé : utilisez la **Validation forcée**.
* Une valeur n’est affichée qu’à titre d’information ou est renseignée par un script : utilisez **Lecture seule** ou **Masqué**.
* Trop de champs sont signalés par un avertissement de faible confiance ou de faible correspondance, ou trop peu : ajustez les seuils **OCR** et **Score de correspondance**.

## À garder à l’esprit

* Une modification s’applique uniquement au type de document sélectionné. Les autres types de documents conservent leurs propres paramètres.
* Les modifications des lignes de champs sont appliquées lorsque vous cliquez sur **Enregistrer les paramètres**. **Restaurer les valeurs par défaut**, **Créer un champ** et **Créer un nouveau groupe** agissent immédiatement.
* Des paramètres tels que **Obligatoire** et **Validation forcée** modifient ce que les utilisateurs doivent faire avant qu’un document puisse être validé. Vérifiez quelques documents réels après chaque modification, idéalement d’abord dans une organisation de test.

Le détail de chaque colonne est décrit dans [Champs](README.md) et [Configuration des propriétés de champ](configuring-field-properties-1.md).
