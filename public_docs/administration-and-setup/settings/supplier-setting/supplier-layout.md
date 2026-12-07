# Configurer les formulaires fournisseurs

<figure><img src="../../../.gitbook/assets/supplier-layout-type-fr.png" alt="Choisir le public externe ou interne avant d’enregistrer une présentation."><figcaption><p>Choisir le public externe ou interne avant d’enregistrer une présentation.</p></figcaption></figure>

Les présentations fournisseurs définissent les formulaires externes et ceux du personnel interne. Elles ne modifient ni la facture imprimée ni l'apprentissage de son extraction. Vous devez avoir des droits administrateur et des besoins d'information définis pour chaque public.

En bref : utilisez la présentation fournisseurs pour décider quels champs un fournisseur renseigne lors de l'inscription et quels champs votre personnel voit dans la fiche fournisseur, et pour marquer chaque champ comme **Required**, **Read Only** ou **Hidden**.

Deux exemples :

* **Rendre un champ obligatoire.** Pour vous assurer que chaque nouveau fournisseur indique un numéro fiscal, ouvrez le champ dans **Supplier Fields**, activez **Required** et placez-le dans la présentation pour **Supplier User**.
* **Garder un champ en interne.** Pour stocker une valeur que seul votre personnel doit voir, comme une remarque interne, ajoutez le champ à la présentation **Supplier Management** et laissez-le hors de la présentation **Supplier User**, ou marquez-le **Hidden** à cet endroit.

## Choisir le public

1. Ouvrez **Paramètres → Supplier Settings → Supplier Layout**.
2. Examinez les présentations existantes et ouvrez la bonne avant d'en créer une autre.
3. Pour une nouvelle présentation, choisissez **Nouveau**, saisissez un **Title** explicite et sélectionnez **Document Name** : **Supplier User** pour les fournisseurs ou **Supplier Management** pour le personnel interne.
4. Enregistrez la définition, ouvrez sa présentation dans la liste et confirmez le public.

## Configurer champs et structure

1. Ouvrez **Supplier Fields**. Vérifiez titre, **ERP Field Name**, liste de valeurs et paramètres **Required**, **Read Only** et **Hidden**.
2. Choisissez **Create Field** pour une nouvelle définition. Indiquez nom, titre et type. Les sélections/recherches/options exigent la bonne liste de valeurs. Un fichier exige son type de document ; pour les autres champs, vérifiez le nom ERP.
3. Enregistrez les réglages corrects. Définition et disposition du formulaire sont des étapes distinctes.
4. Organisez groupes et champs via **Elements** et **Fields** dans la bonne présentation. Sélectionnez un élément et vérifiez ses **Properties** disponibles.
5. Donnez aux groupes des noms et titres valides. Ne masquez/verrouillez pas un champ obligatoire sans valeur existante ou processus adapté.
6. Enregistrez puis rouvrez la présentation. **Cancel** quitte l'éditeur. **Use default template** peut remplacer la disposition actuelle ; utilisez-le délibérément.

## Tester les deux vues

Avec un fournisseur fictif et un compte fournisseur de test, contrôlez séparément l'inscription du fournisseur et les Supplier Details internes : messages de champs obligatoires, valeurs sélectionnables, téléversements de fichiers et comportement des champs masqués/en lecture seule. L'enregistrement dans l'éditeur ne prouve ni inscription, ni approbation, ni export réussi.

Si un champ manque, vérifiez définition, paramètre masqué, présentation et public. Pour une valeur ERP absente, vérifiez aussi la correspondance d'exportation.

Voir [Portail fournisseurs](../../setup/supplier-portal/README.md), [Paramètres généraux des fournisseurs](supplier-general-settings.md) et [Autorisations fournisseur](supplier-permissions.md).
