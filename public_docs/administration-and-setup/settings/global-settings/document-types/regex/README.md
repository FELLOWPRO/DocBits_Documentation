# Expressions régulières (Regex)

Une expression régulière (regex) décrit un motif de texte, par exemple un mot tel que « Gutschrift » ou la forme d'un numéro de commande. DocBits utilise les expressions régulières à deux endroits : pour classer des documents avec le Gestionnaire Regex, et dans les scripts pour lire ou nettoyer des valeurs.

## Classer des documents avec le Gestionnaire Regex

Le Gestionnaire Regex classe un document en cherchant un motif dans son texte. Si le motif correspond, le document reçoit le type de document (et, pour un motif d'origine, l'origine) auquel le motif appartient. Un motif pour « Gutschrift » peut, par exemple, classer un document comme note de crédit.

Vous l'utilisez lorsque vous créez un type de document personnalisé : choisissez **Regex** au lieu de **Auto** à l'étape de création. Il n'existe pas d'entrée Regex distincte sur les cartes des types de documents. Les étapes sont décrites dans [Gestionnaire Regex](../../../../setup/document-types/regex-manager.md).

## Utiliser les expressions régulières dans les scripts

Les scripts peuvent rechercher et remplacer du texte avec les fonctions `re_search`, `re_sub` et `re_findall`, par exemple pour extraire un numéro de commande du texte du document ou pour supprimer des caractères indésirables d'un numéro de facture. Voir [Fonctions utilitaires](../script/scripting-in-docbits/utility-functions.md) et [Scripts dans DocBits](../script/scripting-in-docbits/README.md).

## Écrire et tester un motif

1. Notez ce que le motif doit trouver et rassemblez des exemples réels, y compris des valeurs qui ne doivent **pas** correspondre.
2. Gardez le motif aussi simple que possible. Utilisez `\d` pour un chiffre, `\w` pour une lettre, un chiffre ou un tiret bas, `\s` pour un espace, `.` pour n'importe quel caractère, `?` pour zéro ou un, `+` pour un ou plusieurs et `*` pour un nombre quelconque de répétitions. Faites précéder les caractères spéciaux tels que `.` d'une barre oblique inverse si vous voulez désigner le caractère lui-même.
3. Soyez assez précis pour éviter les fausses correspondances, par exemple `Order number:\s*(\d+)` plutôt que `\d+`.
4. Testez avec des documents de différents fournisseurs et mises en page avant de vous fier au motif. Dans un environnement client, testez d'abord dans une organisation de test.
5. Documentez à quoi sert le motif, afin que vos collègues puissent le maintenir.

Si un motif correspond à trop de choses, vérifiez les parties gourmandes telles que `.*` et rendez-les plus précises. S'il ne correspond à rien, vérifiez les espaces, les sauts de ligne et les caractères spéciaux dans le texte du document.
