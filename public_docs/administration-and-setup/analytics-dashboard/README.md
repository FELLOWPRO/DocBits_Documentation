# Tableau de bord analytique

## Vue d'ensemble

L'Analytics Dashboard montre combien de temps les documents passent à chaque étape, de l'importation à l'exportation. Vous pouvez identifier les goulots d'étranglement, comparer les organisations, les types de documents et les fournisseurs, et comparer vos résultats avec la DocBits Global Average.

Chaque document traverse des étapes distinctes :

**New** (importé) → **Running** (traitement) → **Ready for Validation** (en attente de révision par l'utilisateur) → **Pending Approval** (en attente d'approbation) → **Export** (terminé et exporté)

Du temps s'écoule à chaque étape — l'Analytics Dashboard vous indique exactement **combien**, et **où** concentrer vos améliorations.

### Deux types de goulots d'étranglement

Le tableau de bord vous aide à distinguer :

* **Goulots d'étranglement système** — Combien de temps DocBits est occupé par le traitement automatique (OCR et extraction de texte, classification des documents, extraction de champs, validation automatique). Optimisable via la configuration et les ressources système.
* **Goulots d'étranglement utilisateur** — Temps d'attente pour la validation et l'approbation manuelles (temps d'attente en file, correction manuelle des données, revue et validation, workflows d'approbation). Optimisable via le workflow et l'allocation des ressources.

## Comment l'activer

L'Analytics Dashboard est contrôlé par un paramètre de module. Une fois activé, une entrée **Analytics Dashboard** apparaît dans la barre latérale gauche.

1. Accédez à **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Activez l'option **Analytics Dashboard**.

<mark style="color:red;">**Note**</mark> : L'Analytics Dashboard nécessite un **AI Dashboard Subscription**.

<mark style="color:red;">**Note**</mark> : L'accès à l'Analytics Dashboard est limité aux utilisateurs disposant de droits **administrator**.

## Types de flux

Choisissez l'angle d'analyse adapté. Chaque type de flux vous donne une perspective différente sur les mêmes données.

| Flow Type            | Purpose                                        | Key Question                                                        |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Suivre le cycle de vie du document, de l'importation à l'exportation | _« Quel est le temps total de mes documents, de l'importation à l'exportation ? »_ |
| **Processing**       | Analyse des performances techniques des modules          | _« Quelles étapes de traitement sont des goulots d'étranglement ? »_                         |
| **User Interaction** | Points de contact humains et temps d'attente               | _« Combien de temps les documents attendent-ils les utilisateurs ? »_                           |

Utilisez le commutateur **Flow Type** en haut du tableau de bord pour basculer entre les perspectives.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-fr.png" alt="Vues Processing, User Interaction et Status de l'analyse."><figcaption><p>Vues Processing, User Interaction et Status de l'analyse.</p></figcaption></figure>

### Flux Status

Suit le parcours du document de **New** à **Exported** — utile pour l'analyse du cycle de vie de bout en bout.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-fr.png" alt="Vue Status de l'analyse."><figcaption><p>Vue Status de l'analyse.</p></figcaption></figure>

### Flux Processing

Analyse les performances de tous les **modules de traitement techniques** (OCR, classification, extraction, validation) — utile pour identifier les goulots d'étranglement côté système.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-fr.png" alt="Vue Processing avec les étapes de flux agrégées."><figcaption><p>Vue Processing avec les étapes de flux agrégées.</p></figcaption></figure>

### Flux User Interaction

Se concentre sur les **points de contact humains** — temps d'attente en file, validation manuelle, revue et approbation — utile pour identifier les goulots d'étranglement liés au workflow et au personnel.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-fr.png" alt="Vue User Interaction sans données pour les filtres sélectionnés."><figcaption><p>Vue User Interaction sans données pour les filtres sélectionnés.</p></figcaption></figure>

## Options de filtrage

Vous pouvez combiner plusieurs filtres. Les graphiques, cartes et tableaux se mettent à jour en temps réel en fonction des filtres actifs.

### Recherche

Localisez instantanément n'importe quel document par **nom** ou **identifiant unique**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-fr.png" alt="Analyse filtrée par le terme Validation."><figcaption><p>Analyse filtrée par le terme Validation.</p></figcaption></figure>

### Flow Steps

Sélectionnez des étapes spécifiques pour cibler votre analyse. L'activation/désactivation des étapes recalcule également les métriques de temps sur les autres composants du tableau de bord.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-fr.png" alt="Filtre des Flow Steps au-dessus du tableau de bord analytique."><figcaption><p>Filtre des Flow Steps au-dessus du tableau de bord analytique.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Comparez les performances entre :

* **Sub-Organizations** — différentes unités commerciales ou locataires
* **Document Types** — factures, bons de commande, bons de livraison, etc.
* **Suppliers** — pour identifier les fournisseurs qui causent les temps de traitement les plus longs
* **Groups** — pour comparer les performances entre les groupes d'utilisateurs assignés (disponible pour les types de flux **Status** et **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-fr.png" alt="Filtres d'analyse pour les Flow Steps, la Sub-Organization, le Document Type et le Supplier."><figcaption><p>Filtres d'analyse pour les Flow Steps, la Sub-Organization, le Document Type et le Supplier.</p></figcaption></figure>

<mark style="color:red;">**Note**</mark> : Le filtre **Group** s'applique uniquement aux documents qui sont **directement assignés à un groupe**. Les documents assignés à un utilisateur individuel — même si cet utilisateur est membre d'un groupe — ne sont **pas** inclus dans les résultats du filtre de groupe.

### Documents exportés uniquement

Activé par défaut — seuls les documents dont l'exportation est terminée sont pris en compte dans les métriques du tableau de bord.

