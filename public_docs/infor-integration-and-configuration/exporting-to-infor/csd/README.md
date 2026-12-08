# Integração com Infor CSD

Infor CSD significa **Infor CloudSuite Distribution**, também denominado **Distribution SX.e** na documentação. Este guia abrange uma integração de faturas através de ION/BOD.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-pt.png" alt="Esquema dos dados mestre para o DocBits, das faturas para LN ou CSD e da interface separada do portal de fornecedores."><figcaption><p>Esquema geral. Valide a interface acordada e o resultado no ambiente de destino.</p></figcaption></figure>

## Âmbito e pré-requisitos

O CSD fornece ao DocBits os vendors, pedidos e recebimentos acordados. O DocBits envia faturas validadas através da transformação ION aprovada. A [importação de fornecedores BOD](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) descreve a interface de receção DocBits; confirme o BOD publicado pelo CSD e o respetivo mapeamento.

Não existe uma seleção CSD dedicada nos tipos de exportação aqui descritos. Não escolha M3 ou LN apenas porque CSD é outro ERP Infor. Confirme empresa, organização/suborganização, vendors existentes, mapeamentos, destino, uso de IDM e tratamento de erros.

## Configurar e verificar

1. Prepare o [endpoint ION](../creating-an-ion-api-endpoint.md), as [credenciais](../creating-an-ion-api-file.md) e o [mapeamento BOD](../creating-a-bod-mapping-file.md).
2. Configure o fluxo DocBits, a transformação acordada e o destino CSD. `CaptureDocument` não se transforma automaticamente numa fatura CSD.
3. Em **Configurações → Processamento de documentos → Exportação**, escolha **Infor ION** ou **Infor IDM + ION BOD** se incluir IDM. Forneça as credenciais e os mapeamentos corretos.
4. Confira o destino antes de guardar e ativar. Teste uma fatura fora de produção e verifique o registo em **Vendor Invoice Center Entry**, além de DocBits, ION e IDM se usado.

## Faturas sem pedido

O CSD disponibiliza **Allow Invoices Without Purchase Orders** em **Vendor Setup → eCommerce → Process Invoice Settings**. Se estiver desativado, uma fatura sem pedido pode ser rejeitada sem criar um registo de Vendor Invoice Center Entry. A configuração de um registo ship-from tem prioridade quando existe. Confirme o processo com a administração CSD; veja as [descrições da Infor](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Verifique também tipo de fatura, contas e dimensões. Siga a [lista de verificação](../integration-checklist.md) e confirme o resultado ERP antes de repetir o envio.

## Portal de fornecedores

A integração de faturas não fornece, por si só, criação ou atualização de vendors a partir do portal. Veja [Portal de fornecedores e Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

[Mapeamentos de exportação para Infor LN e CSD](../export-mapping-for-ln-and-csd.md)
