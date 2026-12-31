# Vérifier la connexion WebSocket

Les nouveaux documents n’apparaissent dans le [tableau de bord](dashboard/README.md) qu’après un rechargement ? Si les listes ou les compteurs ne se mettent plus à jour, les administrateurs peuvent utiliser **WebSocket Debug Console** avant de créer un ticket ou à la demande de l’assistance.

## Ouvrir la console

Connectez-vous en tant qu’administrateur. Recherchez **WebSocket Debug Console** dans la recherche rapide ou ouvrez `/debug-websocket` dans votre environnement, par exemple `https://sandbox.docbits.com/debug-websocket`. Pour les autres problèmes de connexion, le [collecteur de débogage](debug-collector.md) relève les requêtes réseau, les erreurs et les informations sur l’environnement de la session.

<figure><img src="../../.gitbook/assets/diagnostic-socket-fr-20261231.png" alt="WebSocket Diagnostics avec état de la connexion, authentification, source de données et tests manuels"><figcaption><p>Les commandes restent en anglais dans le profil français. Certaines données de connexion et de session sont masquées.</p></figcaption></figure>

## Distinguer connexion et réception des données

Dans **WebSocket Diagnostics**, comparez trois indicateurs.

1. **Connection Status** affiche l’adresse et l’état de la connexion. **Connecting...** indique une tentative en cours, **Connected** une connexion ouverte et **Error** une erreur.
2. **Authentication** indique si la session est authentifiée et affiche la longueur du jeton. Si **Connected** et **Not authenticated** apparaissent ensemble, la connexion est ouverte mais la session reste sans authentification. Cela peut expliquer l’absence de mises à jour.
3. **Dashboard Data Flow** précise la source des données, la dernière mise à jour, le nombre de documents et l’état de l’indicateur interne. **HTTPS API** signale que le tableau de bord utilise des requêtes individuelles. **WebSocket** indique qu’il utilise la connexion en temps réel.

**Real-time Logs (Last 10)** affiche jusqu’à dix messages, du plus récent au plus ancien. Le bleu indique une information, le vert une réussite, l’orange un avertissement et le rouge une erreur. Conservez les messages utiles avant de vider la liste avec **Clear Logs** pour reproduire le problème.

## Effectuer les tests

| Commande de Manual Testing | Résultat |
| --- | --- |
| **Test WebSocket Connection** | Rétablit la connexion et consigne le résultat. Vérifiez à nouveau l’authentification. |
| **Request Dashboard Data** | Demande les données du tableau de bord par la connexion en temps réel. Comparez la réponse aux documents attendus. |
| **Export Diagnostics** | Télécharge un fichier JSON avec l’état de la connexion, les messages récents et le flux de données. |

La section **Live Testing** permet d’isoler chaque étape.

- **WebSocket Endpoint** affiche l’adresse utilisée. **Test Endpoint Accessibility** envoie une requête web ordinaire. Une réponse du serveur ne garantit pas la réception des mises à jour.
- Dans **Dashboard Data Request**, saisissez les filtres éventuels au format JSON. Utilisez `{}` pour tester sans filtre supplémentaire. Si la réponse indique zéro document, vérifiez l’organisation, les droits et les filtres.
- Dans **Channel Subscription**, **Subscribe** active l’abonnement au canal et **Unsubscribe** l’annule. Le canal par défaut est `dashboard`. Sans abonnement, ses mises à jour ne vous parviennent pas.
- **Last Response** affiche la dernière réponse au format JSON avec l’horodatage et les éventuelles erreurs.

## Préparer une demande d’assistance

Après le test de connexion et la demande de données, vérifiez les messages récents. Retirez les éléments confidentiels du fichier exporté et des réponses copiées. Lorsque vous [créez un ticket](technical-support-in-docbits/create-a-ticket.md), indiquez l’heure, le résultat attendu et le résultat observé. Joignez les données utiles.