<mark style="color:red;">**Note**</mark> : Désactiver cette option peut entraîner des valeurs moyennes inexactes, car les documents qui ne sont pas encore terminés sont également inclus dans les calculs.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-fr.png" alt="Commutateur des documents exportés uniquement dans l'analyse."><figcaption><p>Commutateur des documents exportés uniquement dans l'analyse.</p></figcaption></figure>

### Période

Analysez n'importe quelle période, de **7 jours** jusqu'à une **année complète**, ou définissez une **plage personnalisée** à l'aide du sélecteur de dates.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-fr.png" alt="Plage temporelle personnalisée dans la barre de filtres de l'analyse."><figcaption><p>Plage temporelle personnalisée dans la barre de filtres de l'analyse.</p></figcaption></figure>

## Cartes Flow Steps

Chaque carte représente une étape de flux en fonction du **Flow Type** sélectionné. Les cartes s'adaptent à votre sélection — affichant les étapes du cycle de vie pour _Status_, les modules de traitement pour _Processing_, ou les points de contact utilisateur pour _User Interaction_.

Chaque carte affiche :

* Les temps **Min, Avg, Max** de l'étape
* Une comparaison entre **votre Avg Time** et la **DocBits Global Average** (lorsque le commutateur de comparaison est activé)
* Un cercle de sélection pour **inclure ou exclure** l'étape des calculs de temps agrégés utilisés par l'Average Time Chart, le Time Trend Chart et la Data Table

Un commutateur **Select All** dans l'en-tête vous permet d'inclure ou d'exclure toutes les étapes en une seule fois.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-fr.png" alt="Cartes Flow Steps avec les durées de traitement agrégées."><figcaption><p>Cartes Flow Steps avec les durées de traitement agrégées.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Activer/désactiver les étapes"><figcaption></figcaption></figure>

### Compare with Global Average

Le commutateur **Compare with Global Average** contrôle si la DocBits Global Average est affichée sur les cartes et dans le graphique. Lorsqu'il est activé, le temps moyen de chaque carte est codé par couleur :

* **Green** — votre Avg Time est égal ou inférieur à la Global Average
* **Orange** — votre Avg Time est jusqu'à **+25 %** au-dessus de la Global Average
* **Red** — votre Avg Time est **+25 %** ou plus au-dessus de la Global Average

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-fr.png" alt="Durée moyenne comparée à la Global Average."><figcaption><p>Durée moyenne comparée à la Global Average.</p></figcaption></figure>

## Average Time Chart

L'Average Time Chart visualise la répartition du temps de traitement pour les étapes de flux sélectionnées. Utilisez le sélecteur **Group By** pour comparer selon différentes dimensions :

* **Flow Steps** — voir quelles étapes consomment le plus de temps
* **Sub-Organization** — identifier les variations entre les unités commerciales
* **Document Type** — comparer les temps de traitement entre les types de documents
* **Supplier** — découvrir quels fournisseurs ont les temps de traitement les plus longs
* **Group** — comparer entre les groupes d'utilisateurs assignés (types de flux Status et User Interaction uniquement)

Lorsque **Compare with Global Average** est activé, le graphique affiche également la DocBits Global Average pour le benchmarking.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

La carte **Top Documents** liste les documents individuels correspondant à l'ensemble de filtres actifs, classés par temps total passé.

* Commutateur **Sort order** — basculer entre **décroissant** (le plus lent en premier) et **croissant** (le plus rapide en premier).
* Liste déroulante **Page size** et pagination — parcourir le jeu de résultats.
* **Masquer / afficher** un document via l'icône en forme d'œil à côté de celui-ci — les documents masqués sont exclus de tous les calculs de temps du tableau de bord.
* **Masquer / afficher tous** les documents du filtre via l'icône en forme d'œil dans l'en-tête.
* **Cliquez sur un document** (nom de fichier ou barre de progression) pour copier son Document ID dans le presse-papiers.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Suivez les tendances de performance dans le temps et repérez les anomalies. Le Time Trend Chart affiche l'**Avg Time** des étapes de flux actuellement sélectionnées et peut être groupé par :

* **Flow Steps** — une ligne par étape sélectionnée
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (disponible pour les types de flux **Status** et **User Interaction**)

Cela permet de détecter facilement un pic soudain pour un fournisseur spécifique, ou une augmentation progressive pour un type de document spécifique, avant qu'il ne devienne un problème critique.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Time Trend Chart Grouped"><figcaption></figcaption></figure>

## Data Table

La Data Table donne un accès complet à toutes les données de ligne sous-jacentes pour l'ensemble de filtres actifs.

* **Glissez les colonnes dans le panneau Hidden Columns** (à gauche du tableau) pour les retirer de la vue. Les colonnes masquées servent à l'agrégation — les temps **Min / Max / Avg** sont recalculés dynamiquement en fonction des colonnes visibles. Glissez une étiquette vers le tableau (ou cliquez sur l'icône **+**) pour restaurer la colonne.
* **Triez** en cliquant sur les en-têtes de colonne et **réorganisez** les colonnes par glisser-déposer.
* **Download CSV** via le bouton dans l'en-tête de la carte — seules les colonnes actuellement visibles sont exportées.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-fr.png" alt="Tableau de données de l'analyse avec des en-têtes de colonne en anglais ; les valeurs des documents sont masquées."><figcaption><p>Tableau de données de l'analyse avec des en-têtes de colonne en anglais ; les valeurs des documents sont masquées.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Masquer des colonnes pour recalculer les agrégations"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Exporter la Data Table au format CSV"><figcaption></figcaption></figure>

## Touchless Intelligence

L'onglet **Touchless Intelligence** montre combien de documents traversent DocBits sans que personne n'y touche, et pourquoi les autres s'arrêtent. Voir [Touchless Intelligence](touchless-intelligence/).
