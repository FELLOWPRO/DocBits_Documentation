# Configuration d'export pour le portail fournisseur

<figure><img src="../../../.gitbook/assets/prior-t014-fr.png" alt="Configuration d’export du portail fournisseur."><figcaption><p>Configuration d’export du portail fournisseur.</p></figcaption></figure>

## Vue d'ensemble

Lorsqu'un fournisseur s'inscrit ou modifie ses données dans le portail fournisseur, DocBits peut créer ou mettre à jour le fournisseur dans votre système ERP. La **configuration d'export** définit comment : quel programme ERP est appelé, quel champ du portail va dans quel champ ERP, et quelles valeurs fixes ou calculées sont ajoutées. La configuration est un fichier JSON ; elle est donc généralement préparée par un consultant en intégration ou un administrateur DocBits qui connaît à la fois les champs du portail et les champs ERP. Les exemples de cette page utilisent les interfaces d'Infor ERP (programme `CRS620MI`).

Ouvrez-la dans **Paramètres → Supplier Settings → Export Configuration**. La page est disponible pour les administrateurs.

## Téléverser ou modifier la configuration

1. Ouvrez **Export Configuration**.
2. Dans le panneau de gauche, les sections **ION-Mapping File**, **IDM Mapping File** et **Supplier Details Mapping** disposent chacune d'un champ **URL**. Les deux premières permettent aussi de téléverser un fichier de mappage. Si un fichier a déjà été téléversé, un bouton **Download** permet de le récupérer.
3. La configuration JSON elle-même s'affiche dans l'éditeur à droite. Modifiez-la à cet endroit, ou remplacez-la par le modèle par défaut.
4. Sélectionnez **Save** pour appliquer la configuration.

Autres boutons de l'éditeur :

* **Use Default Template** remplace le contenu actuel par le modèle de configuration par défaut fourni par DocBits. Utilisez-le délibérément, car vos propres modifications dans l'éditeur sont remplacées.
* **Format** remet en forme le JSON afin qu'il soit plus facile à lire.

{% hint style="warning" %}
La configuration contrôle ce qui est écrit dans votre système ERP. Testez d'abord les modifications avec un fournisseur de test dans un environnement hors production, et conservez une copie de la configuration qui fonctionne avant de la modifier.
{% endhint %}

## Structure du fichier de configuration

Le fichier est une liste JSON. Chaque entrée est un mappage pour un programme ERP et définit les actions à exécuter, les champs à mapper et d'éventuelles conditions.

| Clé | Signification | Exemple |
| --- | --- | --- |
| `program` | Le programme ERP auquel s'applique le mappage. | `"program": "CRS620MI"` |
| `actions` | Les actions ERP utilisées pour ajouter et pour mettre à jour un enregistrement. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | La liste des mappages de champs. | Voir ci-dessous. |
| `loop_on` | Répète le mappage pour chaque élément d'une liste des données du portail, par exemple chaque adresse ou chaque référence de contact. | `"loop_on": "address_details"` |

### Entrées de mappage de champs

| Clé | Signification |
| --- | --- |
| `erp_field_name` | Le nom du champ dans le système ERP. |
| `value_field_name` | Le nom du champ correspondant dans le portail fournisseur. |
| `main_value_field` | Un champ de l'enregistrement fournisseur principal, utilisé à l'intérieur d'une boucle. |
| `value` | Une valeur fixe, utilisée lorsqu'il n'existe pas de champ du portail. |
| `if_conditions` | Conditions facultatives qui modifient la valeur en fonction d'un champ du portail. |
| `value_field_calculated` | Une valeur calculée à l'exécution, par exemple `now()` pour la date du jour. |
| `mapping_field_name` et `mapping_list` | Traduisent une valeur du portail en valeur ERP à l'aide d'une liste. |

Exemples :

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Une valeur fixe qui change selon le groupe de fournisseurs (`SUTY` vaut `0`, mais `5` pour le groupe `FRT`) :

```json
{
    "erp_field_name": "SUTY",
    "value": "0",
    "if_conditions": [{
        "field_name": "supplier_group",
        "field_value": "FRT",
        "then_value": "5"
    }]
}
```

Une valeur calculée :

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Une valeur traduite à l'aide d'une liste :

