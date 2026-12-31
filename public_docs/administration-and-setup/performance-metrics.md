# Indicateurs de performance

Combien de temps s’écoule entre la validation et l’approbation d’une facture ? Le service de reconnaissance de texte a-t-il traité plus de documents cette semaine ? Le rapport permet de comparer le délai entre deux étapes et le temps de traitement de chaque service.

<figure><img src="../.gitbook/assets/performance-metrics-business-fr-20261231.png" alt="Onglet Vue d&#x27;entreprise avec une période de 30 jours et les boutons Filtre et Effacer"><figcaption><p>Choisissez la période à analyser dans l’onglet Vue d&#x27;entreprise pour comparer les étapes du traitement.</p></figcaption></figure>

## Ouvrir le rapport

Vous devez disposer des droits d’administration. Le rapport ne figure pas directement dans la barre latérale des paramètres. Vous pouvez y accéder de trois façons.

1. Cliquez sur la loupe en bas de la barre latérale gauche. Dans le [plan du site](../end-user-and-partner-section/end-user-section/sitemap.md), recherchez les indicateurs de performance parmi les paramètres avancés.
2. Ouvrez la [recherche rapide globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) avec **Ctrl+K**, ou **Cmd+K** sur Mac. Recherchez le rapport, sélectionnez-le et appuyez sur **Entrée**.
3. Ouvrez `/settings/performance-metrics` dans votre environnement DocBits. L’ancienne adresse `/performance_report` donne également accès au rapport.

## Appliquer les filtres

| Commande | Utilisation |
| --- | --- |
| **Unité de temps** | Sélectionnez **7 derniers jours**, **Les 30 derniers jours** ou **Sélectionnez la plage horaire**. Pour définir une période, cliquez sur le calendrier, sélectionnez les dates de début et de fin, puis confirmez avec **Ok**. |
| **Microservice** | Dans l’onglet **Vue informatique** uniquement. Sélectionnez un service, par exemple la reconnaissance optique de caractères (OCR). Laissez le champ vide pour comparer tous les services. |
| **Groupes horaires (uniquement pour la fréquence)** | Dans l’onglet **Vue informatique** uniquement. Regroupez les documents par heure, jour, semaine ou mois. Ce réglage concerne la fréquence et ne modifie pas les durées. |
| **Filtre** | Cliquez sur ce bouton après chaque modification pour appliquer vos choix aux graphiques. |
| **Effacer** | Rétablit les filtres par défaut. Les documents sont conservés. |

## Vue d’entreprise

L’onglet **Vue d'entreprise** indique le temps écoulé entre les étapes du traitement. Les durées sont exprimées en heures, minutes et secondes.

| Graphique | Interprétation |
| --- | --- |
| Durée moyenne | Comparez les délais entre la validation et le statut prêt, entre les statuts prêt et validé, entre la validation et l’approbation, entre le second niveau d’approbation et le statut approuvé, puis entre l’approbation et la fin du traitement. |
| Durée moyenne des autres organisations | Comparez les mêmes étapes en tenant compte des différences entre les circuits d’approbation. |
| Récapitulatif | Le minimum et le maximum indiquent les durées extrêmes de chaque étape. Un maximum élevé associé à une moyenne faible peut révéler des retards ponctuels. |

## Vue informatique

<figure><img src="../.gitbook/assets/performance-metrics-it-fr-20261231.png" alt="Onglet Vue informatique avec les champs Microservice et Groupes horaires (uniquement pour la fréquence)"><figcaption><p>Dans l’onglet Vue informatique, précisez le service et la période de regroupement pour comparer les volumes traités.</p></figcaption></figure>

L’onglet **Vue informatique** détaille les performances de services tels que l’OCR, l’extraction de données et l’exportation.

| Graphique | Interprétation |
| --- | --- |
| Durée moyenne | Temps moyen nécessaire à chaque service pour traiter un document. |
| Fréquence de traitement | Nombre de documents traités par service et par intervalle. Choisissez **1 jour** pour comparer les jours du mois. |
| Récapitulatif | Comparez les durées minimale et maximale de chaque service pour repérer les traitements particulièrement longs. |

Le menu en haut à droite de chaque graphique permet de télécharger le graphique au format SVG ou PNG et les données au format CSV.

## Rechercher l’origine d’un retard

* Commencez par l’onglet **Vue d'entreprise**. Si le délai entre la validation et l’approbation est long, vérifiez si des documents sont en attente de vérification manuelle.
* Dans l’onglet **Vue informatique**, sélectionnez la même période. Comparez les temps de reconnaissance et d’extraction aux volumes traités. Une hausse du volume ne suffit pas à établir une panne.
* Si un graphique reste vide, élargissez la période dans **Unité de temps**, puis cliquez sur **Filtre**. Vous pouvez aussi réinitialiser les filtres avec **Effacer**. Le message « Not Found » indique un échec de la requête. Il ne signifie pas que le traitement a duré zéro seconde. Notez l’identifiant de l’erreur, la période et l’onglet pour le service d’assistance.

## Pages associées

* [Tableau de bord analytique](analytics-dashboard/README.md) pour consulter les délais par document, fournisseur et type de document.
* [Journal d’activité](settings/log-settings/README.md) pour filtrer et exporter les événements.
* [Page de rapport](report-page.md) pour consulter le nombre de documents, les champs modifiés et les statistiques d’exportation.
