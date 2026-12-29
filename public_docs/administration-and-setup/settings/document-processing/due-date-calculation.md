# Cálculo da data de vencimento

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-pt.png" alt="Página Cálculo da data de vencimento com o cartão Cálculo da data de vencimento da fatura, a convenção de fim de semana, o campo do código de atribuição AP e os dois cartões de sobrescrita"><figcaption><p>A página Cálculo da data de vencimento</p></figcaption></figure>

A página **Cálculo da data de vencimento** (**Configurações → Processamento de Documentos → Cálculo da data de vencimento**) controla como o DocBits determina a data de vencimento de uma fatura, a data de vencimento do respetivo desconto por pagamento antecipado (*Skonto*, uma redução de preço por pagar mais cedo) e o código de atribuição de AP.

**Como funciona o cálculo**

* O DocBits calcula a **data de vencimento da fatura** a partir da data da fatura e da condição de pagamento guardada para o fornecedor identificado nos seus dados mestres de fornecedores. A condição de pagamento não é lida da própria fatura. Por exemplo, se o fornecedor tem a condição `N30` (líquido a 30 dias), a data de vencimento é 30 dias após a data da fatura.
* A **data de vencimento do desconto** é calculada a partir da data da fatura e da condição de desconto encontrada na fatura. Se a fatura não indicar nenhuma, o DocBits recorre à condição do fornecedor.
* O **código de atribuição de AP** é obtido de um campo personalizado do registo mestre do fornecedor (veja abaixo).
* O cálculo só é executado depois de o DocBits ter identificado um fornecedor e quando a fatura tem uma data de fatura. Sem fornecedor identificado ou sem data da fatura, nada é calculado.
* Se um destes campos já contiver um valor, um (re)cálculo substitui-o.
* A definição de fim de semana abaixo é aplicada em último lugar, tanto à data de vencimento da fatura como à do desconto.

A página é composta pelo cartão **Cálculo da data de vencimento da fatura**, pelos dois cartões de associação **O prazo de desconto é sobrescrito.** e **O prazo de pagamento é sobrescrito.**, e por uma referência dos formatos suportados. Clique no cabeçalho de uma coluna de uma tabela para a ordenar. Cada cartão pode ser recolhido com a sua seta.

{% hint style="info" %}
Nem tudo nesta página é guardado com o botão **Salvar**. **Salvar** armazena a convenção de fim de semana e o campo do código de atribuição de AP. **Exibir campos calculados** e as tabelas de associação são guardados de imediato quando os utiliza.
{% endhint %}

## Cálculo da data de vencimento da fatura

### Exibir campos calculados

Ative **Exibir campos calculados** para que os campos da fatura calculados — data de vencimento, data de vencimento do desconto, condições de pagamento e código de atribuição de AP — apareçam nas Definições de campos e como variáveis na Pesquisa rápida e nos modelos de e-mail. Os tipos de documento personalizados nunca são afetados.

* **Predefinição:** desligado.
* **Efeito:** o interruptor é guardado de imediato, sem **Salvar**. Controla apenas a visibilidade. O DocBits calcula os campos de qualquer forma, pelo que desligá-lo não interrompe o cálculo.
* **Quando ativar:** quando quer mostrar estes campos no documento, pesquisá-los ou usá-los em modelos de e-mail.

### Tratamento de fins de semana

Escolha a **Convenção de fim de semana** (em **Manuseio de fim de semana**) para controlar como uma data de vencimento que calha a um sábado ou domingo é ajustada. Isto aplica-se **tanto** à data de vencimento da fatura como à do desconto. A predefinição é **Nenhuma**. Use **Salvar** para armazenar a escolha.

| Convenção | Efeito |
|-----------|--------|
| **Nenhuma** (predefinição) | Manter a data de calendário (sem ajuste). |
| **Em seguida** | Mover sábado/domingo para a segunda-feira seguinte. |
| **Anterior** | Mover sábado/domingo para a sexta-feira anterior. |
| **Mais próximo** | Sábado → sexta-feira, domingo → segunda-feira. |
| **Modificado** | Segunda-feira seguinte, exceto se passar para o mês seguinte; nesse caso, a sexta-feira anterior. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-pt.png" alt="Lista da convenção de fim de semana com as cinco opções"><figcaption><p>As opções da convenção de fim de semana</p></figcaption></figure>

Escolha a convenção que corresponde ao seu ciclo de pagamentos ou aos seus contratos. Antecipar uma data (**Anterior**) significa pagar antes da data contratual, ao passo que adiá-la (**Em seguida**) pode significar pagar depois dela e perder o prazo de um desconto.

### Código de atribuição AP

Selecione o **Campo de código de atribuição AP** (Custom Field 1 a 10, predefinição **Custom Field 2**). O DocBits copia o valor deste campo personalizado do registo mestre do fornecedor identificado, sem alterações, para o código de atribuição de AP da fatura. O código pode depois ser usado para encaminhar as faturas automaticamente, por exemplo para diferentes aprovadores ou grupos de contas a pagar. Use **Salvar** para armazenar a escolha.

Se alterar o campo, certifique-se de que os dados mestres do fornecedor contêm o valor de encaminhamento nesse campo; caso contrário, o código fica vazio ou assume um valor errado.

## Substituições das condições de desconto

