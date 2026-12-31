# Exporter les codes de taxe vers LN

## **Vue d'ensemble :**

\
Ce guide vous accompagnera dans le processus de configuration pour garantir que les codes de taxe sont correctement exportés de DocBits vers LN.

## **Codes de taxe uniques**

### **Étape 1 : Configurer la liste de valeurs**

1.  Allez dans **Paramètres → Traitement des documents → Listes de valeurs**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-fr.png" alt="Listes de valeurs dans DocBits. Les noms propres à l’organisation sont masqués."><figcaption><p>Listes de valeurs dans DocBits. Les noms propres à l’organisation sont masqués.</p></figcaption></figure>
2.  Cliquez sur **Nouveau**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-fr.png" alt="Bouton Nouveau au-dessus des listes de valeurs"><figcaption><p>Sélectionnez « Nouveau » pour créer une liste de valeurs.</p></figcaption></figure>
3.  Créez une liste avec le nom `Tax_Country` et cliquez sur **Enregistrer**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-fr.png" alt="Fenêtre Créer une nouvelle liste avec le nom Tax_Country" width="375"><figcaption><p>Créez la liste Tax_Country pour les codes de pays utilisés dans LN.</p></figcaption></figure>
4.  Créez les trois listes supplémentaires suivantes :

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-fr.png" alt="Création de la liste Tax_Code_Full"><figcaption><p>Enregistrez les codes de taxe au taux normal dans Tax_Code_Full.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-fr.png" alt="Création de la liste Tax_Code_Reduced"><figcaption><p>Créez Tax_Code_Reduced pour les codes de taxe au taux réduit.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-fr.png" alt="Création de la liste Tax_Code_Free"><figcaption><p>Créez Tax_Code_Free pour les codes d’exonération.</p></figcaption></figure></div>
5.  Cliquez sur l'une des listes nouvellement créées pour l'ouvrir. Ensuite, appuyez sur le bouton **Add Row** pour ajouter une nouvelle ligne.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Saisissez les valeurs utilisées dans **LN**, puis sélectionnez **Enregistrer**.

    * Si vous avez plusieurs valeurs, cliquez à nouveau sur **Add Row** pour chaque valeur supplémentaire.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-fr.png" alt="Fenêtre de création de valeurs avec le code DE dans le champ Valeur"><figcaption><p>Saisissez le code du pays tel qu’il apparaît dans LN. Dans cet exemple, DE désigne l’Allemagne.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-fr.png" alt="Formulaire de création d’une valeur avec sous-organisation, synonymes et traductions. La langue choisie concerne la traduction de la valeur. Aucune valeur n’a été saisie ni enregistrée."><figcaption><p>Formulaire de création d’une valeur avec sous-organisation, synonymes et traductions. La langue choisie concerne la traduction de la valeur. Aucune valeur n’a été saisie ni enregistrée.</p></figcaption></figure></div>

    * **NOTE:** Vous pouvez trouver les codes de taxe dans LN sous : **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Étape 2 : Ajouter des champs dans DocBits**

1.  Naviguez vers **Paramètres → Traitement des documents → Types de documents**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-fr.png" alt="Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié."><figcaption><p>Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié.</p></figcaption></figure>
2.  Ouvrez l’onglet **Champs** du type de document à modifier.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-fr.png" alt="Onglet Champs du type de document Facture"><figcaption><p>Ouvrez « Champs » pour configurer les données fiscales de la facture.</p></figcaption></figure>
3.  Sous **Tax Rates & Amounts**, créez six nouveaux champs comme suit :

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-fr.png" alt="Liste des champs de taxe du type de document Facture"><figcaption><p>Vérifiez quels champs existent déjà avant d’ajouter ceux qui manquent.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-fr.png" alt="Champ tax_country associé à la liste Tax_Country"><figcaption><p>Sélectionnez Tax_Country pour choisir le pays de taxation au taux normal.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-fr.png" alt="Champ tax_country_2 associé à la liste Tax_Country"><figcaption><p>Utilisez la même liste de pays pour le taux réduit.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-fr.png" alt="Champ tax_country_3 associé à la liste Tax_Country"><figcaption><p>Utilisez également Tax_Country pour les opérations exonérées.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-fr.png" alt="Champ tax_code_without_country associé à la liste Tax_Code_Full"><figcaption><p>Sélectionnez Tax_Code_Full pour les codes de taxe au taux normal.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-fr.png" alt="Champ tax_code_without_country_2 associé à la liste Tax_Code_Reduced"><figcaption><p>Sélectionnez Tax_Code_Reduced pour les codes de taxe au taux réduit.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Après avoir enregistré chaque champ, cliquez sur **Save Settings** pour appliquer les modifications.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Étape 3 : Modifier la mise en page**

