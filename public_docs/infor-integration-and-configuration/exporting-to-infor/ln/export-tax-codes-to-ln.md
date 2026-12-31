# Exportar códigos fiscais para LN

## **Visão Geral:**

\
Este guia irá orientá-lo pelo processo de configuração para garantir que os códigos fiscais sejam exportados corretamente do DocBits para o LN.

## **Códigos Fiscais Únicos**

### **Passo 1: Configurar Lista de Valores**

1.  Acesse **Configurações → Processamento de documentos → Lista de Valores**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-en.png" alt="Value lists in DocBits; organization-specific list names are hidden."><figcaption><p>Listas de valores no DocBits; os nomes de lista específicos da organização estão ocultos.</p></figcaption></figure>
2.  Clique em **Novo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-pt.png" alt="Botão Novo acima das listas de valores existentes"><figcaption><p>Clique em Novo para criar uma lista de países ou de códigos fiscais.</p></figcaption></figure>
3.  Crie uma lista com o nome `Tax_Country` e clique em **Salvar**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-pt.png" alt="Janela de criação da lista Tax_Country" width="375"><figcaption><p>Digite Tax_Country e clique em Salvar. Adicione a essa lista os códigos dos países usados no LN.</p></figcaption></figure>
4.  Crie as três listas adicionais a seguir:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-pt.png" alt="Nova lista de valores com o nome Tax_Code_Full"><figcaption><p>Use Tax_Code_Full para os códigos fiscais da alíquota normal.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-pt.png" alt="Nova lista de valores com o nome Tax_Code_Reduced"><figcaption><p>Use Tax_Code_Reduced para os códigos fiscais da alíquota reduzida.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-pt.png" alt="Nova lista de valores com o nome Tax_Code_Free"><figcaption><p>Use Tax_Code_Free para os códigos de isenção de imposto.</p></figcaption></figure></div>
5.  Clique em uma das listas recém-criadas para abri-la. Em seguida, pressione o botão **Add Row** para adicionar uma nova linha.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Insira os valores do **LN** e clique em **Salvar**.

    * Se você tiver vários valores, clique em **Add Row** novamente para cada valor adicional.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-pt.png" alt="Campo de valor preenchido com o código DE"><figcaption><p>Use o código do país cadastrado no LN. Neste exemplo, DE representa a Alemanha.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-pt.png" alt="Formulário de novo valor: suborganização, sinônimos e traduções. Nenhum valor foi inserido ou salvo; a escolha do idioma refere-se à tradução do valor."><figcaption><p>Formulário de novo valor: suborganização, sinônimos e traduções. Nenhum valor foi inserido ou salvo; a escolha do idioma refere-se à tradução do valor.</p></figcaption></figure></div>

    * **Observação** Você pode encontrar os códigos fiscais no LN em: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Passo 2: Adicionar Campos no DocBits**

1.  Navegue até **Configurações → Processamento de documentos → Tipos de documentos**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Tipos de documento: selecione os campos para o tipo relevante. Nenhuma opção foi alterada.</p></figcaption></figure>
2.  Abra a aba **Campos** do tipo de documento ao qual você deseja adicionar os campos.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-pt.png" alt="Aba Campos no tipo de documento Fatura"><figcaption><p>Abra Campos para adicionar os campos de país e de código fiscal.</p></figcaption></figure>
3.  Em **Tax Rates & Amounts**, crie seis novos campos da seguinte forma:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-pt.png" alt="Lista de campos do tipo de documento com pesquisa por nome"><figcaption><p>Antes de adicionar um campo, pesquise pelo nome para verificar se ele já existe.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Após salvar cada campo, clique em **Save Settings** para aplicar as alterações.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Passo 3: Editar Layout**

1.  Acesse **Configurações → Processamento de documentos → Tipos de documentos**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Tipos de documento: selecione os campos para o tipo relevante. Nenhuma opção foi alterada.</p></figcaption></figure>
2.  Abra a aba **Layouts** do tipo de documento que você deseja editar.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-pt.png" alt="Aba Layouts no tipo de documento Fatura"><figcaption><p>Abra Layouts para definir onde os campos de imposto aparecem na tela de validação.</p></figcaption></figure>
3.  Selecione o **Document Origin** apropriado para o qual você deseja aplicar os códigos fiscais

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Role para baixo até a seção **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Expanda o menu suspenso **Form Elements**.
6.  Na seção **Tax Details**, use a **Horizontal Separator Tool**. Arraste e solte entre as subseções dentro da seção de impostos para separá-las claramente e reduzir a confusão.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Expanda o menu suspenso **Form Fields**.
8.  Pesquise por **Tax Country** e arraste e solte o campo em sua área respectiva.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Pesquise por **Tax Code** e arraste e solte o campo em sua área correspondente.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Salve o modelo.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Passo 4: Verifique se Tudo Funcionou

Após fazer o upload de um novo documento no DocBits com as configurações de documento corretas selecionadas, você já deve conseguir selecionar os códigos fiscais que adicionou às listas no Passo 1.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Múltiplos Códigos Fiscais

### **Passo 1: Configurar Lista de Valores**

