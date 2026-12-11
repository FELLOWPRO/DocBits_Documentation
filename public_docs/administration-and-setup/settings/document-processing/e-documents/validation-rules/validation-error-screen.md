# L'écran d'erreur d'une facture électronique rejetée

Recherchez le code dans le rapport et ouvrez la ligne indiquée du XML. Commencez par les erreurs de lecture, car elles peuvent empêcher les contrôles suivants. [Codes du rapport de validation](validation-findings.md)

Une e-invoice rejetée par le validateur porte son propre statut de validation e-invoice au lieu d'un simple **Error**. Le badge de statut du dashboard ajoute une infobulle qui indique pourquoi le document s'est arrêté, afin que vous puissiez distinguer une facture rejetée des autres erreurs lorsque vous filtrez la liste des documents. L'écran d'erreur et le rapport ci-dessous sont identiques dans les deux cas.

## Exemple 1 : le fichier XML est endommagé

Un fournisseur envoie un fichier XML dans lequel une balise fermante ne correspond pas à la balise ouvrante. Le fichier ne peut pas être lu, et DocBits s'arrête donc au premier contrôle, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-fr.png" alt="L'écran d'erreur d'un fichier XML endommagé. La ligne fautive est marquée dans le XML."><figcaption><p>Écran d’erreur d’un fichier XML endommagé : la ligne fautive est marquée dans le XML.</p></figcaption></figure>

L'écran comporte deux parties :

* **À gauche : le fichier XML.** DocBits affiche le fichier avec les numéros de ligne. La ligne qui pose problème est marquée en rouge. Utilisez les boutons au-dessus du fichier pour copier le XML ou l'ouvrir dans un nouvel onglet.
* `XML-PARSE`. Vérifiez la ligne et la colonne. Demandez la correction des balises XML incorrectes.

Sélectionnez **View validation details** pour ouvrir le [rapport de validation](validation-report.md) complet.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-fr.png" alt="Le rapport du fichier endommagé : une erreur au niveau 1 Syntax, avec le message technique et la position"><figcaption><p>Rapport du fichier endommagé : une erreur au niveau 1 Syntaxe, avec le message technique et la position.</p></figcaption></figure>

Le rapport indique la position exacte (ici ligne 5, colonne 4081) et fournit le message technique de l'analyseur XML. Sélectionnez **Show in XML** pour accéder directement à cette ligne. L'indication **How to fix** vous invite à demander un fichier corrigé à l'expéditeur.

## Exemple 2 : la facture enfreint une règle commerciale

Le XML est correct, mais un champ obligatoire est manquant. Par exemple, le vendeur ne peut pas être identifié parce que la facture ne contient ni identifiant de vendeur, ni identifiant d'enregistrement, ni numéro de TVA (règle `BR-CO-26`). La solution consiste à demander au fournisseur une facture contenant au moins l'un d'eux.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-fr.png" alt="L'écran d'erreur pour une erreur de règle commerciale : la couche L3 · Business Rules, le code de la règle et une étape suivante"><figcaption><p>Écran d'erreur pour une erreur de règle commerciale : la couche L3 · Business Rules, le code de la règle et une étape suivante.</p></figcaption></figure>

La carte indique la couche **L3 · Business Rules** et le code `BR-CO-26`. Le rapport énumère tous les résultats de la facture, voir [Rapport de validation](validation-report.md).

## Quand DocBits n'a pas pu contrôler le document

Toute erreur n'est pas un rejet. Si le validateur ne peut pas lire le fichier du tout, le message commence par _could not check this document_ et nomme le contrôle qui l'a arrêté, par exemple `XML-PARSE` pour un fichier XML endommagé ou `PDF-UNREADABLE` pour un PDF impossible à ouvrir. DocBits affiche la même carte d'explication que pour une facture rejetée, avec le nom du contrôle, le code et le message technique.

Il s'agit d'une défaillance technique, pas d'un verdict sur la facture :

* DocBits ne marque pas le document comme rejeté.
* Relancez le traitement si vous soupçonnez un incident passager. Un fichier endommagé exige une nouvelle copie.

## Le bloc Next step et les boutons

Pour une facture électronique invalide, la page commence par un bloc **Next step** avec l'action qui aide dans ce cas. **Reject**, les téléchargements et l'impression sont décrits sur la page [Étape suivante et rejet d'un document](validation-next-step-and-reject.md).

Sous le bloc se trouvent les boutons suivants :

| Bouton | Ce qu'il fait |
| --- | --- |
| **Restart Processing** | Relance le traitement du document, par exemple après avoir modifié un paramètre ; le contrôle utilise les paramètres actuels. Un redémarrage d'un fichier inchangé échoue de la même manière. |
| **View DocFlow** | Affiche le workflow du document. |
| **Copy Details** | Copie les détails de l'erreur, par exemple pour un message à votre administrateur. |
| **Create ticket** | Ouvre un ticket de support avec les détails de l'erreur. |

Sélectionnez **Show technical details** sur la carte pour obtenir les informations techniques brutes.

## Que faire ensuite

* Après un changement de configuration, relancez le traitement. Si le fournisseur a corrigé la facture, traitez le nouveau fichier comme un document distinct.
* Si le contrôle est incomplet, consultez le code avant de demander une correction. Un avertissement peut signaler l’absence de règles.

## Pages associées

* [Rapport de validation](validation-report.md) : tous les résultats, niveau par niveau.
* [Étape suivante et rejet d'un document](validation-next-step-and-reject.md)
* [Validation pour chaque type de document](validation-per-document-type.md) : activer la validation et définir le blocage.
