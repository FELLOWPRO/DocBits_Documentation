# Étape suivante et rejet d'un document

Le rejet manuel enregistre le motif sans envoyer de courriel. Avant de contacter le fournisseur, vérifiez si la validation automatique a déjà déclenché une notification. [Routage des notifications](../notification-routing.md)

## Que faire ensuite

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-fr.png" alt="L'évaluation, l'étape suivante et les boutons à la fin du rapport"><figcaption><p>L'évaluation, l'étape suivante et les boutons à la fin du rapport</p></figcaption></figure>

L'**Assessment** indique en une phrase si la facture est conforme. Le bloc **Next step** vous dit quoi faire :

| Résultat | Étape suivante |
| --- | --- |
| Au moins une **erreur** | Après un changement de configuration, relancez le traitement. Si le fournisseur a corrigé la facture, traitez le nouveau fichier comme un document distinct. |
| Uniquement des **avertissements** | Si le contrôle est incomplet, consultez le code avant de demander une correction. Un avertissement peut signaler l’absence de règles. [Codes du rapport de validation](validation-findings.md) |

Les boutons à la fin du rapport :

* **Reject document** : ouvre la boîte de dialogue de rejet (voir ci-dessous).
* **Report (HTML)** et **Report (XML)** : téléchargent le rapport, par exemple pour l'envoyer au fournisseur.
* **Close** (ou **Back to document**) : revient au document.

## Rejeter un document

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-fr.png" alt="Le motif est rempli à partir des erreurs du rapport. Vous pouvez le modifier."><figcaption><p>Le motif est rempli à partir des erreurs du rapport. Vous pouvez le modifier.</p></figcaption></figure>

1. Dans le rapport, cliquez sur **Reject document**.
2. Vérifiez le **Reason**. DocBits le remplit à partir des erreurs du rapport. Vous pouvez modifier le texte.
3. Cliquez sur **Reject document** pour confirmer. Le statut passe à **Rejected**. Le motif est enregistré comme note et le rapport reste associé au document.

Cliquez sur **Cancel** pour laisser le document tel quel.

> Seuls les utilisateurs autorisés à modifier les documents voient **Reject document**. Le bouton est masqué lorsque le document est déjà rejeté ou terminé.

## Rejeter depuis l'écran d'erreur

L'[écran d'erreur](validation-error-screen.md) propose la même action sous le nom **Reject** dans son bloc **Next step**. Le dialogue indique le fichier, le vendeur et le numéro de facture, et vous informe que le document reçoit le statut **Rejected** avec une note dans son historique et que le fournisseur n'est pas informé. Il demande un motif et confirme avec **Reject now**. Si quelque chose échoue, le message apparaît dans le dialogue et vous pouvez réessayer. Le bloc propose aussi **Download invoice XML** (le fichier tel qu'il a été reçu, par exemple pour le renvoyer au fournisseur) et **Print report**.