1.  Allez dans **Paramètres → Traitement des documents → Types de documents**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-fr.png" alt="Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié."><figcaption><p>Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié.</p></figcaption></figure>
2.  Ouvrez l’onglet **Plans** du type de document à modifier.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-fr.png" alt="Onglet Plans du type de document Facture"><figcaption><p>Ouvrez « Plans » pour modifier la disposition des champs de taxe.</p></figcaption></figure>
3.  Sélectionnez le **Document Origin** approprié pour lequel vous souhaitez appliquer les codes de taxe

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Faites défiler jusqu'à la section **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Développez le menu déroulant **Form Elements**.
6.  Dans la section **Tax Details**, utilisez le **Horizontal Separator Tool**. Faites-le glisser et déposez-le entre les sous-sections de la section fiscale pour les séparer clairement et réduire la confusion.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Développez le menu déroulant **Form Fields**.
8.  Recherchez **Tax Country** et faites glisser et déposez le champ dans sa zone correspondante.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Recherchez **Tax Code** et faites glisser et déposez le champ dans sa zone correspondante.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Enregistrez le modèle.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Étape 4 : Vérifiez que tout a fonctionné

Après avoir téléversé un nouveau document dans DocBits avec les paramètres de document corrects sélectionnés, vous devriez maintenant pouvoir sélectionner les codes de taxe que vous avez ajoutés aux listes à l'étape 1.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Code de taxe multiple

### **Étape 1 : Configurer la liste de valeurs**

1.  Allez dans **Paramètres → Traitement des documents → Listes de valeurs**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-fr.png" alt="Listes de valeurs dans DocBits. Les noms propres à l’organisation sont masqués."><figcaption><p>Listes de valeurs dans DocBits. Les noms propres à l’organisation sont masqués.</p></figcaption></figure>
2.  Cliquez sur **Nouveau**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-fr.png" alt="Bouton Nouveau au-dessus des listes de valeurs"><figcaption><p>Sélectionnez « Nouveau » pour créer une liste de valeurs.</p></figcaption></figure>
3.  Créez une liste avec le nom `Tax_Country` et cliquez sur **Enregistrer**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-fr.png" alt="Fenêtre Créer une nouvelle liste avec le nom Tax_Country" width="375"><figcaption><p>Créez la liste Tax_Country pour les codes de pays utilisés dans LN.</p></figcaption></figure>
4.  Créez les trois listes supplémentaires suivantes :

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-fr.png" alt="Création de la liste Tax_Code_Full"><figcaption><p>Enregistrez les codes de taxe au taux normal dans Tax_Code_Full.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-fr.png" alt="Création de la liste Tax_Code_Reduced"><figcaption><p>Créez Tax_Code_Reduced pour les codes de taxe au taux réduit.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-fr.png" alt="Création de la liste Tax_Code_Free"><figcaption><p>Créez Tax_Code_Free pour les codes d’exonération.</p></figcaption></figure></div>
5.  Cliquez sur l'une des listes nouvellement créées pour l'ouvrir. Ensuite, appuyez sur le bouton **Add Row** pour ajouter une nouvelle ligne.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Saisissez les valeurs utilisées dans **LN**, puis sélectionnez **Enregistrer**.

    * Si vous avez plusieurs valeurs, cliquez à nouveau sur **Add Row** pour chaque valeur supplémentaire.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-fr.png" alt="Fenêtre de création de valeurs avec le code DE dans le champ Valeur"><figcaption><p>Saisissez le code du pays tel qu’il apparaît dans LN. Dans cet exemple, DE désigne l’Allemagne.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-fr.png" alt="Formulaire de création d’une valeur avec sous-organisation, synonymes et traductions. La langue choisie concerne la traduction de la valeur. Aucune valeur n’a été saisie ni enregistrée."><figcaption><p>Formulaire de création d’une valeur avec sous-organisation, synonymes et traductions. La langue choisie concerne la traduction de la valeur. Aucune valeur n’a été saisie ni enregistrée.</p></figcaption></figure></div>

    * **NOTE:** Vous pouvez trouver les codes de taxe dans LN sous : **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Étape 2 : Ajouter des champs dans DocBits**