Use as **Substituições das condições de desconto** para definir o seu próprio significado para um código de desconto. Introduza o código de desconto tal como aparece na fatura, ou um prefixo do mesmo (por exemplo `143`). A associação define a percentagem e o número de dias para a entrada correspondente mais longa, pelo que uma entrada para o código completo prevalece sobre uma entrada para um prefixo mais curto. Deixe **Percentagem** ou **Dias** vazio para manter a leitura padrão dessa parte (veja Formatos suportados).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-pt.png" alt="Cartão de sobrescrita de prazos de desconto com uma tabela de prefixos, percentagens e dias"><figcaption><p>O cartão de sobrescrita de prazos de desconto</p></figcaption></figure>

Clique em **Adicionar mapeamento** para acrescentar uma linha com estes campos:

| Campo | Regra |
|-------|-------|
| **Prefixo** | Obrigatório, até 10 carateres. |
| **Percentagem** | 0 a 100. |
| **DIAS** | 0 a 365. |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-pt.png" alt="Caixa de diálogo Adicionar sobrescrita de desconto com os campos Prefixo, Percentagem e DIAS"><figcaption><p>A caixa de diálogo Adicionar sobrescrita de desconto</p></figcaption></figure>

A tabela mostra as colunas **Prefixo**, **Percentagem**, **DIAS** e **Ações**. Uma percentagem ou um número de dias igual ou inferior a 0 significa que não há desconto.

* **Adicionar:** adicionar uma associação tem efeito imediato.
* **Alterar:** não existe ação de edição. Clique em **Adicionar mapeamento** e introduza novamente o mesmo prefixo: a linha existente é substituída.
* **Remover:** abra o menu da linha (⋮), escolha **Excluir** e confirme.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-pt.png" alt="Menu da linha de um mapeamento de desconto que contém apenas a entrada Excluir"><figcaption><p>O menu da linha contém apenas Excluir</p></figcaption></figure>

As associações aplicam-se apenas à sua organização.

## Substituições de condições de pagamento

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-pt.png" alt="Cartão de sobrescrita de prazos de pagamento com uma tabela de códigos, tipos de termo, dias e descrições"><figcaption><p>O cartão de sobrescrita de prazos de pagamento</p></figcaption></figure>

Use as **Substituições de condições de pagamento** para definir o seu próprio significado para um código de condição de pagamento, por exemplo um código específico de um fornecedor ou do seu ERP. O DocBits verifica estas associações primeiro, antes da leitura padrão de um código. Clique em **Adicionar mapeamento** para acrescentar uma linha com estes campos:

| Campo | Regra |
|-------|-------|
| **Código ERP** (coluna **Código**) | Obrigatório, até 20 carateres, guardado em maiúsculas. |
| **Tipo de termo** | Veja a tabela abaixo. Predefinição: Net (Standard). |
| **DIAS** | 0 a 365 (para Day of Month: 1 a 31). |
| **Descrição** | Até 100 carateres. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-pt.png" alt="Caixa de diálogo Adicionar mapeamento de prazos de pagamento com a lista Tipo de termo aberta"><figcaption><p>A caixa de diálogo Adicionar mapeamento de prazos de pagamento com a lista Tipo de termo</p></figcaption></figure>

| Tipo de termo | Significado |
|-----------|-------------|
| **Net (Standard)** | Vence após o número indicado de dias a contar da data da fatura. |
| **Receipt (Immediate)** | Vence na data da fatura. |
| **DOM (Day of Month)** | Vence num dia fixo do mês (1 a 31). |
| **EOM (End of Month)** | Vence no fim do mês mais o número indicado de dias. |

* **Adicionar:** adicionar uma associação tem efeito imediato.
* **Alterar:** não existe ação de edição. Clique em **Adicionar mapeamento** e introduza novamente o mesmo código: a linha existente é substituída.
* **Remover:** abra o menu da linha (⋮), escolha **Excluir** e confirme.

## Formatos suportados

O DocBits reconhece os seguintes códigos de condições de pagamento e de desconto.

**Formatos de condições de pagamento suportados**

| Formato | Exemplo | Significado |
|---------|---------|-------------|
| Infor M3 | `N90`, `N30`, `B28` | Líquido 90 / 30 / 28 dias |
| Infor M3 | `NET` | Pagável na receção |
| Infor M3 | `M20` | Dia 20 do mês (este mês se a data da fatura for anterior ao dia 20, caso contrário o mês seguinte) |
| Infor M3 | `E15`, `EOM` | Fim do mês + 15 dias; fim do mês |
| Infor ERP / SAP | `030`, `30` | Líquido 30 dias |
| Reversed | `14N`, `30N`, `15E` | Líquido 14 / 30 dias; fim do mês + 15 dias |
| Códigos de texto | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Pagável na receção |

Valores de substituição como `-`, `XXX`, `ZZZ`, `TBD` e `PND` são ignorados.

**Formato das condições de desconto**

Os dígitos antes dos dois últimos são a percentagem de desconto; os dois últimos dígitos são os dias dentro dos quais pagar. Os prefixos especiais incorporados são `5` = 0,5 %, `8` = 10 % e `9` = sem desconto.

| Código | Significado |
|--------|-------------|
| `210` | 2% de desconto se pago em 10 dias |
| `314` | 3% de desconto se pago em 14 dias |
| `510` | 0,5% de desconto se pago em 10 dias |
| `545` | 0,5% de desconto se pago em 45 dias |
| `0` | Sem desconto |

**Guias relacionados** · [Processamento de Documentos](README.md)
