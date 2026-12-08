# Listes de valeurs

## Vue d'ensemble

Une liste de valeurs fournit des choix prédéfinis pour un champ, par exemple des types de facture ou des devises. Chaque entrée possède une **Valeur** stockée et peut avoir des **Synonymes** et des **Étiquettes** traduites. Utilisez les listes lors de la configuration des listes déroulantes dans les [Champs](../global-settings/document-types/fields/) et pour la validation des champs.

Les listes et les entrées peuvent être limitées à une sous-organisation. Les traductions déterminent l'étiquette affichée pour une langue ; la valeur sous-jacente reste identique.

Modifiez une liste lorsque vos données de référence changent, par exemple lorsqu'un nouveau type de facture est introduit. Les champs et les règles de validation qui font référence à une liste lisent ses entrées ; vérifiez donc où une liste est utilisée avant de renommer ou de supprimer ses entrées.

## Accès

Ouvrez **Paramètres → Traitement des documents** (groupe **Traitement des documents** de la barre latérale), développez **Consultation des données de base** et sélectionnez **Liste de valeurs**.

Utilisez **Rechercher des listes** dans le panneau de gauche pour trouver une liste, puis sélectionnez son nom. Ses entrées s'affichent à droite. Un nombre à côté du nom de la liste indique le nombre d'entrées chargées. L'icône de dossier avec une étoile identifie une liste définie par le système.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-fr.png" alt="Vue initiale des listes de valeurs avec Rechercher des listes et Nouveau, avant la sélection d'une liste ; les noms des listes configurées sont masqués."><figcaption><p>Trouvez et sélectionnez une liste dans le panneau de gauche pour ouvrir ses entrées. Les noms des listes configurées sont masqués dans cet aperçu.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-fr.png" alt="Invoice Type est sélectionnée dans le panneau de gauche ; la barre d'outils affiche Trier par: Valeur avec A-Z et Z-A, Importer un CSV et Ajouter une ligne au-dessus de la table avec Valeur, Sous-Organisation, Synonymes, Langue et Étiquette"><figcaption><p>La sélection d'une liste ouvre sa table d'entrées. La barre d'outils propose le tri, <strong>Importer un CSV</strong> et <strong>Ajouter une ligne</strong>.</p></figcaption></figure>

### La table des entrées

La barre d'outils au-dessus de la table propose **Trier par: Valeur** avec **A-Z** et **Z-A**, **Importer un CSV** et **Ajouter une ligne**. La table comporte les colonnes **Valeur**, **Sous-organisation**, **Synonymes**, **Langue** et **Étiquette**, ainsi qu'un menu **Actions** par ligne.

- Sélectionnez l'en-tête **Valeur**, **Sous-organisation** ou **Synonymes** pour trier selon cette colonne.
- Faites glisser un en-tête de colonne pour modifier l'ordre des colonnes. L'ordre n'est mémorisé que dans votre navigateur ; il ne change donc pas pour les autres utilisateurs.
- Utilisez la case à cocher d'une ligne, ou la case de l'en-tête pour sélectionner toutes les lignes. Lorsque des lignes sont sélectionnées, un bouton de copie pour la duplication apparaît au-dessus de la table.

## Créer ou supprimer une liste

### Créer une nouvelle liste de valeurs

1. Sélectionnez **Nouveau** au-dessus des noms des listes dans le panneau de gauche.
2. Saisissez un **Nom**. Le nom ne peut contenir que des lettres et des traits de soulignement et doit être unique ; un nom existant est refusé avec le message « Already exists ».
3. Sélectionnez éventuellement des **Sous-organisations** pour limiter le périmètre de la liste. Laissez le champ vide si la liste doit être disponible pour toute l'organisation.
4. Sélectionnez **Enregistrer** pour la créer. Fermez la boîte de dialogue avec **X** pour quitter sans créer de liste.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-fr-20261031.png" alt="Boîte de dialogue vide Créer une nouvelle liste avec Nom, Sous-organisations, le bouton de fermeture et Enregistrer."><figcaption><p>Nouveau ouvre cette boîte de dialogue. Le nom identifie la liste ; les sous-organisations limitent son périmètre. Enregistrer crée la liste.</p></figcaption></figure>

