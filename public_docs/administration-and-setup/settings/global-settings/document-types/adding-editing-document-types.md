# Ajouter/Modifier des Types de Documents

Les administrateurs peuvent créer un type de document personnalisé ou modifier les paramètres d'un type existant. Ouvrez **Paramètres → Traitement des documents → Types de Documents** (groupe **Traitement des documents** de la barre latérale). La page sépare les **Types de documents par défaut** intégrés des **Types de documents personnalisés**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-fr.png" alt="La page Types de documents : la section Types de documents par défaut avec la carte Facture, qui affiche les interrupteurs Activer et Extraction, l'engrenage Plus de paramètres et les liens Plans, Champs, Tables, Règles de validation, Règles de transformation, Scénarios, Formation du modèle, E-Doc, Sous-types de documents et Journaux ; les autres cartes affichent moins de liens."><figcaption><p>Ouvrez le paramètre à modifier depuis la carte d'un type de document. La carte Facture propose le plus de liens, car les règles de validation et de transformation sont activées pour elle.</p></figcaption></figure>

## Créer un type de document personnalisé

1. Faites défiler jusqu'à **Types de documents personnalisés** et sélectionnez **+ Nouveau**. Les types par défaut fournis par DocBits ne peuvent pas être supprimés ; créez un type personnalisé pour une nouvelle catégorie.
2. Dans **Créer**, saisissez un **Nom** clair. Sélectionnez **Tableau disponible** si ce type de document nécessite des tables de lignes. Choisissez **Auto** pour l'entraînement du modèle avec des documents exemples ou **Expression régulière** pour une reconnaissance basée sur des motifs. La **Description** et le choix entre **Auto** et **Expression régulière** ne servent qu’à guider les étapes de l’assistant ; la description n’est pas enregistrée avec le type de document.
3. Sélectionnez **Suivant** pour créer le type de document et poursuivre la configuration. **Suivant enregistre le nouveau type dès ce moment** ; il ne s'agit pas d'un simple aperçu. Évitez de saisir un nom de test dans une organisation de production.
4. Pour **Auto**, téléversez au moins **10 documents exemples** avant de continuer. Pour **Expression régulière**, créez au moins **deux motifs**. Ces exigences proviennent du flux de création actuel. Voir [Formation de Modèle](model-training/README.md) pour les détails de l'entraînement.
5. Sous **Champs et groupes**, créez les groupes dont vous avez besoin (onglet **Groupes**) et au moins un champ (onglet **Champs**). Si **Tableau disponible** a été sélectionné, continuez vers l’étape des tableaux (onglets **Tables** et **Colonnes**) et configurez la table. Sélectionnez **Terminer** lorsque la configuration requise est terminée.
6. Activez **Activer** sur la carte du nouveau type. **Un nouveau type de document est inactif par défaut** ; il ne traite aucun document tant que vous ne l’avez pas activé. Si vous quittez l’assistant avant **Terminer**, le type déjà enregistré reste dans la liste dans un état incomplet et inactif.

### Règles de nommage

* Le nom est obligatoire et peut contenir des lettres, des chiffres, des espaces, des traits d’union et des traits de soulignement.
* DocBits convertit les espaces en traits de soulignement et le nom en majuscules ; le **Titre** reste tel que vous l’avez saisi.
* Le nom doit être unique et ne doit correspondre ni à un type de document par défaut (par exemple Confirmation de commande) ni à l’un de vos propres types.
* Le nom ne peut pas être modifié après la création. Pour utiliser un autre nom, créez un nouveau type.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-fr.png" alt="Section Types de documents personnalisés avec le bouton Nouveau"><figcaption><p>Le bouton Nouveau démarre l'assistant de création d'un type de document personnalisé.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-fr.png" alt="Page Créer un nouveau type de document avec les étapes Créer, Télécharger et Champs et groupes, les champs Nom et Description, la case Tableau disponible, les boutons Auto et Expression régulière et Suivant"><figcaption><p>La première étape de l’assistant. Choisissez Auto ou Expression régulière, puis sélectionnez Suivant, ce qui enregistre le nouveau type.</p></figcaption></figure>

## Modifier un type de document existant

Trouvez la carte du type sous **Types de documents par défaut** ou **Types de documents personnalisés**. Les commandes de chaque carte ont des rôles différents :

| Commande | Ce qu'elle fait |
| --- | --- |
| **Activer** | Active ou désactive le traitement de ce type de document. Vérifiez l'état actuel avant de le modifier. |
| **Extraction** | Bascule entre les modes d'extraction **Flex** et **Fix** ; elle n'active ni ne désactive le type de document. Survolez le commutateur pour voir le mode actuel. Il ne peut être modifié que pour les types de documents personnalisés ; pour les types par défaut, DocBits rejette la modification avec un message d’erreur. |
| **Paramètres** (engrenage) | Ouvre **Plus de paramètres** pour ce type de document. |
| **Plans** | Ouvre la mise en page de validation. Voir [Navigation dans le Gestionnaire de Mise en Page](layout-manager/navigating-the-layout-manager.md). |
| **Champs** | Ouvre la configuration des champs. Voir [Ajout et Édition de Champs](fields/adding-and-editing-fields.md). |
| **Tables** | Ouvre les colonnes de table de ce type de document. |
| **Règles de validation** | Ouvre les [règles de validation personnalisées](custom-validation-rules.md) de ce type de document. Affiché lorsque le gestionnaire de règles est disponible. |
| **Règles de transformation** | Ouvre les [règles de transformation](transformation-rules/) de ce type de document. Affiché lorsque le gestionnaire de règles est disponible. |
| **Scénarios** | Ouvre les scripts de traitement lorsque cette fonctionnalité est disponible. |
| **Formation du modèle** | Ouvre les données d'entraînement et les options du modèle. |
| **E-Doc** | Ouvre les paramètres des documents électroniques lorsqu'ils sont disponibles. Voir [Paramètres e-docs](edi/README.md). |
| **Sous-types de documents** | Ouvre les paramètres des sous-types ; voir [Sous-Types de Document](document-sub-types.md). |
| **Journaux** | Ouvre les [journaux d’exécution des règles](rule-execution-logs.md) de ce type de document, une ligne par règle évaluée. Affiché lorsque Gérer les mises en page, les règles de validation personnalisées ou les règles de transformation sont activés. |

**Plans**, **Champs**, **Tables**, **Formation du modèle** et **Sous-types de documents** sont toujours affichés ; les autres liens dépendent des fonctionnalités activées de l'organisation. Ouvrez la section concernée, effectuez la modification prévue à cet endroit, puis vérifiez un document exemple dans la vue de validation avant d'utiliser le type mis à jour dans le traitement régulier.

## Supprimer un type de document personnalisé

Les types personnalisés affichent une icône de corbeille sur leur carte ; les types par défaut n’en ont pas. Après confirmation de **Êtes-vous sûr ?** avec **Supprimer**, le type est supprimé avec ses groupes de champs, champs, règles de validation de champ, tableaux et colonnes de tableau. Les documents existants ne sont pas modifiés et il n’y a pas d’annulation dans l’interface. Voir [Types de documents](README.md#supprimer-un-type-de-document-personnalise).
