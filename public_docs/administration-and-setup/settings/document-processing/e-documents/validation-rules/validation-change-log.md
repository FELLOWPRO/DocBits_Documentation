# Journal des modifications

Le **journal des modifications** enregistre chaque changement des paramètres de validation. Il fait partie de [Validation des factures électroniques](./). Seuls les administrateurs de l'organisation peuvent le voir.

Ouvrez l'onglet **Journal des modifications** à côté de **Règles et politique**. Utilisez-le pour savoir qui a modifié un paramètre et quand, par exemple lorsque des factures sont soudainement bloquées.

Deux filtres limitent la liste : **Filter by rule** et **User**. Ils ne filtrent que la page chargée (50 entrées), pas l'ensemble du journal.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-change-log-fr-20261104.png" alt="Extrait du journal des modifications. Les données utilisateur sont masquées."><figcaption><p>Extrait du journal des modifications. Les données utilisateur sont masquées.</p></figcaption></figure>

| Colonne | Ce qu'elle montre |
| ------------- | --------------------------------------------------------------------------------------- |
| **When** | Le moment du changement. |
| **Who** | L'utilisateur qui a effectué le changement. |
| **Rule** | Le paramètre ou la règle qui a changé. Les paramètres d'un type de document s'affichent avec une clé technique. |
| **From → To** | L'ancienne et la nouvelle valeur. |
| **Action** | Le type de changement, par exemple **Level changed** ou **Override removed**. |

La liste affiche 50 entrées par page.

Chaque changement dans le tableau [Validation par type de document](validation-per-document-type.md) crée une entrée après votre confirmation.