1.  Acesse **Configurações → Processamento de documentos → Lista de Valores**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-en.png" alt="Value lists in DocBits; organization-specific list names are hidden."><figcaption><p>Listas de valores no DocBits; os nomes de lista específicos da organização estão ocultos.</p></figcaption></figure>
2.  Clique em **Novo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-pt.png" alt="Botão Novo acima das listas de valores existentes"><figcaption><p>Clique em Novo para criar uma lista de países ou de códigos fiscais.</p></figcaption></figure>
3.  Crie uma lista com o nome `Tax_Country` e clique em **Salvar**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-pt.png" alt="Janela de criação da lista Tax_Country" width="375"><figcaption><p>Digite Tax_Country e clique em Salvar. Adicione a essa lista os códigos dos países usados no LN.</p></figcaption></figure>
4.  Crie as três listas adicionais a seguir:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-pt.png" alt="Nova lista de valores com o nome Tax_Code_Full"><figcaption><p>Use Tax_Code_Full para os códigos fiscais da alíquota normal.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-pt.png" alt="Nova lista de valores com o nome Tax_Code_Reduced"><figcaption><p>Use Tax_Code_Reduced para os códigos fiscais da alíquota reduzida.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-pt.png" alt="Nova lista de valores com o nome Tax_Code_Free"><figcaption><p>Use Tax_Code_Free para os códigos de isenção de imposto.</p></figcaption></figure></div>
5.  Clique em uma das listas recém-criadas para abri-la. Em seguida, pressione o botão **Add Row** para adicionar uma nova linha.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Insira os valores do **LN** e clique em **Salvar**.

    * Se você tiver vários valores, clique em **Add Row** novamente para cada valor adicional.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-pt.png" alt="Campo de valor preenchido com o código DE"><figcaption><p>Use o código do país cadastrado no LN. Neste exemplo, DE representa a Alemanha.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-pt.png" alt="Formulário de novo valor: suborganização, sinônimos e traduções. Nenhum valor foi inserido ou salvo; a escolha do idioma refere-se à tradução do valor."><figcaption><p>Formulário de novo valor: suborganização, sinônimos e traduções. Nenhum valor foi inserido ou salvo; a escolha do idioma refere-se à tradução do valor.</p></figcaption></figure></div>

    * **Observação** Você pode encontrar os códigos fiscais no LN em: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Passo 2: Adicionar Campos no DocBits**

1.  Navegue até **Configurações → Processamento de documentos → Tipos de documentos**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Tipos de documento: selecione os campos para o tipo relevante. Nenhuma opção foi alterada.</p></figcaption></figure>
2.  Abra a aba **Campos** do tipo de documento ao qual você deseja adicionar os campos.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-pt.png" alt="Aba Campos no tipo de documento Fatura"><figcaption><p>Abra Campos para adicionar os campos de país e de código fiscal.</p></figcaption></figure>
3.  Em **Tax Rates & Amounts**, crie seis novos campos da seguinte forma:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-pt.png" alt="Lista de campos do tipo de documento com pesquisa por nome"><figcaption><p>Antes de adicionar um campo, pesquise pelo nome para verificar se ele já existe.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Após salvar cada campo, clique em **Save Settings** para aplicar as alterações.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Passo 3: Editar Layout**

1.  Acesse **Configurações → Processamento de documentos → Tipos de documentos**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Tipos de documento: selecione os campos para o tipo relevante. Nenhuma opção foi alterada.</p></figcaption></figure>
2.  Abra a aba **Layouts** do tipo de documento que você deseja editar.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-pt.png" alt="Aba Layouts no tipo de documento Fatura"><figcaption><p>Abra Layouts para definir onde os campos de imposto aparecem na tela de validação.</p></figcaption></figure>
3.  Selecione o **Document Origin** apropriado para o qual você deseja aplicar os códigos fiscais

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Role para baixo até a seção **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Expanda o menu suspenso **Form Elements**.
6.  Na seção Tax Details, use a ferramenta **Sub Group**. Arraste e solte ao lado de um campo existente

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Para nomear seu subgrupo, clique no subgrupo e insira o nome desejado no campo **Label**.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Arraste e solte os campos que correspondem a este grupo no campo **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Expanda o menu suspenso **Campos**.
10. Pesquise por **Tax** e arraste e solte os campos respectivos, como **Tax Country** e **Tax Code**, no subgrupo correspondente.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Repita os passos 5 a 10 2 vezes para alcançar o seguinte estado:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Salve o modelo.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Passo 4: Verifique se Tudo Funcionou e as alterações resultantes

Após fazer o upload de um novo documento no DocBits com as configurações de documento corretas selecionadas, você poderá selecionar os códigos fiscais que adicionou no Passo 1 e adicionar vários códigos fiscais configurados no Passo 3.

* O documento começará com três seções distintas: uma para valores de imposto integral, uma para valores de imposto reduzido e uma para valores de imposto isento.
* Clicar no botão de mais dentro de uma seção criará uma duplicata, permitindo múltiplos lançamentos na alíquota fiscal selecionada.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* As seções podem ser excluídas clicando no botão de remover.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* Os valores totais serão calculados como a soma de todas as seções
* A validação do valor total será modificada com base em todas as seções fiscais
* Scripts para novas seções só podem ser aplicados depois que os campos tiverem sido adicionados à visualização.

### Nota para o LN:

No **LN**, a posição USt será preenchida com base no número da posição do menu suspenso Tax Code/Tax Country. Apenas o número da posição será enviado para exportação.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Mapeamento de Exportação**

Para vincular a Tax Line com a Cost Line:

1. Adicione `TaxLine` à lista **InvoiceCostFields**.
2. Adicione a seguinte entrada, seguindo o exemplo abaixo:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Guias relacionados** · [Integração com Infor LN](README.md) · [Exportação para Infor](../README.md)
