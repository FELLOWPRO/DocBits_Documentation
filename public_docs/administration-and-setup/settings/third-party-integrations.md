# Intégrations tierces

Les **Intégrations tierces** permettent de connecter DocBits à des systèmes externes comme Infor ION et Vertex Tax. Seuls les administrateurs de l’organisation peuvent modifier une connexion.

Ouvrez les **Paramètres**. Dans la barre latérale, sélectionnez **Intégrations tierces** sous **Système et administration**. Chaque intégration dispose de sa propre fiche. Lorsque vous ajoutez une intégration, DocBits indique les types disponibles et ceux pour lesquels une connexion existe déjà.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-fr.png" alt="Rubrique Intégrations tierces sélectionnée dans la barre latérale sous Intégration et SSO" width="242"><figcaption></figcaption></figure>

## Infor ION

Sélectionnez **Infor ION**. Grâce à la passerelle Infor ION API Gateway, DocBits peut consulter les données des systèmes ERP Infor M3, LN ou CSD et rechercher des documents dans Infor Document Management (IDM). Le champ **Nom de la connexion** est facultatif. Un nom comme `Infor PROD` aide votre équipe à identifier la connexion.

### Choisir le type de connexion

Sous **How should DocBits connect to Infor?**, choisissez le mode d’authentification de DocBits auprès d’Infor.

| Type de connexion | Prérequis | Authentification |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Un compte de service commun à toute l’organisation |
| **Infor MCP servers** | Infor Velocity Suite | Chaque personne utilise son propre compte Infor |

La fiche indique le type de connexion utilisé. Un seul type peut être actif à la fois. Le changement prend effet lorsque vous cliquez sur **Enregistrer**. DocBits conserve les paramètres du type précédent pour vous permettre d’y revenir.

### Configurer les API Infor

1. Si vous le souhaitez, donnez un nom à la connexion.
2. Faites glisser le fichier `.ionapi` fourni par Infor ION API dans la zone **Informations d'identification** ou cliquez dans cette zone pour sélectionner le fichier. Seuls les fichiers portant cette extension sont acceptés. DocBits envoie le fichier au serveur sans afficher son contenu. Vous pourrez le remplacer ou le supprimer par la suite.
3. Sous **Infor systems**, activez les systèmes que DocBits doit pouvoir consulter.
   * **Infor LN** donne accès aux commandes, aux réceptions, aux articles et aux partenaires commerciaux.
   * **Infor M3** donne accès aux commandes, aux livraisons, aux articles et aux fournisseurs.
   * **Infor Document Management (IDM)** permet de rechercher les détails des documents avec l’un ou l’autre de ces systèmes.
4. Indiquez la société de chaque système activé et, le cas échéant, la division M3. L’identifiant de société CSD peut comporter jusqu’à huit lettres ou chiffres. Pour supprimer une valeur enregistrée, videz le champ et enregistrez les modifications.
5. Cliquez sur **Enregistrer**, puis sur **Test de connexion**. Le test utilise les derniers paramètres enregistrés.

Les connexions existantes à **Infor CSD** (CloudSuite Distribution, anciennement SX.e) restent actives. Il n’est pas encore possible d’activer des API CSD individuellement.

La fiche **État de la connexion** indique si la connexion est établie, en attente de test, en erreur ou non configurée. Elle précise également le locataire Infor, l’hôte, la date du dernier test et l’état du chiffrement des identifiants. Si le serveur ne dispose pas de clé de chiffrement, DocBits conserve les identifiants en clair. Une fois la clé disponible, DocBits les chiffre au prochain enregistrement de la connexion.

### Choisir les API accessibles en lecture

Si vous modifiez la sélection sous **Infor systems**, cliquez sur **Enregistrer** pour actualiser la liste **API disponibles**. Toutes les API sont désactivées par défaut. Chaque API indique son niveau de risque, faible, moyen ou élevé. Les API à risque élevé donnent accès à des données sensibles, par exemple les prix et les paiements. Activez-les uniquement si nécessaire.

**Chaque changement d’état d’une API est enregistré immédiatement.** Vous n’avez pas besoin de cliquer sur **Enregistrer**. DocBits utilise le compte de service de la connexion pour accéder aux données en lecture seule. Les administrateurs de l’organisation peuvent les consulter via l’interface MCP de DocBits.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-fr.png" alt="API disponibles avec les indications sur l’accès en lecture seule et l’enregistrement immédiat des modifications" width="800"><figcaption></figcaption></figure>

### Configurer les serveurs MCP d’Infor

Sélectionnez **Infor MCP servers**. Parmi les serveurs proposés par votre environnement Infor, activez ceux dont vous avez besoin.

* **Infor LN** donne accès aux commandes, aux articles et aux partenaires commerciaux.
* **Infor M3** donne accès aux données M3. Activez au préalable les outils correspondants dans Infor.
* **Infor IDM** permet de rechercher des documents.

Cliquez sur **Enregistrer**. Chaque personne se connecte avec son propre compte Infor. Aucun fichier `.ionapi` n’est nécessaire.

### Supprimer une connexion

Le bouton **Supprimer** efface les identifiants et les paramètres des API Infor. Vous devrez reconfigurer cette connexion pour pouvoir la réutiliser. Si votre organisation utilise les serveurs MCP d’Infor, ceux-ci restent actifs.

## Vertex Tax

Ouvrez **Paramètres** → **Intégrations tierces** → **Vertex Tax**. Suivez les instructions de la page [Vérification de Vertex Tax](global-settings/document-types/more-settings/vertex-tax-verification.md).
