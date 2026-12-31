# Journaux système

Un document manque après l’importation ou son exportation a échoué ? Recherchez son numéro dans **Journaux Système** et comparez les messages qui précèdent et suivent l’incident. Vous pourrez identifier le service concerné, l’heure du problème et les autres documents éventuellement touchés.

## Accès et choix de l’onglet

Avec les [droits d’administration](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md), ouvrez `/system-logs` dans votre environnement DocBits ou saisissez **Journaux Système** dans la [recherche rapide globale](global-quick-search.md). Si vous n’avez pas accès aux journaux, [créez un ticket d’assistance](technical-support-in-docbits/create-a-ticket.md). Le [collecteur de débogage](debug-collector.md) permet de recueillir les informations de la session en cours dans le navigateur.

Les onglets gardent leur nom anglais. Commencez par **Log Entries**.

| Onglet | Fonction |
| --- | --- |
| **System Overview** | Exemples d’indicateurs de disponibilité et de traitement des documents |
| **Performance Metrics** | Graphiques prévus par organisation et fournisseur pour repérer les goulets d’étranglement |
| **Error Analysis** | Regroupement prévu des erreurs récurrentes par fréquence |
| **Real-time Monitoring** | Affichage prévu des nouvelles entrées en temps réel |
| **Service Health** | Indicateurs prévus pour chaque service |
| **Log Entries** | Recherche, lecture et exportation des messages |

<figure><img src="../../.gitbook/assets/system-logs-overview-fr.png" alt="Onglet System Overview des journaux système avec le cadran HEALTHY"><figcaption><p>HEALTHY est une valeur fixe de démonstration. Pour examiner un incident, ouvrez Log Entries.</p></figcaption></figure>

## Retrouver une opération

1. Utilisez les calendriers **Date de début** et **Date de fin** pour définir la période. Par défaut, la recherche porte sur les sept derniers jours.
2. Choisissez par exemple **ERROR** sous **Niveau de journalisation**. Sélectionnez le composant dans **Service**. À l’ouverture, DocBits interroge `doc2-api` même si ce champ est vide.
3. Saisissez un numéro de document ou un identifiant de lot dans **Texte de recherche**. Cliquez sur **Apply Filters** pour appliquer les filtres. **Effacer** rétablit les sept derniers jours et retire les filtres sans supprimer les journaux.

<figure><img src="../../.gitbook/assets/system-logs-filters-fr.png" alt="Filtres de date, de niveau, de service et de texte, puis cinq compteurs et les colonnes du tableau"><figcaption><p>Les valeurs sont masquées. Cliquez sur Erreurs pour isoler les entrées de ce niveau.</p></figcaption></figure>

## Comprendre les compteurs et lire les messages

Les cartes **Total des journaux**, **Erreurs**, **Avertissement**, **Informations** et **Déboguer** tiennent compte du service et du texte recherché. Elles couvrent toujours sept jours, même si vous avez choisi une autre période pour la liste. Une carte filtre la liste par niveau. Cliquez sur le total pour annuler ce filtre.

Dans **Vue du tableau**, ouvrez une ligne pour lire l’horodatage, le niveau, le service et le message complet. Utilisez les flèches pour passer d’une entrée à l’autre et **×** pour fermer le détail. Sous le tableau, vous pouvez changer de page et régler le nombre d’entrées par page.

## Exporter les journaux pour l’assistance

Passez à **Vue brute** pour afficher les mêmes entrées en texte brut. Cliquez sur **Exporter les journaux** pour demander un fichier texte contenant les données filtrées.

<figure><img src="../../.gitbook/assets/system-logs-raw-fr.png" alt="Bouton d’exportation à côté du sélecteur de vue du tableau et de vue brute"><figcaption><p>Le bouton d’exportation apparaît dans la vue brute.</p></figcaption></figure>

Vérifiez la période et les messages du fichier avant de le joindre au ticket. Retirez les données confidentielles. Si la liste ne se charge pas, indiquez dans le ticket l’heure, le service et le message d’erreur affiché.
