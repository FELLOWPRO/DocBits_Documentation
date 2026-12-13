# Fournisseurs et bons de commande

## **Point de connexion**

Vous devrez créer le point de connexion API DocBits afin de pouvoir créer le flux de données par la suite.

Tout d'abord, dans InforOS, accédez à ION Desk → Connect → Connection Points

![Navigation d'ION Desk avec le groupe Connect déployé et les entrées Data Flows, API Flows, Mappings, Connection Points et File Templates](https://lh7-us.googleusercontent.com/852EogukgFvteFTdg6_a6MPLaBUUqDw1J4x4H2q9BMjaVzZIGlpASC_fImhvAxe-nPBvIvOPFTI0oG8D3RlkAHiFDbLsVrsjaJMD1B5otXyIzPDkvoJvrj-JvMEHao73jgcZ5aKLAP4fCpkP7XV08JE)

Une fois sur cet écran, vous devrez créer un nouveau point de connexion.

![Page Connection Points d'ION Desk avec le groupe Connect ouvert dans la navigation et le fil d'Ariane Home et Connection Points](https://lh7-us.googleusercontent.com/eh1NyUDTS0k-59ePv89PjZpfh5IT0iyFPoV5M9xmo3fmai-Iz0ptQFXgI9onZM-sTICHii32MkAw22AhZZAT5iKs_Hjw3_NDT49XG_KRONAvyK4OuL-bX667F9UGr-juckRmcE2hATOkSQ5x8QlugxU)

**Sélectionnez API**

Donnez au point de connexion un nom et une description qui en décrivent la nature et l'environnement. Dans l'onglet Connection, importez le compte de service que vous avez créé pour l'environnement avec lequel vous travaillez.

![Boîte de dialogue API Connection Point DocBits-DEV-Demo-Import avec les onglets Usage, Connection et Documents, le nom DocBits-DEV-Demo-Import, l'entrée d'authentification DocBits-DEV-Demo-Import Service Account et le Logical ID infor.api.docbits-dev-demo-import](https://lh7-us.googleusercontent.com/WZKJSckXWzztmEHmySnz6oDSbgFDvPmxku48HCiDJn7O1vTUcpUBYnwDHMT_Ja8aSGd8sFm-YQQYzyn5DnYLw77PQeFwTxcOV6C9aPWHyj2VofevH4S6ciyduIUy5YaNvmuNV6WgVJKOZ89_6oJjuq0)

Passez ensuite à l'onglet Documents. Vous devrez ajouter les BOD suivants au point de connexion.

![Onglet Documents du point de connexion avec les lignes Ack-SupplierInvoice, Sync.PurchaseOrder et Sync.ReceiveDelivery, chacune avec la direction In et le BOD du même nom](https://lh7-us.googleusercontent.com/3Q4XIpxXLixaDqXhh7CRKPl0yUwBce34CqLfw0BGS1UFXsvFIaxD6XelEgbnwfYFUCa5En-C1oAZR74C4lQ15as_M7JIQ20Nf9ZVmrVK8zCGuLS2YtphX4bgQ5uOwS2-MJLLZvsflDC31XLrTZzTKCg)

* Ack-SupplierInvoice

Ce BOD sert à signaler à DocBits qu'une erreur s'est produite dans Infor. La configuration de ces deux BOD doit ressembler à ce qui suit (le nom de l'appel d'API change pour chacun)

![Configuration du BOD avec les onglets Input Document, ION API, Request Parameters, Request Body et Settings et l'API Call Name Ack-SupplierInvoice](https://lh7-us.googleusercontent.com/vmcVsltij144O3NeysAS2YduFNds98X_VJOpn6v356vAZI3v10SO8-ZMBd7zWyBUJKR9-UMQgGcT2U34HdGgpQ8rhtbFxsmuhgwJ_K6qXbtu04AP67G8jrNwkdj32LCgAhy_m4tnFQJApQehnfX8w5Y)

* Sync.PurchaseOrder

La configuration de ce BOD doit ressembler à ce qui suit

![Configuration du BOD avec les onglets Input Document, ION API, Request Parameters, Request Body et Settings et les champs API Call Name Sync.PurchaseOrder, Product DocBits-DEV et l'opération POST CustomerApi/DocBits-DEV/prod/import/purchase_order_bod](https://lh7-us.googleusercontent.com/LPmOwFuzOnYNjwcKDfpI2S-IYJPKhjHYy4xKSUtB7EXSmPGfnG1lDfR-q6fdk4Uh9QBr-PIWjkpW3clbq31z8BP4_CGgoryKguS4GhR44gCG8xt6FJxRvqV-1i5Ul_3-wFjmiroYcchb5Ou5wBA0DF0)

* Sync.ReceiveDelivery

La configuration de ce BOD doit ressembler à ce qui suit

![Configuration du BOD avec les onglets Input Document, ION API, Request Parameters, Request Body et Settings et l'API Call Name Sync.ReceiveDelivery](https://lh7-us.googleusercontent.com/75TPWASsqnzrWdeoyHZ4T23Zm5DbctQLOZKVe4N05ni32ecs0kZmBAihWnr7j0J7TisLvF2lncmUbEGGF9dKz8glVcRe7pmCvmEx8TMTesh0zGeewNpveNIsQqw-gkHvcITTF4a067MhoMgY8Jp6Prc)

Une fois ces BOD configurés, vous pouvez enregistrer le point de connexion en cliquant sur l'icône située à droite du bouton Retour.

## **Flux de données**

Le flux de données doit ressembler à ce qui suit

![Flux de données dans ION Desk avec un nœud de point de connexion DocBits à gauche et le nœud End à droite](https://lh7-us.googleusercontent.com/yhSunSyXrzx2Q0VIulIa6b989LxG36g5-kyYXGwniU0okKb3cJWDe65GYhpOfkHWTYJR4xdT85Us2Ba7tHhoJsE51I-g-82ZQ2bRM5zkgF5VmaRSno8M5bfhMCbUAw4-xx5oEudkqZWYoeIUUYhJPDU)

(La présence de plusieurs API DocBits s'explique par le fait que chaque connexion représente un environnement différent ; selon le nombre d'environnements dont vous disposez, votre flux de données peut donc différer légèrement.)

Pour les besoins de cette explication, nous prendrons l'exemple de quatre environnements distincts.

### **LN**

Le début du flux de données est constitué de votre application LN.

### **API DocBits**

Ajoutez ici une application et sélectionnez la ou les API DocBits que vous avez créées précédemment.

### **Fichiers**

La configuration doit ressembler à ce qui suit

![Détail du flux de données avec le nœud DocBits DocBits-DEV-P, les marqueurs Start et Ende et un deuxième nœud DocBits au centre, et le panneau Dokumente avec Sync.PurchaseOrder, Sync.ReceiveDelivery, Sync.RemitToPartyMaster et Sync.SupplierPartyMaster](https://lh7-us.googleusercontent.com/OEG6wQFd9LT6J_Ttcsdj7GgM2bTxrS-dpO2EbcVx4vGH1NLtZyaRTbYnr4-SDIWL2hk1zeVGr3bjuebNmwAMEx0S0U7xmNGztp-8HVjRLYyc-3lbQBL8lDU_TahhNxBugX_Bnu3QjZsKHX0Pafae-zU)

## **Déclenchement des BOD LN**

Une fois toutes les étapes ci-dessus terminées, vous devrez accéder à Infor LN et déclencher les BOD afin que les différentes données de base nécessaires pour les fournisseurs et les bons de commande arrivent dans DocBits.

![Page d'accueil d'Infor LN avec le panneau des favoris à gauche et les tuiles des commandes, factures et ordres d'entreposage](https://lh7-us.googleusercontent.com/b6IsSx-x5Ri0cfYU9TTpgipqsoCkDPTxXdKoMBPaumyaopp-NRAJhoNnBfksnVVdz9Y26M0KlfdcKP4S1n_PjcTYKIu3MbVMQIfuIaTYYAL2ctyYsp29mEOrVh2TxmLPkUofeqJQ8nvBQbTOwj0-V0Y)

### **PurchaseOrder**

Dans le menu ci-dessus, onglet de gauche, sélectionnez Common → BOD-Messaging → Publish BODs → Publish Order Management Transactional Data

Sélectionnez l'onglet PurchaseOrder et cochez la case.

![Boîte de dialogue Publish Order Management Transactional Data avec les boutons PROCESS, CLOSE, SELECT ALL et CLEAR ALL, l'onglet PurchaseOrder sélectionné et l'arborescence à gauche avec BOD Messaging et Publish BODs déployés](https://lh7-us.googleusercontent.com/UJlicSuDjbEVtr_pzOeqkP8kkiBJIdAgzPK46FlhubqIIHiaJRYp27B__08e9IcNHdcctrBeBfZ6vFPQI3Xf3duL6R2Hu-iaL9dY7hANmy8ukiL61CTxcel0jd_66GAySp3dC1ptYKBaqLqaP1TwJco)

### **Fournisseurs**

Depuis la page d'accueil de LN, dans l'onglet de menu de gauche, accédez à Common → BOD-Messaging → Publish BODs → Publish Logistics Master Data

Sélectionnez l'onglet PartyMaster et cochez la case Supplier → Buy-from ou SupplierPartyMaster.

![Boîte de dialogue Publish Logistic Master Data avec les boutons PROCESS, CLOSE, SELECT ALL et CLEAR ALL, l'onglet PartyMaster sélectionné et la grille avec les colonnes Supplier, Buy-from PartyMaster, Pay-to PartyMaster, Pay-from PartyMaster et Remit-to PartyMaster](https://lh7-us.googleusercontent.com/KY_cFaUegEZmqAlcsBLVOTaxKOkkBkMeaQUbv996H946oOa-jvxB3lDqrkWV-17elt0mZDGews6Lr_6ojbFXtReDnV1PmqzwLXfE-IX5fKJr2IeJkAdnf1R9Sk5WYoxOLGolgo2MPQ3SNeoPnQ-ysy0)

### **Déclenchement des BOD**

Une fois tous les BOD à publier correctement cochés, sélectionnez l'onglet Options.

Les options suivantes doivent être sélectionnées.

![Boîte de dialogue Publish Logistic Master Data avec le sélecteur Mode, la section Selection Range avec la société 0051 et la section BOD Messaging Settings](https://lh7-us.googleusercontent.com/7KpYALL1XL0pqWLRCPFng8-WT8IWI4o9lEtrp2zAN5bOBnYdz-6EHfAPc_StaY9raJTWbfrksra9UUxyQAQdtg4nOZggpHox3AV3C_cL9xhDAdHV4n79yyCfbyGH2NmS30fQGfsLTe_4_tXKy54nI8U)

Cela fait, cliquez sur le bouton PROCESS et les BOD seront déclenchés. Un message s'affiche à l'écran pour vous informer que les BOD ont été déclenchés.

![Boîte de dialogue Publish Logistic Master Data avec les cases Show Verb, Logical IDxs, Use ProcessSync Verb et Logging dans la section BOD Messaging Settings et les boutons PROCESS, CLOSE, SELECT ALL et CLEAR ALL](https://lh7-us.googleusercontent.com/BPX5vIBHIFv641srJPwW-19Dx1N1T2QnadGwVMQu-6pBZUxnUdOjdY1olMqorIyN_oeTBqz_1knMoYsSxEA-_NtGVx_j9dBixvOfic8rKJDT91tYqwSSLNpk8YkMW8ndelpH9_fzrTZUCMs_vnoxbvM)

Si l'opération a réussi, les tables Supplier et Purchase Order doivent maintenant être disponibles sous Settings → Master Data Lookup.

\\

**Guides associés** · [LN](../README.md) · [Mappage des champs](../../field-mappings.md)