```json
{
    "erp_field_name": "RFID",
    "mapping_field_name": "reference_type",
    "mapping_list": {
        "10": "PURCHASING",
        "15": "DLVRY PHN#",
        "20": "COA",
        "25": "QA",
        "30": "FINANCE",
        "35": "SALES"
    }
}
```

## Ce que fait l'exemple complet ci-dessous

| Mappage | Actions ERP | Données du portail utilisées |
| --- | --- | --- |
| Fournisseur | `AddSupplier`, `UpdSupplier` | Numéro de fournisseur (`SUNO`), nom (`SUNM`), pays (`CSCD`), numéro fiscal (`TINO`), plus des valeurs fixes et conditionnelles. |
| Adresses (`loop_on: address_details`) | `AddAddress` pour l'ajout et la mise à jour | Numéro de fournisseur, adresse (`ADR1`), ville (`TOWN`), code postal (`PONO`) ; la date de début est calculée avec `now()`. |
| Références (`loop_on: reference_details`) | `AddSupplierRef` pour l'ajout et la mise à jour | Numéro de fournisseur, type de référence, nom, téléphone et e-mail ; le type de référence est traduit à l'aide d'une liste. |

## Exemple complet

```json
[{
    "program": "CRS620MI",
    "actions": {
        "add": "AddSupplier",
        "update": "UpdSupplier"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "value_field_name": "supplier_number"
    }, {
        "erp_field_name": "SUNM",
        "value_field_name": "name"
    }, {
        "erp_field_name": "SUTY",
        "value": "0",
        "if_conditions": [{
            "field_name": "supplier_group",
            "field_value": "FRT",
            "then_value": "5"
        }]
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }, {
        "erp_field_name": "DTFM",
        "value_field_name": "date_format"
    }, {
        "erp_field_name": "ORTY",
        "value": "F20"
    }, {
        "erp_field_name": "DT4T",
        "value": "1"
    }, {
        "erp_field_name": "DTCD",
        "value": "2"
    }, {
        "erp_field_name": "CUCD",
        "value_field_name": "currency"
    }, {
        "erp_field_name": "TINO",
        "value_field_name": "tax_id"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "supplier_phone"
    }, {
        "erp_field_name": "CRTP",
        "value": "1"
    }, {
        "erp_field_name": "ATPR",
        "value": "1"
    }, {
        "erp_field_name": "SUCL",
        "value_field_name": "supplier_group"
    }, {
        "erp_field_name": "LNCD",
        "value_field_name": "language"
    }, {
        "erp_field_name": "CONO",
        "value": "100"
    }, {
        "erp_field_name": "TEDL",
        "value": "FOB"
    }, {
        "erp_field_name": "TEPY",
        "value_field_name": "payment_term"
    }, {
        "erp_field_name": "TEPA",
        "value": "001"
    }, {
        "erp_field_name": "PYME",
        "value": "CRP"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "address_details",
    "actions": {
        "add": "AddAddress",
        "update": "AddAddress"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "ADTE",
        "value_field_name": "address_type"
    }, {
        "erp_field_name": "ADID",
        "value_field_name": "address_type",
        "if_conditions": [{
            "field_name": "address_type",
            "field_value": "10",
            "then_value": ""
        }]
    }, {
        "erp_field_name": "STDT",
        "value_field_calculated": "now()"
    }, {
        "erp_field_name": "ADR1",
        "value_field_name": "address"
    }, {
        "erp_field_name": "TOWN",
        "value_field_name": "city"
    }, {
        "erp_field_name": "ECAR",
        "value_field_name": "state"
    }, {
        "erp_field_name": "PONO",
        "value_field_name": "postal_code"
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "reference_details",
    "actions": {
        "add": "AddSupplierRef",
        "update": "AddSupplierRef"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "RFTY",
        "value_field_name": "reference_type"
    }, {
        "erp_field_name": "RFID",
        "mapping_field_name": "reference_type",
        "mapping_list": {
            "10": "PURCHASING",
            "15": "DLVRY PHN#",
            "20": "COA",
            "25": "QA",
            "30": "FINANCE",
            "35": "SALES"
        }
    }, {
        "erp_field_name": "YRE1",
        "value_field_name": "reference_name"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "telephone_no"
    }, {
        "erp_field_name": "EMAL",
        "value_field_name": "email_address"
    }]
}]
```

**Guides associés** · [Paramètres du Fournisseur](README.md)
