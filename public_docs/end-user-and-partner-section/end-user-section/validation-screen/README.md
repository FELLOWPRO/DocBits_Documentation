# Écran de validation

[Vidéothèque](../../../video-library.md) · Utilisateurs · 1:42 · [Chapitres et sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/fr.html) · [Transcription](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/fr.txt)

Comparez le texte OCR à l’original, puis identifiez la règle concernée.

[Votre première facture en 15 minutes](../../../practice/first-invoice.md) · [Contrôle des champs d'en-tête : d'où viennent les données](header-field-check.md) · [Journaux d'exécution des règles](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Corriger et enregistrer une facture en tant que vérificatrice

Comparez la facture originale avec les champs et les trois lignes, corrigez le numéro de facture, enregistrez puis rechargez pour vérifier la valeur conservée. La vidéo utilise une facture électronique synthétique et un compte de vérification ordinaire. Cet enregistrement est distinct de l’apprentissage de l’extraction, de l’approbation et de l’exportation.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/fr.mp4" %}

[Voir avec les sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/fr.html)

## Vérifier une facture et terminer son traitement

Suivez une facture du tableau de bord à sa transmission : comparez le fournisseur, les dates, le numéro, les montants et la devise avec l’original et consultez un avertissement de champ obligatoire. Sélectionnez le numéro directement dans le document, confirmez son association et conservez la règle d’extraction avec **Règles de sauvegarde**. La facture vérifiée est ensuite transmise pour approbation dans cet exemple. Les actions disponibles dépendent de vos droits et de votre processus.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/fr.mp4" %}

## Ouvrir et utiliser l’écran de validation

Ouvrez un document depuis le tableau de bord. Dans la **Validation des champs**, comparez les champs modifiables avec le document original affiché à côté. Le type de document et la mise en page configurée déterminent les champs, tableaux et boutons disponibles. Déplacez la séparation pour agrandir l’une des deux zones.

Utilisez les commandes de page pour un document de plusieurs pages et le zoom pour lire les petits caractères. Les flèches en bas permettent de passer d’un document à l’autre ; elles sont distinctes des commandes de page.

### Origine du document

Vérifiez l’**Origine du document** avant les dates et les montants. Elle détermine l’interprétation des formats de date et de nombre ; elle ne traduit pas le document et ne change pas la langue de l’interface. Choisissez l’origine correspondant au document et comparez les valeurs affichées avec l’original.

Un changement d’origine ouvre une boîte de dialogue de confirmation. Si vous continuez, le traitement du document redémarre. Vérifiez les nouvelles valeurs extraites une fois le traitement terminé.

## Corriger un champ et apprendre sa zone source à DocBits

Si le numéro de facture est mal lu :

1. Sélectionnez le champ **Numéro de la facture**.
2. Double-cliquez sur le numéro complet dans l’original ou sélectionnez la zone qui le contient.
3. Vérifiez le champ proposé et confirmez l’association avec la coche si nécessaire.
4. Contrôlez la valeur et la zone source surlignée. Recommencez la sélection si le numéro est incomplet ou associé au mauvais champ.
5. Enregistrez le document. Pour conserver l’apprentissage d’extraction, utilisez aussi **Règles de sauvegarde** et confirmez la boîte de dialogue.

<figure><img src="../../../.gitbook/assets/validation-source-selection-fr-2026.png" alt="Le numéro sélectionné sur l’original et son association au champ. Confirmez cette association avant d’enregistrer la règle."><figcaption><p>Le numéro sélectionné sur l’original et son association au champ. Confirmez cette association avant d’enregistrer la règle.</p></figcaption></figure>

{% hint style="info" %}
Saisir une nouvelle valeur corrige ce document, mais ne crée pas l’association à la zone source nécessaire à cet apprentissage. Sélectionnez la valeur dans l’original, confirmez l’association et enregistrez la règle pour la réutiliser sur les documents que DocBits associe à la même mise en page. Ils proviennent généralement du même fournisseur. Cet apprentissage à partir de l’image n’est pas disponible pour les documents lus directement comme données de facture électronique.
{% endhint %}

### Les boutons de la fenêtre contextuelle des valeurs de champ

Sélectionner une zone sur le document ouvre une petite fenêtre contextuelle avec des boutons ronds au-dessus de la sélection. Survolez un bouton pour lire ce qu’il fait : supprimer la valeur extraite, l’effacer ou confirmer l’association. L’infobulle apparaît après un court délai et reprend le libellé du nom accessible du bouton.

## Enregistrer, conserver les règles et poursuivre

| Action | Effet |
| --- | --- |
| **Enregistrer** — disquette au-dessus des champs | Enregistre les modifications du document actuel, sans l’approuver ni l’exporter à elle seule. |
| **Règles de sauvegarde** | Conserve les règles d’extraction à partir du document et de ses associations aux zones sources. C’est distinct de l’enregistrement des valeurs. |
| **Exporter**, approbation ou autre action configurée | Transmet le document à l’étape configurée suivante après les contrôles applicables. L’action et le statut obtenu dépendent du processus et de vos droits. |

Dans la vidéo, la facture vérifiée est soumise pour approbation. Un bouton **Exporter** ne garantit pas que la facture est déjà arrivée dans l’ERP cible. Vérifiez son nouveau statut dans le tableau de bord et les éventuelles erreurs de traitement.

## Champs obligatoires et messages de contrôle

Une bordure rouge ou une icône d’avertissement attire l’attention sur un champ. Lisez son message : une valeur obligatoire manque-t-elle, faut-il vérifier l’extraction ou un contrôle configuré a-t-il échoué ? La présence d’une valeur ne suffit pas à prouver sa validité.

Comparez fournisseur, numéro, dates, montants et devise avec l’original. Pour les totaux, vérifiez les champs d’en-tête concernés et les lignes éventuelles. Corrigez la cause indiquée avant de poursuivre.

Certains messages proviennent d’une règle **Avertissement**. Ils ne disparaissent pas d’eux-mêmes : sélectionnez **Reconnaître** sous le champ pour confirmer la valeur, et le message est remplacé par la note **Compris. La modification de la valeur demande à nouveau confirmation.** Si vous modifiez la valeur par la suite, l’avertissement réapparaît et vous devez le confirmer de nouveau. Un champ qui affiche une erreur bloquante doit être corrigé à la place : aucun bouton ne s’y trouve.

Si seuls des avertissements bloquent un enregistrement ou un export, l’écran affiche le texte d’avertissement du champ dans un encart orange avec le bouton **Reconnaître**, et fait défiler jusqu’à ce champ. Le même bouton confirme tous les champs signalés en une seule fois, comme le lien sous un champ. Une véritable erreur produit toujours le message rouge **Un ou plusieurs champs nécessitent une validation.**

Les contrôles dépendent du type de document et de la configuration de l’organisation ; voir [Contrôles automatiques](automatic-checks-on-the-validation-screen.md).

## Utiliser l’assistant

Le bouton **Assistant** au-dessus des champs indique les problèmes de validation ouverts. Ouvrez-le et utilisez **Aller au champ** pour examiner le champ concerné. Les questions et suggestions IA dépendent de l’activation pour votre organisation et de vos droits. Si elles sont indisponibles, lisez le message du panneau. Les suggestions modifient le formulaire : vérifiez-les puis enregistrez le document pour conserver les changements.

## Sélectionner des données de référence

Les champs disposant d’une recherche configurée peuvent consulter les fournisseurs, commandes ou autres données de référence. Ouvrez la recherche du champ, filtrez les résultats et sélectionnez le bon enregistrement. Plusieurs champs liés peuvent être renseignés : contrôlez-les également. Ces valeurs proviennent du référentiel et peuvent différer du libellé imprimé. Voir [Données floues](fuzzy-data.md).

### Champs en lecture seule

Un champ en lecture seule ne propose pas la commande de recherche. La lecture seule peut provenir d'un document verrouillé, de vos droits sur les champs ou de la configuration du champ elle-même. Un tel champ conserve la valeur qu'une règle ou la mise en page y écrit ; contrôlez cette valeur au lieu de la rechercher à nouveau.

## Lignes de facture sur l’écran de validation : vérifier le tableau extrait <a id="review-line-items"></a>

Le tableau de l’écran de validation affiche les lignes de facture que DocBits a lues dans le document. Comparez lignes, descriptions, quantités, prix et montants avec l’original.

<figure><img src="../../../.gitbook/assets/ai-table-overview-fr.png" alt="Zone du tableau avec les onglets TABLEAU EXTRAIT IA et TABLEAU EXTRAIT et quatre lignes"><figcaption><p>La zone du tableau : les onglets en haut, puis les en-têtes de colonne et une ligne par poste.</p></figcaption></figure>

### Onglets au-dessus du tableau

* **TABLEAU EXTRAIT IA :** le tableau que l’IA a lu. Cet onglet s’ouvre en premier lorsque le document possède un tableau IA. S’il est grisé avec l’info-bulle *IA de Table Désactivée : Une table personnalisée est en cours d'utilisation.*, ce document n’a pas de tableau IA : soit des règles enregistrées ont produit le tableau, soit l’IA n’en a renvoyé aucun.
* **TABLEAU EXTRAIT :** le tableau classique issu des règles de tableau entraînées.
* **Numéro de commande :** les lignes d’une commande, si la mise en page comprend le tableau des commandes.

Les onglets affichés dépendent des méthodes d’extraction activées et de la mise en page. Un onglet vide ou absent n’explique pas à lui seul un problème d’extraction ; voir [Quel chemin d’extraction a été utilisé ?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Corriger le tableau avec la barre d’outils

Cliquez sur une cellule pour modifier sa valeur. Dans le tableau IA, le **x** au début d’une ligne supprime la ligne. Les icônes du tableau se trouvent dans la barre en bas de l’écran ; survolez une icône pour lire son nom.

| Icône (info-bulle) | Utilité | Disponible |
| --- | --- | --- |
| **Aller à la vue d'extraction de tableau** | Ouvrir l’apprentissage de tableau pour ce document. | Toujours |
| **Ajouter des colonnes mappées vides** | Ajouter des colonnes configurées que l’IA n’a pas remplies, pour saisir les valeurs. | Tableau IA |
| **Afficher les colonnes non mappées** / **Masquer les colonnes non mappées** | Afficher ou masquer les colonnes non associées à une colonne configurée. | Tout tableau |
| **Blocage de l'extraction de table pour ce fournisseur** | Désactiver l’extraction de tableau pour la mise en page de ce document. Son tableau est aussi vidé. | Toujours |
| **Supprimer le tableau** | Vider le tableau dans l’éditeur. | Tableau IA |
| **Ajouter une nouvelle colonne de tableau** | Ajouter une colonne personnalisée. | Tableau IA, administrateurs uniquement |
| **Ajouter une nouvelle ligne de tableau** | Ajouter une ligne vide. | Tableau IA |
| **Ignorer la validation du tableau** | Ignorer les contrôles du tableau pour ce document. | Toujours |
| **Restaurer colonne du tableau** | Rétablir les colonnes supprimées. | Tableau IA |

Si l’extraction de tableau est désactivée pour la mise en page, la barre affiche *L'extraction de table est désactivée* et l’icône **Débloquer le fournisseur** à la place de ces icônes.

Ces modifications concernent le document actuel ; enregistrez-le pour les conserver. L’apprentissage de tableau réutilisable, les tags IA et l’apprentissage des champs d’en-tête sont des opérations distinctes. Voir [Colonnes et corrections](../ai-table/columns-and-corrections.md), [Tags des tableaux IA](../ai-table/ai-table-tags.md) et [Apprentissage des tableaux](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Pour que l’IA relise le tableau, voir [Réextraire le tableau AI](../ai-table/README.md#re-extract-the-ai-table).

### Symboles du tableau

* **Point d’exclamation rouge dans une cellule ou au début d’une ligne :** une valeur ou la ligne échoue à un contrôle. Survolez-le pour lire le message.
* **Coche verte ou triangle d’avertissement dans une cellule :** la recherche a trouvé ou non un enregistrement correspondant dans les données de référence.
* **Petit symbole à côté d’un nom de colonne dans le tableau IA :** indique comment l’IA a associé la colonne. Vous ne le voyez que si vous avez accès aux analyses.
* **Formation appliquée** ou **Aucune formation appliquée** sous le tableau IA : indique si la dernière exécution a utilisé un apprentissage enregistré.

### Ce qui bloque l’approbation

Le tableau retient le document dans les cas suivants :

* Une colonne obligatoire est vide dans une ligne, ou une cellule à confirmer ne l’a pas été.
* Une date, un nombre ou un montant ne peut pas être interprété comme tel.
* Le total de ligne ne correspond pas à la quantité, au prix unitaire, aux frais et à la remise.
* Une colonne remplie n’est pas associée alors que les colonnes non associées sont affichées. Associez la colonne ou masquez les colonnes non associées.

Si la somme des totaux de ligne diffère du montant net de l’en-tête, un avertissement peut retenir le document jusqu’à ce que vous sélectionniez **Reconnaître**.

**Ignorer la validation du tableau** permet à ce seul document de passer sans les contrôles du tableau. Un administrateur peut faire de même pour tout un type de document avec **Ignorer la validation du tableau** dans les paramètres du type de document. Des messages peuvent encore apparaître dans les lignes et les contrôles d’en-tête restent actifs. Les messages et leur résolution sont décrits dans [Dépannage de l’extraction de tableaux](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Avant d’appliquer une nouvelle extraction IA, lisez la confirmation : les associations existantes aux commandes peuvent être supprimées et devront être recréées.

## Affichage et collaboration

Survolez une icône pour lire son libellé. Certains outils dépendent des modules, du type de document ou des droits.

| Outil | Utilisation |
| --- | --- |
| **Loupe** et zoom | Examiner les petits détails de l’original. |
| **Ouvrir l'image dans une nouvelle fenêtre** | Afficher la même image dans une fenêtre séparée, par exemple sur un second écran. L’interface indique qu’il s’agit d’une fonction Chrome. |
| **Raccourcis clavier** | Ouvrir l’aide ; voir [Raccourcis clavier](keyboard-shortcuts.md). |
| **Tâches** | Créer et suivre le travail interne attribué à une personne ou à un groupe. |
| **Flux d'activité** | Consulter les activités enregistrées sur le document. |
| **Historique de l'approbation** | Consulter approbations et rejets lorsque la fonction est activée. |
| **Mode d'annotation** | Ajouter des notes sur le document si les annotations sont activées. |
| **Merge / add pages** | Regrouper des documents ou ajouter des pages manquantes avec la boîte de dialogue disponible. Vérifier les pages sélectionnées avant de confirmer. |
| **Vue OCR** | Consulter le texte déjà reconnu. Son ouverture ne lance pas de nouvelle extraction OCR. Elle n’est pas disponible pour certains documents électroniques. |
| **Créer un ticket** | Préparer une demande d’assistance avec le contexte du document et une description du problème. Les tâches internes sont traitées séparément. |
| **Journaux de script de document** | Lire les messages des scripts du document lorsque le module est activé. Il s’agit d’un affichage des journaux, pas d’un éditeur de scripts. |

## Autres options et réglages administrateur

Pour les factures, **Plus d'options → Flux de documents** ouvre le parcours de traitement. Selon vos droits et la configuration, le menu peut aussi proposer le fractionnement, l’accès au modèle de mise en page et les paramètres d’extraction pour la mise en page de ce document.

**Utiliser l'E-Texte s'il est disponible**, **Utiliser l'extraction structurée (IA)** et **Modèle d'IA** sont des paramètres d’extraction pour la mise en page que DocBits a reconnue dans ce document, et non de simples corrections de champ. Seuls les administrateurs autorisés peuvent les modifier. Respectez la confirmation de redémarrage lorsqu’un nouveau traitement est nécessaire. Un modèle de mise en page configure le formulaire de validation ; il ne modifie pas la présentation imprimée de la facture. Voir [Modèle IA par fournisseur](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Si vous ne pouvez pas modifier ou poursuivre

Lisez la raison affichée : document verrouillé, en lecture seule, dans un autre statut ou accès limité par votre rôle. Corrigez les messages de contrôle et contactez la personne responsable ou l’administrateur pour les droits et réglages. Si l’erreur persiste, consultez le [Dépannage](troubleshooting/README.md) ou préparez un ticket avec le document et le message exact.

Pour l’organisation des pages, voir [Diviser un PDF et organiser ses pages](../dashboard/manual-pdf-splitting.md).
