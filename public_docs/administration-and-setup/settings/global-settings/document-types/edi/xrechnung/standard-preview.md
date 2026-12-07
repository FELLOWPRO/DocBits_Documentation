# Aperçu standard

L’aperçu standard est l’affichage lisible par défaut d’une facture XRechnung. Il permet de vérifier le contenu de la facture XML, par exemple les parties, les lignes, la ventilation de la TVA et le total, sans lire le XML. L’affichage est produit par le fichier **Preview** (XSLT) du format XRechnung ; voir le [guide de Preview](../edi/edi-preview-file-guide.md) pour savoir comment le modifier et la [configuration de XRechnung](configuration.md) pour savoir où le trouver.

<figure><img src="../../../../../../.gitbook/assets/image (320).png" alt="Aperçu standard XRechnung d’une facture d’exemple de Vendor AG à Buyer GmbH avec trois lignes, ventilation de la TVA et total de 951,50 EUR"><figcaption>Aperçu standard d’une facture d’exemple (noms d’entreprises fictifs).</figcaption></figure>

Fichier d’exemple pour tester l’aperçu :

{% file src="../../../../../../.gitbook/assets/Demo_Invoice_Preview.xml" %}
