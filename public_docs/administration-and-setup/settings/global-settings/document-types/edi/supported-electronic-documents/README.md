---
description: "Identifiez la famille eDocs configurée, sa syntaxe, sa version et son profil avant de tester le traitement des documents."
---

# Formats eDocs, versions et guides par pays

Les factures électroniques arrivent sous de nombreux formats. Cette page et les guides par pays vous aident à savoir si DocBits dispose d’une configuration pour le format que vous recevez, quelles versions sont disponibles et où les trouver dans les paramètres. Partez du document source et du guide du pays correspondant. Le nom d’un pays ne suffit pas à identifier un format de fichier.

{% hint style="info" %}
Les guides décrivent les règles et composants de configuration disponibles, sans certifier chaque fichier, exigence légale ou déploiement en production. Votre organisation peut remplacer les valeurs par défaut.
{% endhint %}

## Bien lire la matrice de prise en charge

Un format possède quatre propriétés indépendantes. Exemples :

* **Famille :** le format de document électronique, par exemple XRechnung, Factur-X, KSeF ou CFDI.
* **Syntaxe :** le contenu réel, par exemple du XML CII, du XML UBL ou un PDF avec XML intégré. Un PDF numérisé, un export JSON ou une image QR ne constitue pas un contenu XML équivalent.
* **Version :** la publication ou la version de schéma déclarée, par exemple 3.0.2 pour XRechnung. Un libellé générique de famille ne démontre pas la prise en charge de toutes les versions.
* **Profil :** un sous-ensemble métier ou de données, par exemple BASIC, EN16931, EXTENDED ou l’autofacturation. Un profil n’est pas une version de publication.

Chaque format des guides par pays est présenté avec ses **composants**. Chaque composant est une étape de configuration distincte :

| Composant | Rôle |
| --- | --- |
| Reconnaissance | DocBits identifie le fichier comme ce format et ce document métier. |
| Transformation | Convertit le XML source en arborescence XML structurée. |
| Aperçu | Définit la vue lisible du document. |
| Chemins d’extraction | Renseigne les champs DocBits et les colonnes de tableau à partir du XML transformé. |

Un profil configuré ne possède pas nécessairement sa propre règle de reconnaissance. Le type de document indiqué dans un guide par pays est le type sous lequel la configuration est recherchée ; une transformation peut tout de même classer un avoir via un mappage de facture, testez donc un avoir et vérifiez le type enregistré. Le rendu ou l’extraction d’un fichier ne vérifie pas non plus, à lui seul, toutes les règles légales, les signatures, la validation fiscale ou la transmission réseau.

## Remarques importantes

