# Extraire automatiquement le code fiscal

Lorsque ce paramètre est activé, DocBits renseigne automatiquement le champ code fiscal sur l'écran de validation, de sorte que les vérificateurs n'ont pas à le choisir pour chaque facture. Le code est déduit du type de document (facture de frais ou facture de commande), de la présence d'un montant de taxe sur la facture, du pourcentage de taxe et du pays du fournisseur comparé au pays de votre entreprise.

## Prérequis

* Un **champ code fiscal** est configuré pour le type de document. Sans lui, il n'y a rien à renseigner.
* Vos codes fiscaux dans l'ERP correspondent aux codes du tableau ci-dessous. Le tableau présente les codes que la logique automatique utilise ; comparez-les à votre propre configuration avant de vous fier au résultat.

## Où l'activer

1. Accédez à **Settings → Document Processing → Classification and Extraction** (groupe de la barre latérale **Document Processing**).
2. Développez **Extraction** dans l'onglet **General** et activez **Auto extract tax code**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="La section Extraction des paramètres Classification et extraction avec l'interrupteur Auto extract tax code"><figcaption><p>L'interrupteur <strong>Auto extract tax code</strong> dans les paramètres d'extraction.</p></figcaption></figure>

## Comment le code fiscal est déterminé

* Une **facture de frais** est une facture sans numéro de commande. Une **facture de commande** est une facture avec numéro de commande.
* Le pays du fournisseur est tiré des deux premiers caractères du numéro fiscal ou du pays de l'adresse du fournisseur.
* Le « pays de l'entreprise » est le pays de votre propre entreprise ; « pays de l'UE » et « pays hors UE » sont vérifiés par rapport à la table des pays de l'ERP.
* La valeur texte (« LD », « ED », « ID », « IG ») est combinée au pourcentage de taxe, arrondi au montant absolu le plus élevé de la facture.

| Type de facture | Montant de taxe sur la facture | Pays du fournisseur | Code fiscal | Valeur texte |
| --- | --- | --- | --- | --- |
| Facture de frais | Oui | Pays de l'entreprise | NAGDH | LD + % |
| Facture de frais | Non | Pays de l'entreprise | NAGD0 | LD + % |
| Facture de frais | Non | Autre pays de l'UE | EUDH | ED 0 % |
| Facture de frais | Non | Pays hors UE | IMGD | ID 0 % |
| Facture de commande | Oui | Pays de l'entreprise | NAHGH | IG + % |
| Facture de commande | Non | Pays de l'entreprise | NAHG0 | IG + % |
| Facture de commande | Oui | Autre pays de l'UE | EUGH | ED 0 % |
| Facture de commande | Oui | Pays hors UE | IMHG | IG 0 % |

{% hint style="info" %}
Les codes ci-dessus sont ceux qu'utilise la logique automatique. La possibilité de les modifier par organisation n'est pas décrite ici ; contactez le support si votre ERP utilise d'autres codes fiscaux.
{% endhint %}

Les vérificateurs peuvent toujours modifier le code fiscal sur l'écran de validation avant d'approuver un document.

**Guides associés** · [Classification et extraction](README.md)
