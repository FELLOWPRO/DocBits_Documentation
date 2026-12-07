# Dépannage des problèmes courants

| Symptôme | Cause probable et que faire |
| --- | --- |
| **Configure** n'enregistre pas le fournisseur d'identité. | Aucun fichier de métadonnées n'a été sélectionné. Sélectionnez d'abord le XML du fournisseur d'identité avec **Import** ; un Tenant ID seul ne suffit pas. |
| La configuration est acceptée mais la connexion échoue. | Vous avez peut-être téléversé les métadonnées du fournisseur de services DocBits au lieu de celles du fournisseur d'identité. Exportez le XML depuis votre fournisseur d'identité et importez ce fichier. |
| Le fournisseur d'identité rejette la requête. | Comparez l'Entity ID, la SSO Url (URL du consommateur d'assertion) et la SLO Url chez le fournisseur d'identité avec les valeurs de **SSO Service Provider Settings**. Chaque adresse doit être complète, avec schéma, hôte et chemin. |
| La connexion fonctionne mais l'utilisateur arrive dans la mauvaise organisation ou a des accès erronés. | Vérifiez que l'e-mail de l'utilisateur chez le fournisseur d'identité correspond à l'utilisateur DocBits et vérifiez l'affectation de l'utilisateur chez le fournisseur d'identité. |
| Le SSO fonctionnait auparavant et s'est arrêté. | Le certificat ou les métadonnées du fournisseur d'identité ont peut-être expiré ou été renouvelés. Exportez les métadonnées actuelles et importez-les de nouveau. |
| La déconnexion ne met pas fin à la session dans les autres applications. | Le Single Log-Out ne fonctionne que si le fournisseur d'identité et DocBits le prennent en charge et l'ont configuré. |

Si vous ne trouvez pas la cause, conservez votre session d'administrateur, notez l'heure de la connexion échouée et l'utilisateur, et contactez le support DocBits ou l'administrateur de votre fournisseur d'identité.

Voir [Configurer l'authentification unique (SSO)](configuring-single-sign-on-sso/README.md) pour les guides de configuration.
