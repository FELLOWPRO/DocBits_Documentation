# Se connecter via ClickHouse

Ce guide vous explique comment connecter **ClickHouse** à **Power BI Desktop** en utilisant le **pilote ODBC**. Il couvre l'installation du pilote, la configuration ODBC, l'intégration de Power BI et la configuration de l'actualisation des données.

{% embed url="https://youtu.be/O1MtuXf_R_M" %}
{% endembed %}


### 1. Installer le pilote ODBC ClickHouse

* Téléchargez le dernier **pilote ODBC ClickHouse** depuis :
  * [ClickHouse GitHub - clickhouse-odbc](https://github.com/ClickHouse/clickhouse-odbc)
* Exécutez l'installateur et suivez l'assistant de configuration.

### 2. Configurer la source de données ODBC

* Ouvrez **Administrateur de source de données ODBC (64 bits)** via le Panneau de configuration ou la recherche Windows.
* Allez à l'onglet **DSN système** et cliquez sur **Ajouter**.
* Sélectionnez **Pilote ODBC ClickHouse** dans la liste et cliquez sur **Terminer**.
*   Remplissez les champs requis. Vous pouvez trouver les informations nécessaires dans :

    **DocBits** → **Paramètres** → **Traitement de document** → **Module** → **Tableau de bord IA** → **Accès direct à ClickHouse**

    ![](../../.gitbook/assets/clickhouse_direct_access_settings.png)

    **Champs requis :**

    * **Nom** : Un nom pour la connexion (par exemple, `ClickHouse_Prod`)
    * **Description** : Une brève description pour votre référence (facultatif)
    * **Hôte** : Copiez la valeur de l'hôte depuis DocBits
    * **Port** : Copiez la valeur du port depuis DocBits
    * **Base de données** : Copiez le nom de la base de données depuis DocBits
    * **Nom d'utilisateur** : Copiez le nom d'utilisateur depuis DocBits
    * **Mot de passe** : Copiez le mot de passe depuis DocBits

### 3. Connecter ClickHouse à Power BI

* Ouvrez **Power BI Desktop**.
*   Sélectionnez **Obtenir des données** → **ODBC** → **Connexion**.

    ![](../../.gitbook/assets/powerbi_get_data_odbc.png)
*   Dans la liste DSN, sélectionnez votre source configurée (par exemple, `ClickHouse_Prod`).

    ![](../../.gitbook/assets/powerbi_select_dsn.png)
* Cliquez sur **OK**. Entrez à nouveau vos informations d'identification si demandé.

### 4. Charger et transformer les données

* Dans le volet **Navigateur**, parcourez et sélectionnez les tables ou vues à importer.
* Choisissez :
  * **Charger** : pour importer directement
  *   **Transformer les données** : pour ouvrir Power Query pour le façonnage des données

      ![](../../.gitbook/assets/powerbi_navigator_load_transform.png)

### 5. Visualiser vos données

* Utilisez le canevas du rapport pour créer des visualisations.
* Faites glisser des champs, ajoutez des filtres, choisissez des types de graphiques et utilisez des expressions **DAX** si nécessaire.
* Exploitez l'**Éditeur Power Query** pour nettoyer ou pivoter vos données ClickHouse avant de créer des visuels.
* Documentation PowerBI : [https://learn.microsoft.com/en-us/power-bi/](https://learn.microsoft.com/en-us/power-bi/)

### 6. Activer l'actualisation planifiée (Optionnel)

L’actualisation planifiée dépend de la licence ou de la capacité de l’espace de travail, du connecteur et du mode de connexion. Pour cette connexion ODBC, configurez une passerelle accessible avec le pilote, le DSN et les identifiants appropriés. Vérifiez les conditions actuelles dans la documentation officielle.

* Pour maintenir vos rapports synchronisés avec ClickHouse :
* Publiez votre fichier `.pbix` sur **Power BI Service**.
* Installez la **Passerelle Power BI** (mode standard) sur une machine avec accès réseau à ClickHouse.
* Dans Power BI Service :
  * Accédez à votre jeu de données → **Paramètres** → **Actualisation planifiée**
  * Associez votre DSN et fournissez les informations d'identification
* Plus d'informations [ici](https://learn.microsoft.com/en-us/power-bi/connect-data/service-gateway-deployment-guidance).

### 7. Exemples de tableaux de bord et de vues de données

![](../../.gitbook/assets/example_4.avif)![](../../.gitbook/assets/example_3.avif)![](../../.gitbook/assets/example_2.avif)![](../../.gitbook/assets/example_1.avif)

[Documentation officielle — ODBC](https://learn.microsoft.com/en-us/power-query/connectors/odbc)

[Documentation officielle — psqlODBC](https://odbc.postgresql.org/docs/config-opt.html)

[Documentation officielle — Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh)

**Guides associés** · [Se connecter via la base de données en lecture seule](connect-via-read-only-database.md) · [Accès SQL](../sql-access/sql-access/README.md)
