# Journal d’activité

Activity Logging offre une vue en temps réel des événements système de tous les services DocBits. Utilisez-le pour surveiller l'activité de traitement, diagnostiquer les erreurs et auditer le comportement du système. Questions typiques auxquelles il répond : pourquoi un document n'a-t-il pas pu être importé ou exporté ? Quel service a signalé une erreur, et quand ?

Ouvrez-le depuis **Paramètres → Système et administration → Journal d'activité**. La page est disponible pour les administrateurs.

## Pages associées

| Page | Ce qu'elle montre |
|------|---------------|
| [Analytics](analytics.md) | Graphiques et indicateurs sur le système, accessibles depuis la bannière de cette page. |
| [Audit des accès](access-audit.md) | Qui a accédé à quoi et quand. |
| [Gestion des tâches](task-management.md) | Tâches de fond planifiées et leurs heures d'exécution. |
| [Synchronisation des données](data-synchronization.md) | Date de la dernière synchronisation des données de référence. |
| [Paramètres de Fulltext Search](fulltext-search-settings.md) | Ce que DocBits indexe pour la recherche. |

## Bannière d’analyse

En haut de la page, une bannière renvoie vers l'**Tableau de bord analytique** pour les graphiques, les indicateurs et la surveillance en temps réel.

## Filtres

| Filtre | Description |
|--------|-------------|
| **Période** | Sélectionnez une période (par exemple Today, Last 7 Days, Last 30 Days). |
| **Gravité** | Activez ou désactivez les niveaux de gravité à inclure ou à exclure : **Déboguer**, **Info**, **Avertissement**, **Erreur**. Chaque pastille indique le nombre actuel. |
| **Service** | Filtrez les journaux par service (par exemple api, auth, api-service). |
| **Search logs** | Recherche en texte libre dans les messages de journal. |

## Tableau des journaux

<figure><img src="../../../.gitbook/assets/dbdc-815-activity-logs-service-fr-20261031.png" alt="Vue réelle du journal d’activité en français : la colonne « Service » identifie le service à l’origine du journal et correspond au filtre Service. Les entrées et les métadonnées d’exportation sont hors cadre."><figcaption><p>Vue réelle du journal d’activité en français : la colonne « Service » identifie le service à l’origine du journal et correspond au filtre Service. Les entrées et les métadonnées d’exportation sont hors cadre.</p></figcaption></figure>

| Colonne | Description |
|--------|-------------|
| **Horodatage** | Date et heure de l'événement. Triable. |
| **Gravité** | Badge de couleur : Info (bleu), Warning (jaune), Error (rouge), Debug (gris). |
| **Service** | Le service ou le module qui a généré le journal (par exemple api, auth, api-service). |
| **Message** | Le message de journal complet avec les détails de l'événement. |

Les résultats sont paginés — utilisez les commandes en bas de page pour naviguer entre les pages.

## Détails du journal

Sélectionnez une ligne de journal pour ouvrir sa vue détaillée. Le résumé affiche la gravité, l'horodatage, le service et l'ID du journal, avec le message de l'événement juste en dessous.

La section **Détails du journal** contient l'événement complet au format JSON. Selon l'événement, elle peut inclure des métadonnées telles que la source, l'environnement, l'utilisateur, la ressource, l'action et les informations réseau ou client. Les champs sans valeur peuvent apparaître sous la forme `null`.

Sélectionnez l'icône de copie en bas à droite de **Détails du journal** pour copier l'enregistrement JSON complet dans le presse-papiers. Utilisez la flèche de retour à côté de **Journal d’activité** pour revenir à la liste.

## Actions du pied de page

| Action | Description |
|--------|-------------|
| **Auto-refresh** | Activez cette option pour actualiser automatiquement l'affichage des journaux à intervalles réguliers. |
| **Refresh Now** | Actualise manuellement les données des journaux. |
| **Export JSON** | Exporte les journaux actuellement filtrés sous forme de fichier JSON. Définissez d'abord les filtres pour n'exporter que ce dont vous avez besoin. |
| **Download Logs** | Télécharge l'ensemble des données de journal, quels que soient les filtres. |
