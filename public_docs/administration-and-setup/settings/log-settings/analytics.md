# Analytique

> **This page describes a screen that DocBits no longer shows.** DocBits a remplacé la page **Analytics** par **Activity & Audit**, et `/settings/analytics` ouvre désormais l’onglet **Sign-ins** dans cette page. Voir [Statistiques de connexion](../global-settings/groups-users-and-permissions/users/login-analytics.md). Les sections ci-dessous décrivent l’ancien écran.

Ouvrez **Settings → Activity Logging → Analytics** avec un compte administrateur de l’organisation. Cette page réunit l’activité des journaux, les événements d’authentification, l’utilisation de l’API et une vue d’ensemble pour la direction. Commencez par **Logs Analytics**. Sélectionnez **View Event Logs** pour ouvrir la liste des événements et examiner une entrée précise.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-fr-20261030-final.png" alt="Vue actuelle d’Analytique en français dans Dev avec quatre onglets, les filtres de période, gravité et service, et quatre cartes de synthèse"><figcaption><p>Vue actuelle de Dev en français. Les compteurs appartiennent à l’environnement de test et seront différents dans votre organisation.</p></figcaption></figure>

## Onglets

| Onglet | Description |
|--------|-------------|
| **Logs Analytics** | Répartition de la gravité des journaux, évolution chronologique et ventilation par service. |
| **Auth Security** | Événements d’authentification, tentatives de connexion et métriques de sécurité. |
| **API Metrics** | Volume des requêtes API, temps de réponse et taux d’erreur. |
| **Executive Dashboard** | Vue d’ensemble pour les administrateurs de l’organisation ; sa disponibilité dépend du rôle. |

Chaque onglet possède ses propres contrôles de période. Vérifiez à nouveau la période sélectionnée après un changement d’onglet.

## Filtres des journaux

| Filtre | Description |
|--------|-------------|
| **Time Range** | Choisissez **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** ou **Custom**. Le choix personnalisé affiche les dates et heures de début et de fin. |
| **Severity** | Cliquez sur **Debug** (Debug), **Info**, **Warning** ou **Error** pour inclure ou exclure ce niveau. Le nombre sur chaque filtre indique son total actuel. |
| **Service** | Sélectionnez un ou plusieurs services dont vous souhaitez examiner les événements. |

## Cartes de synthèse

Quatre cartes apparaissent sous les filtres :

| Carte | Description |
|-------|-------------|
| **Peak Activity** | Moment où le volume de journaux est le plus élevé, avec le nombre correspondant. |
| **Errors** | Nombre d’erreurs sur la période sélectionnée. |
| **Warnings** | Nombre d’avertissements sur la période sélectionnée. |
| **Top Source** | Service produisant le plus de journaux, avec son total. |

## Suivi des utilisateurs réels (RUM)

Lorsque la télémétrie du navigateur est disponible, la section RUM affiche des métriques de performance du frontend. Les données disponibles dépendent de l’environnement et de la période. Un graphique vide, un message d’indisponibilité ou un indicateur de chargement ne constitue pas un résultat mesuré.

## Graphiques des journaux et téléchargements

Dans **Logs Analytics**, choisissez une des vues suivantes :

| Vue | Description |
|-----|-------------|
| **Severity** | Graphique circulaire montrant la répartition des niveaux de journal. |
| **Timeline** | Graphique linéaire montrant le volume de journaux dans le temps. |
| **Service** | Graphique en barres avec la ventilation par service. |

Dans le graphique **Timeline**, ouvrez le menu en haut à droite et choisissez **Download SVG**, **Download PNG** ou **Download CSV**. Ces options concernent le graphique affiché ; les autres graphiques peuvent ne pas proposer la même barre d’outils.

Si aucune donnée n’est disponible, essayez une **Time Range** plus large ou moins de filtres de **Severity**.

## Erreurs JS avec traces de pile

Lorsque cette carte est disponible, son badge d’environnement indique le périmètre des erreurs, par exemple **dev only**. La carte répertorie les exceptions récentes du navigateur, limitées à 24 heures. **Copy all JSON** copie les entrées actuellement chargées dans cette carte, et non le journal complet des événements. Le bouton est désactivé lorsque la liste est vide.

Pour une entrée disponible, cliquez sur le message pour développer la trace de pile. Les actions de la ligne permettent de copier cette entrée en JSON ou de copier sa trace de pile. Un lien de trace apparaît uniquement si l’entrée possède un identifiant de trace.

**Guides associés** · [Journal d’activité](README.md)
