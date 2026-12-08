# Activation et gestion des scripts

Les administrateurs utilisent les **scripts** pour gérer les règles de traitement d'un type de document. Ce guide montre où trouver les scripts, comment les activer ou les désactiver et comment modifier un script publié en toute sécurité.

## Trouver un script

**Prérequis :** le module **Document Script** doit être activé pour votre organisation (sinon le lien **Scénarios** n'est pas affiché), et l'éditeur exige un compte administrateur. Sans accès, l'éditeur affiche une carte **No access**.

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sur le type de document à gérer, sélectionnez **Scénarios**. La page liste les scripts de ce type de document. Vous pouvez aussi ouvrir la liste depuis l'icône des scripts dans l'écran de validation.
3. Recherchez par nom, type de document, sous-type de document ou déclencheur, ou utilisez **Tous**, **Actif** et **Inactif** (avec compteurs) pour affiner la liste.
4. Ouvrez la fenêtre de **filtre** pour filtrer par **Type de document**, **Événement déclencheur** et une plage de dates **Modifié du / au**. **Appliquer** applique le filtre, **Effacer** le réinitialise.
5. Choisissez l'ordre de tri avec les boutons de tri : **Ordre d'exécution** (par défaut), **A-Z**, **Z-A**, modifié le plus récemment ou le plus anciennement.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-fr.png" alt="La fenêtre de filtre ouverte de la liste des scripts avec Événement déclencheur, Modifié à partir de, Modifié en, Effacer les filtres et Appliquer"><figcaption><p>La fenêtre de filtre : l'événement déclencheur et une plage de dates de modification. Appliquer filtre la liste, Effacer les filtres la réinitialise.</p></figcaption></figure>

Chaque carte affiche le nom du script, son ordre d'exécution sous forme de pastille numérotée, le déclencheur, la version, la personne qui l'a créé et modifié en dernier, et le statut. Un badge **Standard** désigne un script par défaut fourni par DocBits : il est en lecture seule et ne peut pas être supprimé. Le crayon ouvre l'éditeur ; l'icône de copie duplique le script (la boîte de dialogue propose le nom « <nom> (Copy) ») ; l'icône de corbeille supprime le script après confirmation. **Nouveau** ouvre l'éditeur pour un nouveau script. Lorsqu'aucun script n'existe encore, la page affiche **No scripts yet** avec un bouton pour en créer un.

### Travailler sur plusieurs scripts à la fois

Sélectionnez plusieurs cartes pour afficher la barre de sélection. Elle propose **Activer**, **Désactiver**, **Copier** et **Supprimer** pour tous les scripts sélectionnés ; la suppression demande confirmation (« Delete Multiple Scripts? ») et ignore les scripts **Standard**. Un bouton **Exporter** est visible dans la barre, mais l'exportation n'est pas encore disponible.

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-fr.png" alt="Liste des scripts triée par ordre d'exécution ; chaque carte affiche une pastille numérotée avec l'ordre d'exécution à côté du nom du script"><figcaption><p>La pastille numérotée sur chaque carte correspond à l'ordre d'exécution du script.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc655-scripts-list-inactive-fr-20261011.png" alt="Liste des scripts du type de document Facture avec un exemple de documentation inactif et les filtres Tous, Actif, Inactif"><figcaption><p>Vérifiez le statut à droite de la carte du script avant de le modifier.</p></figcaption></figure>

## Définir l'ordre d'exécution

Utilisez **Execution order** pour contrôler l'ordre des scripts qui ont le **même déclencheur** : les nombres les plus petits passent en premier. Les scripts à déclencheurs différents s'exécutent dans l'ordre des étapes de traitement (par exemple **After Extraction** avant **Before Validation**), quel que soit leur numéro. Les scripts avec le déclencheur **All** s'exécutent après les scripts des déclencheurs spécifiques. Le champ reste libellé en anglais dans l'interface française.

1. Ouvrez le script dans l'éditeur.
2. Saisissez un nombre entier à partir de 0 dans le champ **Execution order**. Laissez le champ vide pour conserver 0.
3. Enregistrez le script. Les lettres, les décimales et les nombres négatifs sont refusés par un message d'erreur sur le champ et rien n'est enregistré.

Si vous modifiez l'ordre d'exécution puis activez une version, DocBits enregistre d'abord le script et n'active la version que si cet enregistrement réussit.

## Activer ou désactiver un script

Utilisez l'interrupteur **Actif/Inactif** de la carte du script. La modification est enregistrée immédiatement ; les compteurs de la liste se mettent à jour pour montrer le résultat. Un script inactif reste consultable et modifiable, mais il ne s'exécute pas pendant le traitement des documents.

**Vérifiez le statut après la création d'un script.** Après l'enregistrement d'un nouveau script, regardez l'interrupteur **Actif/Inactif** de sa carte et passez-le à **Inactif** si le script n'est qu'un brouillon ou un exemple de test.

## Modifier un script existant

1. Sélectionnez la carte du script ou son icône crayon. Une version publiée est en lecture seule : vous ne pouvez donc pas la modifier directement.
2. Dans **Historique des versions**, sélectionnez l'icône crayon de la version à modifier. Cela crée un **Brouillon** à partir de cette version.
3. Modifiez le brouillon et sélectionnez l'icône **Enregistrer**. Vérifiez le nom, le type de document, le déclencheur et le code avant d'enregistrer.
4. Testez le script modifié en traitant des documents représentatifs dans un environnement de test (l'éditeur n'a pas de bouton **Test**). Lorsqu'il est prêt, sélectionnez l'icône de validation du brouillon dans **Historique des versions** pour rendre cette version active. DocBits avertit que les modifications non enregistrées sont perdues lorsque vous activez une autre version.
5. Revenez à la liste des scripts et vérifiez l'interrupteur **Actif/Inactif** de la carte. La version marquée **ACTIF** dans l'Historique des versions identifie la version sélectionnée ; l'interrupteur de la carte commande si le script s'exécute.

<figure><img src="../../../../../.gitbook/assets/dbdc655-script-published-version-fr-20261011.png" alt="Version publiée du script affichée en lecture seule avec un message invitant à la cloner en brouillon"><figcaption><p>Une version publiée ne peut pas être modifiée directement. Utilisez le crayon dans l'Historique des versions pour créer un brouillon.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc655-script-editable-draft-fr-20261011.png" alt="Brouillon modifiable dans l'Historique des versions à côté de la version actuellement active du script"><figcaption><p>Enregistrez et vérifiez le brouillon avant de le rendre version active.</p></figcaption></figure>

### Historique des versions

**Show Version History** ouvre la liste de toutes les versions du script. Chaque version affiche son statut (**BROUILLON**, **ACTIF** ou **APPROUVÉ**), l'utilisateur et les actions suivantes ; utilisez **Load more** pour voir les versions plus anciennes.

* **Mark as Active** (icône de validation) : fait de la version la version active.
* **Restore Version** : restaure une version plus ancienne. Elle n'est pas proposée pour la version active ou approuvée.
* **Create Draft** (icône crayon) : crée un brouillon modifiable à partir de la version.
* **Delete Draft** : supprime un brouillon. Elle n'est proposée que pour les brouillons, et seulement tant que le script a plus d'une version.

Lorsque vous rendez une autre version active, DocBits avertit que les modifications non enregistrées sont perdues. **Undo Unsaved Changes** dans la barre d'outils annule vos modifications non enregistrées.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-fr.png" alt="L'éditeur d'un script avec le nom, le type de document, le déclencheur et l'ordre d'exécution, le code et le panneau Historique des versions ouvert avec la version active v2 et la version approuvée v1"><figcaption><p>L'éditeur d'un script publié avec le champ Execution order et le panneau Historique des versions.</p></figcaption></figure>

Pour des exemples de scripts et les fonctions disponibles, voir [Scripting dans DocBits](scripting-in-docbits/README.md).
