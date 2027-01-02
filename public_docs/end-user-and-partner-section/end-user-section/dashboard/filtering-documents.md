# Filtrage des documents

Dans le tableau de bord, combinez une recherche par nom avec des filtres de statut, de responsable, de date d’importation et de type de document. Seuls les documents qui répondent à tous les critères s’affichent.

## Trouver un document par son nom

1. Ouvrez le **Tableau de bord**.
2. Saisissez une partie du nom d'un document dans la barre de recherche au-dessus du tableau et appuyez sur **Entrée**. Le tableau affiche les documents trouvés et le compteur indique leur nombre.
3. Remplacez le terme recherché lorsque vous voulez chercher un autre document. Pour les recherches par champ et la syntaxe de recherche, consultez [Recherche rapide](quick-search.md).

<figure><img src="../../../.gitbook/assets/dbdc167_search-result_fr_20261010.png" alt="Tableau de bord en français montrant une facture de test correspondante après une recherche par nom de document"><figcaption>Une recherche par nom de document restreint la liste des documents de test.</figcaption></figure>

## Filtrer par statut, responsable ou redémarrage requis

<figure><img src="../../../.gitbook/assets/filtres-documents-detail-fr-20270102.png" alt="Filtres du tableau de bord avec les champs Statut et Assigné À et la case Redémarrage Nécessaire"><figcaption><p>Cliquez sur Appliquer pour filtrer le tableau ou sur Effacer les filtres pour réinitialiser ce panneau.</p></figcaption></figure>

1. Cliquez sur l’icône des curseurs à droite de la barre de recherche.
2. Dans **Statut**, choisissez un ou plusieurs statuts de traitement.
3. Dans **Assigné À**, sélectionnez les utilisateurs dont vous souhaitez voir les documents. Si votre organisation a activé les autorisations de groupe, vous pouvez aussi sélectionner les groupes proposés dans cette liste.
4. Cochez **Redémarrage Nécessaire** pour afficher uniquement les documents dont il faut relancer le traitement.
5. Cliquez sur **Appliquer**. Pour annuler les choix effectués dans ce panneau, cliquez sur **Effacer les filtres**. Le texte de recherche et la plage de dates restent inchangés.

<figure><img src="../../../.gitbook/assets/dbdc167_filter-panel_fr_20261010.png" alt="Panneau de filtres du tableau de bord en français avec Statut, Assigné À, Redémarrage Nécessaire, Effacer les filtres et Appliquer"><figcaption>Le panneau de filtres actuel comporte trois critères et deux actions.</figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc167_status-options_fr_20261010.png" alt="Liste déroulante Statut dans le panneau de filtres du tableau de bord en français avec les statuts de traitement sélectionnables"><figcaption>Sélectionnez les statuts de traitement dont vous avez besoin.</figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc167_assignee-options_fr_20261010.png" alt="Liste déroulante Assigné À montrant les utilisateurs synthétiques de l'organisation de test"><figcaption>Sélectionnez un utilisateur dans Assigné À.</figcaption></figure>

Pour une explication de la signification de chaque statut de traitement, consultez [État du document](document-status.md).

## Choisir une plage de dates d'importation

Au-dessus de la barre de recherche, sélectionnez **30D**, **90D**, **180D**, **365D** ou **Tous** pour modifier la plage de dates d'importation. Sélectionnez **Sur mesure**, choisissez **Date De Début** et **Date De Fin**, puis sélectionnez **Appliquer** pour une plage spécifique. Le choix actuel est mis en évidence.

<figure><img src="../../../.gitbook/assets/dbdc167_custom-dates_fr_20261010.png" alt="Plage de dates personnalisée sur le tableau de bord en français avec Date De Début, Date De Fin et Appliquer"><figcaption>Utilisez Sur mesure lorsque les plages de dates prédéfinies ne conviennent pas.</figcaption></figure>

## Utiliser les onglets de types de documents

1. Sélectionnez **+** à côté de **Tous**. Le menu liste les types de documents disponibles pour votre organisation.
2. Sélectionnez un type, par exemple **Facture**, pour ajouter son onglet. Sélectionnez ensuite le nouvel onglet pour filtrer le tableau sur ce type. **Tous** supprime la restriction de type sans supprimer l'onglet.
3. Pour supprimer un onglet de type, sélectionnez son **×**. L'onglet **Tous** ne peut pas être supprimé.

DocBits enregistre vos onglets dans vos paramètres utilisateur. Vous les retrouvez à chaque ouverture du tableau de bord jusqu’à ce que vous les supprimiez.

<figure><img src="../../../.gitbook/assets/dbdc167_document-type-menu_fr_20261010.png" alt="Menu plus du tableau de bord en français montrant Facture comme type de document disponible"><figcaption>Ajoutez un onglet de type de document depuis le menu plus.</figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc167_invoice-tab_fr_20261010.png" alt="Onglet Facture sélectionné comme type de document sur le tableau de bord en français, avec son icône de suppression visible"><figcaption>Choisissez l'onglet pour appliquer le filtre de type ; utilisez × pour supprimer l'onglet.</figcaption></figure>

Si le menu **+** ne contient aucun type, demandez à un administrateur de vérifier quels types de documents sont actifs pour votre organisation. Consultez [Types de documents](../../../administration-and-setup/settings/global-settings/document-types/README.md). Pour enregistrer une combinaison de filtres pour plus tard, consultez [Tableaux de bord personnels](personal-dashboards.md).

**Quel filtre masque le document ?** · [Import et recherche](../../../practice/50-cases.md#set-1)