### Supprimer une liste

Pour une liste créée par votre organisation, ouvrez le menu à trois points à côté de son nom et sélectionnez **Supprimer**. Une boîte de dialogue de confirmation demande s'il faut la supprimer. Ne confirmez que pour la liste prévue. Les listes définies par le système n'ont pas de menu de suppression.

## Ajouter, modifier ou supprimer des valeurs d'une liste existante

### Ajouter des valeurs manuellement

1. Sélectionnez la liste dans le panneau de gauche.
2. Sélectionnez **Ajouter une ligne** au-dessus de sa table. Le formulaire **Créer des valeurs** s'ouvre sous la table.
3. Saisissez la **Valeur** stockée et, si nécessaire, sa **Sous-organisation**.
4. Ajoutez éventuellement des **Synonymes**. Appuyez sur **Entrée** après chacun pour qu'il devienne une pastille.
5. Sous **Traductions**, sélectionnez une **Langue** et saisissez une **Étiquette** non vide. Une nouvelle entrée nécessite au moins une traduction complète.
6. Sélectionnez **Enregistrer** pour stocker l'entrée, ou **Annuler** pour fermer le formulaire sans l'enregistrer.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-fr-20261031.png" alt="Formulaire vide Créer des valeurs ouvert par Ajouter une ligne, avec Valeur, Sous-organisation, Synonymes, Langue, Étiquette, Ajouter une traduction, Annuler et Enregistrer."><figcaption><p>Ajouter une ligne ouvre le formulaire d'entrée sous la table. Saisissez la valeur et au moins une étiquette de langue avant d'enregistrer ; Annuler quitte le formulaire sans stocker d'entrée.</p></figcaption></figure>

### Modifier des valeurs existantes

Sélectionnez une ligne pour ouvrir son formulaire **Edit Value** sous la table, ou utilisez **Éditer** dans le menu **Actions** de la ligne. Modifiez les champs éditables et sélectionnez **Save Changes**. **Annuler** ou le **X** dans l'en-tête du formulaire abandonne la modification non enregistrée. Sélectionner de nouveau la même ligne ferme le formulaire. Les champs protégés restent en lecture seule ; la valeur stockée peut également être verrouillée dès que des traductions existent.

Le menu de la ligne propose aussi **Duplicata**. Pour dupliquer plusieurs entrées, cochez leurs cases et utilisez le bouton de copie au-dessus de la table. La duplication crée des entrées supplémentaires.

### Supprimer des valeurs

