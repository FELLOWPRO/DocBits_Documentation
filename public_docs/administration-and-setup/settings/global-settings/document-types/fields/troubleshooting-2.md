# Dépannage

Problèmes typiques liés aux champs et manière de trouver le paramètre concerné. Tous les paramètres se trouvent sur la page de **configuration de champ** : **Paramètres → Traitement des documents → Types de documents**, puis **Champs** sur la carte du type de document.

| Symptôme | À vérifier |
| --- | --- |
| Un champ reste vide après l’extraction | Dans la ligne du champ, vérifiez **Utiliser l’IA**. **Non** signifie que l’extraction par IA ne renseigne pas le champ ; **Par défaut** conserve le comportement intégré du champ. |
| Un document ne peut pas être validé et un champ est marqué comme obligatoire | Le champ est **Obligatoire** et n’a pas de valeur. Renseignez le champ, ou désactivez **Obligatoire** pour le type de document si la valeur n’est pas toujours présente. |
| Un champ affiche « requiert une validation » | La **Validation forcée** est activée pour le champ. Un utilisateur doit confirmer la valeur dans l’écran de validation. Ne la désactivez que si la valeur n’a pas besoin d’un contrôle manuel. |
| Un champ affiche un message de faible confiance ou de faible score de correspondance | La confiance de reconnaissance est inférieure au seuil **OCR**, ou la correspondance est inférieure au seuil **Score de correspondance** du champ (ou des curseurs par défaut du haut). Vérifiez la valeur ; ne baissez le seuil que si les avertissements ne sont pas utiles. |
| Un champ ne peut pas être modifié | **Lecture seule** est activé pour le champ. |
| Un champ n’est pas affiché | **Masqué** est activé pour le champ. Activer Masqué désactive aussi Obligatoire et Validation forcée. |
| Une modification n’a aucun effet | **Enregistrer les paramètres** n’a pas été cliqué, ou vous avez modifié un autre type de document. Les paramètres sont enregistrés par type de document. |
| De nombreux champs ont changé d’un coup | La case à cocher d’un en-tête de colonne active ou désactive cette colonne pour tous les champs du type de document. Vérifiez les lignes avant d’enregistrer, ou notez que **Restaurer les valeurs par défaut** réinitialise immédiatement tous les paramètres de champs du type de document, sans confirmation. Les curseurs OCR et Score de correspondance écrasent la valeur de chaque ligne. |

Pour la signification de chaque colonne, voir [Champs](README.md) et [Paramétrage de la validation et du score de correspondance](setting-validation-and-match-score.md).
