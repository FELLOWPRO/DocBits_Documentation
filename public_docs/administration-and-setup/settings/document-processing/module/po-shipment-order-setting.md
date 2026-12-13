# Paramètres de commande d'expédition PO

## **Aperçu**

La section **Commande d'expédition PO** fournit un aperçu de l'état de livraison et de facturation des articles de commande d'achat correspondants. Elle est utile lorsqu'une commande d'achat est livrée et facturée en plusieurs parties : vous voyez pour chaque article la quantité expédiée, la quantité facturée et ce qui reste ouvert à la facturation. Cette section apparaît dans l'écran de **Correspondance de commande d'achat** lorsque la fonctionnalité est activée.

## **Comment activer**

Pour activer cette fonctionnalité :

1. Allez dans **Paramètres** → **Module** → **Commande et financement** (*Order & Finance*) (groupe **Traitement des documents** de la barre latérale). Seuls les administrateurs peuvent ouvrir cette page.
2. Ouvrez la carte **Bon de commande** (*PO Matching & Validation*) ; elle est ouverte à votre arrivée.
3.  Activez l'interrupteur **PO Ordre d'expédition**. Il est enregistré immédiatement et s'applique à toute l'organisation.

    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-fr.png" alt="La page Commande et financement avec la carte Bon de commande ouverte ; PO Ordre d'expédition est le troisième interrupteur, sous Tableau de bord PO." width="563"><figcaption><p>Paramètres → Module → Commande et financement → Bon de commande</p></figcaption></figure></div>

L'interrupteur ajoute uniquement le panneau **PO Ordre d'expédition** à l'écran de rapprochement des bons de commande ; il ne modifie aucune donnée et n'a aucun effet sur l'export. Le panneau a besoin des données de livraison de votre ERP et reste vide sans elles. La même carte contient deux interrupteurs associés qui fonctionnent indépendamment de celui-ci : **Tableau de bord PO** ajoute un tableau de bord des bons de commande au menu de gauche, et **Tableau de bord de l'ordre d'expédition** ajoute un tableau de bord des ordres d'expédition au menu de gauche.

## **Où cela apparaît**

Une fois activée, la section PO Ordre d'expédition devient visible dans l'interface de Correspondance de commande d'achat.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/PO-Shipment-Order-1.jpg" alt="Tableau PO Ordre d'expédition avec quantité expédiée, facturée et ouverte, une barre de progression de 76 pour cent et la date de livraison"><figcaption><p>Le tableau PO Ordre d'expédition dans l'écran de Correspondance de commande d'achat.</p></figcaption></figure>
<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/PO-Shipment-Order-1.jpg -->

### **PO Ordre d'expédition - Descriptions des champs**

* **ID de l'article** Identifie l'article spécifique dans la commande d'achat.
* **Numéro de livraison** Numéro de référence pour l'expédition ou la livraison.
* **Quantité expédiée** Quantité qui a été livrée ou reçue.
* **Quantité facturée** Quantité qui a déjà été facturée.
* **Quantité ouverte à la facturation** Quantité encore ouverte à la facturation (calculée comme _Quantité expédiée - Quantité facturée_).
* **Barre de progression et pourcentage**
  * Montre combien de la quantité expédiée a été concordée avec les factures.
  * Commence à 0% pour les nouvelles commandes d'achat.
  * Se met à jour de manière cumulative à travers plusieurs factures.
  * Reflète le progrès total des articles facturés par rapport aux articles expédiés.
* **Date de livraison promise** La date de livraison prévue pour l'article de la commande d'achat.
*   **Indicateur de retard**

    Affiche le nombre de jours de retard de livraison basé sur la **Date de livraison promise**.

**Guides associés** · [Module](README.md)
