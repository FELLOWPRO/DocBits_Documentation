# Accès direct à la base de données (DB Access)

DB Access donne à votre organisation un accès en lecture à ses données DocBits via une connexion à une base de données, afin que vous puissiez les interroger avec un client de base de données tel que DBeaver. Les identifiants sont créés par organisation ; ils ne sont pas liés à un utilisateur individuel.

## Prérequis

* Le module **AI Document Warehouse** nécessite un abonnement Clickhouse (voir [Module](../README.md)). Adressez-vous à votre interlocuteur DocBits s'il n'est pas disponible dans votre organisation.
* Vous avez besoin d'un accès à **Paramètres → Traitement des documents → Module** (groupe **Traitement des documents** de la barre latérale).

## Activer DB Access et obtenir les identifiants

1. Allez dans **Paramètres → Traitement des documents → Module**.
2. Utilisez les interrupteurs pour activer les fonctions dont vous avez besoin :
   * **AI Document Warehouse** : active les fonctions d'entrepôt liées à l'IA.
   * **DB Access** : active l'accès à la base de données pour l'organisation.
3. La page affiche ensuite les détails de connexion :
   * **Username** : un nom d'utilisateur unique.
   * **Password** : conservez-le en lieu sûr. Copiez-le immédiatement et ne le laissez pas dans des documents partagés.
   * **Database** : le nom de la base de données.
   * **Host** : le nom d'hôte.
   * **Port** : le port du serveur de base de données.
   * **SSL Mode** : la connexion exige `sslmode=require`.
4. Utilisez l'icône de copie à côté de chaque champ pour copier la valeur dans votre client de base de données.

## Se connecter avec DBeaver

### Connexion par hôte

1. Choisissez **PostgreSQL** comme type de connexion.
2. Renseignez l'hôte, le port, la base de données, le nom d'utilisateur et le mot de passe.
3. Dans l'onglet **SSL**, sélectionnez **Use SSL** et réglez **SSL mode** sur **require**.

### Connexion par URL

Renseignez les champs de l'URL avec les valeurs de la page Module :

* Remplacez Host par l'hôte indiqué.
* Remplacez Port par le port indiqué.
* Remplacez Database par le nom de base de données indiqué.
* Utilisez le nom d'utilisateur et le mot de passe indiqués.

### Tester et explorer

1. Sélectionnez **Test Connection** pour vérifier les identifiants et les détails de connexion. Si le test réussit, connectez-vous.
2. Dans votre client de base de données, ouvrez la section **schéma** ou **tables** et consultez les tables disponibles.

## Autorisations et risques

* Toute personne disposant des identifiants peut interroger les données de l'organisation via la connexion à la base de données. Ne les partagez qu'avec des personnes autorisées à voir ces données.
* Les droits d'accès de l'utilisateur de la base de données (par exemple s'il est en lecture seule) ne sont pas décrits sur cette page. Confirmez-les auprès du support DocBits avant de transmettre les identifiants à d'autres personnes.
* Ne conservez pas le mot de passe dans des endroits non protégés. Si le mot de passe est connu de personnes non autorisées, contactez le support.