* Les entrées du catalogue décrivent la configuration disponible. Vérifiez les règles effectives dans votre organisation et testez des fichiers source représentatifs avant de vous fier à un format.
* Le traitement des fichiers, la validation légale et la transmission réseau nécessitent des vérifications distinctes.
* **Chorus Pro** est une plateforme de transmission. Le traitement de XML Factur-X ou Peppol n’établit ni la connectivité avec Chorus Pro ni la validation fiscale. Confirmez séparément le connecteur, l’environnement et le processus de transmission requis.
* Pour une exigence supplémentaire, conservez un échantillon d’origine et identifiez son format, sa syntaxe, sa version, son profil et son type de document métier. Comparez-le avec le guide du pays, puis testez l’extraction et l’export requis dans votre organisation.
* Références de version : [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Guides par pays

Le tableau renvoie au guide de chaque pays ou région et à un guide international. Chaque guide présente les libellés exacts des formats tels qu’ils apparaissent dans DocBits, les types de documents et les composants disponibles.

| Pays / région | Familles et périmètre des versions |
| --- | --- |
| [Autriche](austria.md) | ebInterface 4.3, 5.0, 6.0 et 6.1 possèdent des entrées distinctes. |
| [Danemark](denmark.md) | OIOUBL 2.1 est l’entrée danoise nommée. |
| [Finlande](finland.md) | Finvoice 1.3, 2.0, 2.01 et 3.0 possèdent des entrées distinctes. TEAPPSXML est une autre famille. |
| [France](france.md) | Factur-X possède des entrées génériques et propres à certaines publications, notamment 1.0.05, 1.08 et 1.09. VRBL FR CIUS 1.0 est distinct. |
| [Allemagne](germany.md) | XRechnung possède treize libellés de version de 1.0 à 3.0.2, chacun en CII et en UBL. ZUGFeRD comprend des profils historiques et des entrées 2.5 CII et UBL. |
| [Italie](italy.md) | FatturaPA est la famille italienne configurée. |
| [Pays-Bas](netherlands.md) | SI-UBL 2.0 possède une entrée dédiée. |
| [Norvège](norway.md) | EHF Invoice 3.0 figure aux côtés d’EHF Order, Order Response et Despatch Advice. |
| [Pologne](poland.md) | KSeF possède des entrées génériques, FA2 et FA3. |
| [Slovénie](slovenia.md) | e-SLOG 1.6 et 2.0 possèdent des entrées distinctes. |
| [Espagne](spain.md) | Facturae possède des entrées génériques, 3.2, 3.2.1 et 3.2.2. |
| [Suède](sweden.md) | Svefaktura 1.0 est l’entrée suédoise nommée. |
| [Australie](australia.md) | PINT A-NZ possède des entrées de règles de facture et d’avoir partagées avec la Nouvelle-Zélande. |
| [Nouvelle-Zélande](new-zealand.md) | PINT A-NZ possède des entrées de règles de facture et d’avoir partagées avec l’Australie. |
| [Inde](india.md) | India GST E-Invoice et GST CreditNote possèdent des entrées distinctes. |
| [Indonésie](indonesia.md) | Indonesia E-Faktur est la famille configurée. |
| [Chine](china.md) | Le catalogue comprend Fapiao, E-Fapiao, General VAT Invoice et Special VAT Invoice. |
| [Japon](japan.md) | JP PINT et JP PINT Self-Billing possèdent des entrées distinctes. |
| [Corée du Sud](korea.md) | Korea E-Tax Invoice et Korea NTS sont des familles configurées. |
| [Malaisie](malaysia.md) | MyInvois possède des entrées de règles de facture et d’avoir. |
| [Philippines](philippines.md) | Philippines EIS est la famille configurée. |
| [Singapour](singapore.md) | InvoiceNow possède des entrées de facture et d’avoir ; InvoiceNow SG est un autre libellé configuré. |
| [Taïwan](taiwan.md) | Taiwan eGUI est la famille configurée. |
| [Thaïlande](thailand.md) | Thailand E-Tax Invoice est la famille configurée. |
| [Viêt Nam](vietnam.md) | Vietnam E-Invoice est la famille configurée. |
| [Argentine](argentina.md) | Argentina AFIP et Factura Electronica sont des libellés configurés. |
| [Brésil](brazil.md) | Le Brésil possède des entrées NF-e, NFC-e, CT-e, NFS-e et SPED NFS-e. NFS-e comprend les versions 1.00 et 2.00 à 2.04 ; SPED comprend 1.00.02 et 1.01. |
| [Chili](chile.md) | Chile DTE possède des entrées de facture, d’avoir et de guide d’expédition. |
| [Colombie](colombia.md) | Colombia Factura Electronica et Documento Soporte possèdent des entrées distinctes. |
| Costa Rica | Aucune entrée de format spécifique au Costa Rica n’est configurée actuellement. Le traitement intégré actuel n’est pas confirmé : demandez au support de vérifier le mappage déployé et testez un fichier source représentatif avant la mise en production. |
| [Équateur](ecuador.md) | Ecuador SRI possède des entrées génériques, 1.0.0, 1.1.0, 2.0.0 et 2.1.0. La retenue à la source est un type de document distinct. |
| [Mexique](mexico.md) | Mexico CFDI 3.3 et 4.0 possèdent des entrées distinctes. |
| [Paraguay](paraguay.md) | Paraguay DTE, SIFEN et SIFEN 150 sont des libellés configurés. |
| [Pérou](peru.md) | Peru CPE possède des entrées génériques, UBL 2.0 et UBL 2.1. Factura Electronica est un autre libellé. |
| [Uruguay](uruguay.md) | Uruguay CFE possède des entrées génériques, 24 et 25. E-Factura et E-Nota Credito figurent également dans la liste. |
| [Kazakhstan](kazakhstan.md) | Kazakhstan ESF est la famille configurée. |
| [Arabie saoudite](saudi-arabia.md) | ZATCA Fatoorah, Reporting, Simplified et Tax Invoice possèdent des entrées distinctes. |
| [Turquie](turkey.md) | Turkey E-Fatura et E-Arsiv sont des familles configurées distinctes. |
| [Émirats arabes unis](united-arab-emirates.md) | UAE VAT Invoice est le libellé configuré. |
| [International](international.md) | Les entrées internationales comprennent Peppol BIS 3.0, UBL 2.1, CII pur, EDI, INVOIC02, cXML, OCI, BOD et SPS Commerce RSX 7.7.4. |

## Lire la matrice des composants sur les pages par pays

Chaque guide par pays liste les libellés exacts des formats, le type de document auquel ils s’appliquent et les composants de configuration existants :

* **C** = classification (reconnaît le fichier comme ce format), **T** = Transformation, **P** = Aperçu, **E** = Chemins d’extraction.
* Un tiret signifie que la vérification n’a pas signalé de composant dédié pour ce format et ce type de document exacts. Cela n’exclut pas un mappage partagé ou de repli. Vérifiez le mappage effectif avec un fichier représentatif avant de vous y fier.
* Le type de document est la clé de recherche de la règle (par exemple `INVOICE` ou `CREDIT_NOTE`). Il ne garantit pas le type de facture finalement enregistré : une transformation peut classer un avoir via un mappage `INVOICE`.

## Factur-X / ZUGFeRD : ne pas inventer de version de publication

Un Guideline ID CII harmonisé peut identifier une famille et un profil tout en partageant le même marqueur 1p0 entre plusieurs versions. Factur-X XMP Version 1.0 est un marqueur de schéma, et non une publication telle que 1.08 ou 1.09. Les métadonnées XMP de ZUGFeRD peuvent déclarer sa version. En l’absence de métadonnées faisant autorité, conservez le résultat de famille générique et confirmez le fichier d’origine avec l’émetteur.

MINIMUM et BASIC WL peuvent omettre des informations de lignes nécessaires aux traitements suivants. BASIC, EN16931/COMFORT et EXTENDED offrent des couvertures de données différentes. Un profil plus complet peut contenir des champs que votre correspondance d’extraction n’utilise pas. Vérifiez les champs requis à l’aide d’exemples réels.

## Vérifier un format dans votre organisation

1. Conservez le XML d’origine ou le PDF avec son XML intégré. Relevez l’espace de noms, le schéma ou l’identifiant de personnalisation, ainsi que la version et le profil déclarés.

2. Ouvrez **Paramètres → Traitement des documents → Types de documents**, sélectionnez le document métier concerné (par exemple **Invoice**) et ouvrez **E-Doc**. Recherchez le format exact de document électronique indiqué dans le guide.

3. Vérifiez la source Default ou Custom effectivement utilisée et sa version de configuration active. Examinez Transformation, Preview et Extraction Paths. Enregistrer un brouillon ne l’active pas.

4. Testez des fichiers source représentatifs pour chaque syntaxe, version et document métier dont vous avez besoin. Vérifiez les champs clés, les montants, les taxes, la classification facture/avoir et l’export ERP.

5. Confirmez séparément la politique de validation et le transport. Préservez les correspondances personnalisées et vérifiez les approbations ainsi que l’historique des exports avant de relancer des documents existants.

Pour les avoirs qui apparaissent comme des factures et pour l’activation sécurisée d’une modification, voir [Vérifications d’acceptation](../credit-note-recognized-as-invoice.md).

Pour examiner ou modifier des formats avec un assistant IA, voir [Configurer DocBits avec Claude ou Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Cette page couvre la connexion, les prompts à copier, les aperçus, les modifications versionnées, les contrôles et le retour arrière.
