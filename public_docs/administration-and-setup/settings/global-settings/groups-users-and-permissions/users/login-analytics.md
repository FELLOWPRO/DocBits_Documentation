# Connexions (Activité et audit)

L'onglet **Connexions** indique aux administrateurs quand les personnes se sont connectées à DocBits, comment elles se sont connectées et quelles tentatives ont échoué. Il remplace l'ancienne page Statistiques de connexion ; l'ancienne adresse `/settings/login-analytics` ouvre cet onglet.

> **Accès :** ouvrez **Paramètres → Système et administration → Activité et audit** avec un compte administrateur et choisissez l'onglet **Connexions**. Pour la dernière connexion d'un utilisateur donné, la page [Utilisateurs](README.md) suffit.

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-fr.png" alt="Page Activité et audit avec l'onglet Connexions ouvert, avec le graphique Connexions par jour et le tableau des connexions ; les noms d'utilisateur sont des exemples"><figcaption><p>L'onglet **Connexions** avec le graphique et le tableau. Les noms d'utilisateur sont des exemples.</p></figcaption></figure>

## Rechercher des connexions

| Élément | Fonction |
|---|---|
| **Search** | Trouve les connexions d'une personne. Saisissez au moins deux caractères. |
| **Period** | Limite la liste aux 7, 30 ou 90 derniers jours (par défaut : 30). Des périodes plus longues ne sont proposées que si l'environnement conserve un historique aussi long. |
| **Result** | Affiche uniquement les connexions **Successful** ou uniquement les connexions **Failed** ; sans choix, les deux sont affichées. |
| **Refresh** | Recharge la liste. |

## Graphique et synthèse

Au-dessus du tableau, un graphique montre les connexions réussies et échouées sur la période sélectionnée, avec une phrase qui résume la période (nombre de connexions et de personnes distinctes). S'il existe des tentatives échouées, la phrase y renvoie afin que vous puissiez filtrer la liste d'un clic.

## Tableau

| Colonne | Signification |
|---|---|
| **User** | La personne qui s'est connectée. |
| **When** | Date et heure de la tentative. |
| **Method** | La manière dont la personne s'est connectée : mot de passe, SAML, Microsoft, Google ou autre. |
| **Result** | **Successful** ou **Failed**. Les tentatives échouées répétées à la suite sont affichées comme une seule entrée avec leur nombre. |
| **Reason** | Pour les tentatives échouées, la raison, par exemple un mot de passe erroné. |
| **Browser · Device** | Le navigateur et le type d'appareil (ordinateur, tablette ou mobile). |

User, When, Method et Result peuvent être triés en cliquant sur l'en-tête. Le tableau affiche 10, 25 ou 50 entrées par page.

Les comptes et leurs droits se modifient sur la page [Utilisateurs](README.md). Pour savoir qui a créé, modifié ou supprimé des ressources, voir [Audit des accès](../../../log-settings/access-audit.md).