1.  Naviguez vers **Paramètres → Traitement des documents → Types de documents**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-fr.png" alt="Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié."><figcaption><p>Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié.</p></figcaption></figure>
2.  Ouvrez l’onglet **Champs** du type de document à modifier.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-fr.png" alt="Onglet Champs du type de document Facture"><figcaption><p>Ouvrez « Champs » pour configurer les données fiscales de la facture.</p></figcaption></figure>
3.  Sous **Tax Rates & Amounts**, créez six nouveaux champs comme suit :

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-fr.png" alt="Liste des champs de taxe du type de document Facture"><figcaption><p>Vérifiez quels champs existent déjà avant d’ajouter ceux qui manquent.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-fr.png" alt="Champ tax_country associé à la liste Tax_Country"><figcaption><p>Sélectionnez Tax_Country pour choisir le pays de taxation au taux normal.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-fr.png" alt="Champ tax_country_2 associé à la liste Tax_Country"><figcaption><p>Utilisez la même liste de pays pour le taux réduit.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-fr.png" alt="Champ tax_country_3 associé à la liste Tax_Country"><figcaption><p>Utilisez également Tax_Country pour les opérations exonérées.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-fr.png" alt="Champ tax_code_without_country associé à la liste Tax_Code_Full"><figcaption><p>Sélectionnez Tax_Code_Full pour les codes de taxe au taux normal.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-fr.png" alt="Champ tax_code_without_country_2 associé à la liste Tax_Code_Reduced"><figcaption><p>Sélectionnez Tax_Code_Reduced pour les codes de taxe au taux réduit.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Après avoir enregistré chaque champ, cliquez sur **Save Settings** pour appliquer les modifications.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Étape 3 : Modifier la mise en page**

1.  Allez dans **Paramètres → Traitement des documents → Types de documents**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-fr.png" alt="Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié."><figcaption><p>Sélectionnez les champs du type de document concerné. Aucun interrupteur n’a été modifié.</p></figcaption></figure>
2.  Ouvrez l’onglet **Plans** du type de document à modifier.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-fr.png" alt="Onglet Plans du type de document Facture"><figcaption><p>Ouvrez « Plans » pour modifier la disposition des champs de taxe.</p></figcaption></figure>
3.  Sélectionnez le **Document Origin** approprié pour lequel vous souhaitez appliquer les codes de taxe

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Faites défiler jusqu'à la section **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Développez le menu déroulant **Form Elements**.
6.  Dans la section Tax Details, utilisez l'outil **Sub Group**. Faites-le glisser et déposez-le à côté d'un champ existant

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Pour nommer votre sous-groupe, cliquez sur le sous-groupe et saisissez le nom souhaité dans le champ **Label**.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Faites glisser et déposez les champs qui correspondent à ce groupe dans le champ **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Développez le menu déroulant **Fields**.
10. Recherchez **Tax** et faites glisser et déposez les champs respectifs, tels que **Tax Country** et **Tax Code**, dans le sous-groupe correspondant.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Répétez les étapes 5 à 10 2 fois pour atteindre l'état suivant :

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Enregistrez le modèle.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Étape 4 : Vérifiez que tout a fonctionné et les changements résultants

Après avoir téléversé un nouveau document dans DocBits avec les paramètres de document corrects sélectionnés, vous serez en mesure de sélectionner les codes de taxe que vous avez ajoutés à l'étape 1 et d'ajouter plusieurs codes de taxe configurés à l'étape 3.

* Le document commencera par trois sections distinctes : une pour les montants au taux normal, une pour les montants au taux réduit et une pour les montants sans taxe.
* Cliquer sur le bouton plus dans une section créera un duplicata, permettant plusieurs soumissions au taux de taxe sélectionné.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* Les sections peuvent être supprimées en cliquant sur le bouton de suppression.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* Les montants totaux seront calculés comme une somme de toutes les sections
* La validation du montant total sera modifiée en fonction de toutes les sections de taxe
* Les scripts pour les nouvelles sections ne peuvent être appliqués qu'une fois que des champs ont été ajoutés à la vue.

### Remarque pour LN :

Dans **LN**, la position USt sera remplie en fonction du numéro de position de la liste déroulante Tax Code/Tax Country. Seul le numéro de position sera envoyé à l'exportation.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Mappage d'exportation**

Pour lier la ligne de taxe à la ligne de coût :

1. Ajoutez `TaxLine` à la liste **InvoiceCostFields**.
2. Ajoutez l'entrée suivante, en suivant l'exemple ci-dessous:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Guides associés** · [Intégration avec Infor LN](README.md) · [Export vers Infor](../README.md)
