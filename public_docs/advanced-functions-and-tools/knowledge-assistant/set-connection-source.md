# Choisir d'où provient une connexion

Un graphe de connaissances peut tirer ses connexions de différents types de sources. Parfois, un seul type de source doit faire foi. Exemple : les **commandes** doivent provenir uniquement du tableau des commandes exporté par votre service des achats, et non d'une phrase dans un e-mail ou d'une facture qui mentionne un numéro de commande. Vous pouvez l'indiquer à l'assistant par type de connexion ou par type d'élément.

{% hint style="info" %}
Tous les exemples de cette page utilisent des **données de démonstration inventées**. Il ne s'agit ni de données clients ni d'une promesse de résultats avec vos documents.
{% endhint %}

## Les quatre sources

| Source | De quoi il s'agit |
| --- | --- |
| **Documents** | Fichiers que vous avez déposés : PDF, Word, texte, Markdown, photos lues comme du texte |
| **DocBits documents** | Documents copiés dans la base de connaissances depuis DocBits (import ou import automatique) |
| **Tables** | Fichiers Excel et CSV (xlsx, xls, csv) |
| **Wiki** | Pages d'une base de connaissances wiki |

## Définir une règle pour un type de connexion

1. Ouvrez l'onglet **Graph**, puis la vérification (**N suggestions to review** ou **Manage connection types**).
2. Cliquez sur un type de connexion dans **To review** ou **Approved**.
3. Sous **Where may this connection come from?**, cliquez sur les sources dont ce type peut être tiré. Une source choisie est mise en surbrillance.
4. Cliquez sur **Save source**.

Si les quatre sources sont choisies, le type n'a **aucune restriction**. Il faut au moins une source pour enregistrer. Une ligne sous le nom du type, par exemple **Only Tables**, indique qu'une règle est définie. Après l'enregistrement, une ligne verte nomme le type et propose **Undo**.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Un type de connexion avec la mention Only Tables et des connexions d'exemple, chacune avec un badge Document ou Table et le nom du fichier"><figcaption><p>Chaque connexion d'exemple indique où elle a été trouvée : un badge Document ou Table et le nom du fichier. Le type porte la mention Only Tables. La capture d'écran montre l'interface en anglais.</p></figcaption></figure>

## La règle s'applique aux nouvelles connexions

{% hint style="warning" %}
Une règle s'applique aux connexions trouvées **après** son enregistrement. Les connexions qui existent déjà restent telles quelles. Sur la capture d'écran, le premier exemple, trouvé dans un document, est antérieur à la règle. Pour appliquer une règle aux documents existants, retraitez-les.
{% endhint %}

Les connexions trouvées dans une source que la règle n'autorise pas ne sont **pas enregistrées**. Les éléments qui n'étaient utilisés que par une telle connexion sont également écartés. Une règle est conservée lorsque vous modifiez les paramètres de la base de connaissances, et elle suit le type lorsque vous le renommez.

## Une règle pour un type d'élément

Il est parfois plus simple de l'indiquer pour tout un **type d'élément**, par exemple « Commande », plutôt que pour chaque type de connexion.

1. Dans la vérification, ouvrez la section **Source by kind of entry** (bouton **Show**).
2. Saisissez le type, par exemple **Commande**.
3. Choisissez les sources et cliquez sur **Save rule**.

À partir de là, l'assistant est invité à nommer le type de chaque élément qu'il trouve. Les éléments de ce type qui proviennent d'une source que la règle n'autorise pas, ainsi que les connexions qui les concernent, sont écartés. Pour modifier une règle, cliquez sur son nom dans la liste, modifiez les sources et enregistrez de nouveau. **Remove** supprime la règle. Jusqu'à 30 règles par type d'élément peuvent être enregistrées.

{% hint style="warning" %}
Le type est nommé par le modèle de langage. Il peut omettre un type ou le nommer autrement, de sorte que la règle n'attrape pas chaque élément. Vérifiez le résultat après la lecture de nouveaux documents. Une règle sur un type de connexion est plus fiable qu'une règle sur un type d'élément.
{% endhint %}

## Exemple pratique : commandes uniquement depuis le tableau

Les achats exportent **Orders.csv** avec les colonnes numéro de commande, fournisseur, article et quantité. Les factures et les e-mails mentionnent des commandes dans des phrases telles que « La commande PO-7781 est passée auprès de Mueller GmbH ».

1. Ouvrez la vérification et le type de connexion **placed with**. Dans un document en allemand, l'assistant peut l'appeler « bestellt bei ».
2. Choisissez uniquement **Tables** et cliquez sur **Save source**.
3. Lisez les documents (de nouveaux documents, ou retraitez les documents existants).

Dans notre test avec des données inventées, les trois connexions de ce type trouvées ensuite provenaient toutes du tableau **Orders.csv**. La même phrase dans les factures et les e-mails n'a produit aucune connexion de ce type. Chaque connexion d'exemple affiche le badge **Table** et le nom du fichier, ce qui vous permet de le vérifier.

## Questions fréquentes

| Question | Réponse |
| --- | --- |
| J'ai enregistré une règle, mais les anciennes connexions sont toujours là. | Une règle s'applique aux nouvelles connexions. Retraitez les documents pour l'appliquer. |
| Je veux supprimer une restriction. | Choisissez toutes les sources et enregistrez. |
| Où voir d'où provient une connexion ? | Dans la vérification. Chaque connexion d'exemple indique sa source sous forme de badge, avec le nom du fichier. |
| Des éléments manquent-ils dans l'image du graphe après une règle ? | Les éléments qui n'ont été trouvés que par des connexions écartées par la règle ne sont pas enregistrés. Tous les autres sont conservés. |

Voir aussi [Vérifier les types de connexion](review-connection-types.md).