Pour une entrée créée par votre organisation, le menu **Actions** de la ligne contient **Supprimer**. **Supprimer** retire l'entrée immédiatement. Il n'y a ni boîte de dialogue de confirmation ni possibilité d'annuler ; ne l'utilisez donc que pour une entrée que vous voulez vraiment retirer. (La suppression d'une liste entière, en revanche, demande une confirmation.) Les entrées définies par le système ne proposent pas cette action.

## Importer des valeurs depuis un CSV

Utilisez **Import CSV** pour ajouter ou mettre à jour en une seule fois de nombreuses entrées de la liste sélectionnée, au lieu de les saisir une à une avec **Ajouter une ligne**. Utilisez-le pour le chargement initial d'une grande liste de données de référence ou pour des mises à jour régulières en masse depuis un autre système.

1. Sélectionnez la liste dans le panneau de gauche, puis **Importer un CSV** dans la barre d'outils. La boîte de dialogue **Importer des valeurs depuis un CSV** s'ouvre pour cette liste.

<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207-fr.png" alt="Boîte de dialogue Importer des valeurs depuis un CSV avec les liens CSV d'exemple, Fichier, Délimiteur, Sous-organisation et Langue de la colonne label, Fermer et Importer un CSV"><figcaption><p>La boîte de dialogue <strong>Importer des valeurs depuis un CSV</strong> pour la liste sélectionnée. Aucun fichier n'est choisi : <strong>Importer un CSV</strong> reste donc désactivé.</p></figcaption></figure>

2. Si vous avez besoin d'un modèle, téléchargez **CSV d'exemple : une langue** ou **CSV d'exemple : plusieurs langues** dans la boîte de dialogue.
3. Choisissez le **Fichier** (un fichier `.csv`).
4. Définissez le **Délimiteur**. La valeur par défaut est `;` ; `,` est également disponible. Choisissez celui que votre fichier utilise réellement, sinon l'en-tête n'est pas reconnu.
5. Sélectionnez éventuellement une **Sous-organisation** (affichée uniquement si votre organisation possède des sous-organisations) pour y affecter les entrées importées.
6. Pour un ancien fichier monolingue avec une colonne `label`, définissez **Langue de la colonne label**. La valeur par défaut est l'anglais ; ce n'est pas nécessaire pour les fichiers comportant une colonne par langue.
7. Sélectionnez **Importer un CSV**. Le bouton reste désactivé tant qu'aucun fichier n'est choisi. **Fermer** quitte la boîte de dialogue sans importer.

**Format du fichier**

- La première ligne nomme les colonnes. Les noms ne sont pas sensibles à la casse et l'ordre n'a pas d'importance.
- `value` est obligatoire. Ajoutez au moins une colonne de langue avec les codes de langue `en-us`, `de`, `fr`, `es-es`, `it`, `nl` ou `zh`. Une colonne `synonyms` est facultative.
- Seules les cellules renseignées sont écrites. Une cellule vide, ou une colonne de langue absente du fichier, laisse inchangée l'étiquette existante dans cette langue ; un fichier monolingue ne supprime donc jamais les étiquettes des autres langues.
- Les entrées qui existent déjà dans la liste sont mises à jour au lieu d'être dupliquées ; la même valeur ne doit pas apparaître deux fois dans un même fichier.
- Une valeur peut comporter au plus 100 caractères et une étiquette au plus 255 caractères.

Après l'importation, la boîte de dialogue indique combien de valeurs et d'étiquettes ont été créées et mises à jour. Si le fichier est rejeté, la boîte de dialogue liste les lignes concernées avec le motif, par exemple une colonne `value` manquante, une colonne de langue non prise en charge ou une valeur en double, et rien du fichier n'est stocké. Corrigez les lignes et importez de nouveau.

## Ajouter des traductions à vos valeurs

Dans le formulaire de l'entrée, choisissez la **Langue** et saisissez son **Étiquette**. Les langues disponibles sont l'anglais, l'allemand, le français, l'espagnol, l'italien, le néerlandais et le chinois. Sélectionnez **Ajouter une traduction** pour ajouter une autre langue et son étiquette. Complétez ou retirez les lignes de traduction supplémentaires vides avant d'enregistrer. Lorsqu'une ligne de traduction peut être retirée, sa corbeille retire cette traduction du formulaire ; enregistrez le formulaire pour stocker la modification.

## Listes et lignes définies par le système

Les listes système sont signalées par une icône de dossier avec une étoile et ne peuvent pas être supprimées. Elles peuvent contenir des entrées supplémentaires créées par votre organisation.

Les entrées définies par le système et les traductions héritées comportent des champs protégés. Utilisez les commandes éditables pour les entrées et traductions propres à votre organisation. L'absence de l'action Supprimer identifie une entrée protégée ; une liste système peut contenir à la fois des entrées protégées et des entrées créées par l'organisation.

## Tutoriel vidéo : données de base et listes de valeurs

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/fr.mp4" %}
Sources de données de base, listes de valeurs et paramètres des données de base dans DocBits
{% endembed %}

La vidéo présente les sources de données de base, les listes de valeurs et les paramètres des données de base d'un type de document.
