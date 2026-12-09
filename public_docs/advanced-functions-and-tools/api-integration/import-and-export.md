# Importar e exportar dados com a API do DocBits

Utilize a API do DocBits para importar dados mestre e obter os dados de documentos processados após uma notificação. A sua integração envia os pedidos à API e transfere os resultados para o sistema de destino. A documentação interativa Swagger da API descreve as operações disponíveis no seu ambiente DocBits.

## Lista de verificação para administradores e integradores <a id="admin-and-integrator-checklist"></a>

**Administrador do DocBits**

- Identifique o ambiente de produção ou sandbox, a organização e eventuais suborganizações, os tipos de documento e os conjuntos de dados mestre abrangidos. Disponibilize uma chave API dedicada com o acesso necessário a documentos e dados mestre, através de um canal seguro aprovado. Defina responsabilidades, rotação e revogação.
- Acorde o contrato do webhook e o endpoint recetor, incluindo autenticação, conteúdo, evento desencadeador e tratamento de falhas. Teste primeiro com dados não produtivos. Configure apenas a integração necessária ao fluxo acordado.
- Identifique o ficheiro original ou processado pretendido e os anexos, o mapeamento do sistema recetor e quem monitoriza e resolve as falhas.

**Integrador do cliente**

- Guarde a chave de forma segura, restrinja a sua utilização e evite registar credenciais ou conteúdos de documentos. Confirme a conectividade e o acesso à organização e suborganização pretendidas.
- Implemente o recetor, as chamadas à API, o mapeamento, a transferência para o destino, o tratamento de duplicados, a monitorização de erros e a recuperação. Registe os IDs dos documentos e os resultados das transferências para reconciliação.
- Verifique o evento e o conteúdo acordados num ambiente de teste; depois teste carregamento, estado, obtenção, acesso a ficheiros, importação de dados mestre, leitura de verificação e transferência para o destino com registos representativos.

![Responsabilidades na preparação da integração com a API do DocBits](../../.gitbook/assets/api-integration-setup-pt.png)

## Antes de começar <a id="before-you-start"></a>

1. Obtenha junto do administrador do DocBits o URL base da API, o URL do Swagger/OpenAPI, uma [chave API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) e o ID da organização do seu **ambiente de teste**. Utilize o mesmo ambiente e a mesma organização para o webhook e os pedidos à API.
2. Conceda à conta de integração acesso aos documentos e dados mestre relevantes. Guarde a chave num gestor de segredos; não a inclua no código-fonte, em capturas de ecrã nem nos registos.
3. Abra o [Swagger de produção](https://api.docbits.com/docs), selecione **Authorize**, introduza apenas a chave API em `X-API-KEY`, sem o prefixo `Bearer`, e consulte os parâmetros e as respostas de cada operação. Os exemplos da API do DocBits utilizam o cabeçalho `X-API-KEY`. Se uma operação ou campo diferir dos exemplos abaixo, prevalece o contrato Swagger da versão implementada.
4. Acorde com o seu contacto DocBits o destino do webhook e o contrato exato da notificação. Antes de implementar o recetor, confirme o acionamento pelo estado finished, a autenticação da notificação recebida, o campo do ID do documento, a resposta esperada e o tratamento de falhas.

Os exemplos abaixo utilizam `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY` e `DOCBITS_ORG_ID` como variáveis de ambiente, e `DOC_ID` para o ID recebido na notificação. Defina os valores correspondentes ao seu ambiente. O URL base tem de incluir qualquer prefixo de caminho específico do ambiente; não acrescente uma barra no final.

Em produção, o URL base da API é `https://api.docbits.com/prod-api`; o [contrato OpenAPI de produção](https://api.docbits.com/prod-api/openapi.json) descreve as operações disponíveis. Para outros ambientes, utilize o URL fornecido pelo administrador. O Swagger é interativo: **Try it out** permite editar e **Execute** envia um pedido real ao ambiente selecionado.

Para confirmar a conectividade e as permissões através de uma chamada de leitura:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Uma resposta bem-sucedida contém `success: true` e uma lista `data` de tipos de documento; inspecione os tipos devolvidos e o corpo da resposta. Uma ligação bem-sucedida, por si só, não comprova o acesso a todos os conjuntos de dados ou documentos.

## Encontrar a operação

Os caminhos abaixo são relativos ao URL base da API. O acesso a conjuntos de dados e documentos depende da organização e das permissões.

| Método e caminho | Entradas obrigatórias | Utilização |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Chave autenticada | [Testar a ligação](#before-you-start) e listar tipos. |
| `POST /document/process_documents` | Formulário: `org_id`, `files` | [Carregar](#upload-a-document-and-check-its-status) um ou mais ficheiros. |
| `GET /document/status/by-id/{doc_id}` | Caminho `doc_id`, consulta `org_id` | [Verificar o estado](#upload-a-document-and-check-its-status). |
| `GET /document/by-id/{doc_id}` | Caminho `doc_id`, consulta `org_id` | [Obter os dados extraídos](#export-receive-a-notification-and-retrieve-a-document). |
| `GET /master_data_lookup/get_dataset_types` | Chave autenticada | [Listar conjuntos de dados](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_dataset_fields` | Consulta `dataset_name` | [Inspecionar campos](#import-send-supplier-and-purchase-order-data). |
| `POST /master_data_lookup/import_data` | Formulário `data_type` e CSV em `file` ou `csv_data` | [Importar dados mestre](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_data` | Consulta `data_type` | [Ler uma página](#read-back-and-reconcile). |
| `GET /master_data_lookup/download_csv` | Consulta `data_type`, definir `delimiter` | [Descarregar CSV](#read-back-and-reconcile). |
| `GET /resource/document/{doc_id}/{filename}` | Caminho `doc_id`, `filename`; consulta `token` para autenticação | [Obter um ficheiro](#export-receive-a-notification-and-retrieve-a-document). |

## Carregar um documento e verificar o estado <a id="upload-a-document-and-check-its-status"></a>

O carregamento é um fluxo de entrada separado. Envie um pedido multipart com um PDF de teste aprovado, `invoice.pdf`. Repita `files` para adicionar ficheiros. `org_id` e `files` são obrigatórios; o parâmetro opcional `sub_org_id` tem de pertencer à organização.

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

A resposta é uma lista de resultados por ficheiro; guarde cada `doc_id` devolvido e verifique os erros em cada resultado. O ID devolvido identifica o documento submetido; não significa que o processamento ou a exportação estejam concluídos. Para novas tentativas, `X-Idempotency-Key` oferece proteção contra duplicados **na medida do possível**, sem garantir uma única execução: o contrato OpenAPI descreve uma implementação baseada em Redis que continua a processar se a proteção falhar. Acompanhe as submissões e investigue resultados incertos antes de reenviar.

Para inspecionar um ID conhecido sem obter a extração completa:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Uma resposta bem-sucedida abreviada tem esta estrutura; o estado e o nome do ficheiro dependem do documento:

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Um documento inexistente pode devolver `{"success": false, "message": "No record found"}`. Inspecione o corpo da resposta e o estado HTTP. Consulte apenas à frequência acordada e pare ou encaminhe o problema em caso de erro ou tempo limite. Não altere o documento para finished como confirmação de receção.

## Exportação: receber uma notificação e obter um documento <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Fluxo de notificação por webhook e obtenção de documentos](../../.gitbook/assets/api-integration-export-pt.png)

**Distinga os dois fluxos de webhook.** Um webhook de exportação configurado no DocBits pode enviar dados transformados do documento em JSON durante a exportação; não é automaticamente uma notificação de estado finished contendo apenas um ID. Pode executar-se antes do estado final finished. Receba e confirme o pedido prontamente, coloque o trabalho numa fila assíncrona e não espere pelo estado finished dentro do pedido: a exportação pode precisar da sua resposta para terminar. Para uma notificação de estado finished com um ID, acorde e configure o evento e o conteúdo específicos com o DocBits. Não pressuponha que o webhook de exportação padrão tem esse contrato. A operação administrativa `POST /export-configurations/webhook` é um contrato de configuração separado; consulte o esquema e as permissões no Swagger antes de a utilizar.

A notificação indica à sua integração que deve obter o documento. Para um fluxo de documentos concluídos, configure o webhook acordado e utilize o ID do documento fornecido na notificação. A estrutura JSON exata e o comportamento de entrega devem ser confirmados para a sua configuração; não pressuponha que a notificação contém os dados extraídos ou o ficheiro do documento.

1. Receba e autentique a notificação de acordo com o contrato acordado. Extraia o ID do documento e registe-o com o evento para facilitar o diagnóstico.
2. Obtenha o documento utilizando o seu ID e o ID da organização. Ao construir pedidos programaticamente, aplique a codificação URL aos valores dos parâmetros:

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. Consulte a resposta no Swagger do seu ambiente e compare os campos de cabeçalho extraídos, as tabelas, o tipo e o estado do documento com o documento no DocBits. Prossiga com a exportação de documentos concluídos apenas se o estado devolvido for o estado finished esperado; investigue estados inesperados. Mapeie os campos necessários ao sistema recetor. Verifique se o corpo da resposta contém erros, incluindo `success: false` mesmo quando o estado HTTP é 200. Uma resposta HTTP bem-sucedida, por si só, não comprova o sucesso da transferência para o destino.
4. Para obter um ficheiro de documento, consulte `GET /resource/document/{doc_id}/{filename}` no Swagger. A operação recebe os parâmetros de consulta `token`, `org_id` e o parâmetro opcional `download`, e devolve um fluxo de ficheiro. Esta rota valida o token da consulta através do mesmo validador usado na autenticação por cabeçalho de chave API; o cabeçalho `X-API-KEY`, por si só, não é lido por esta rota. Confirme com o DocBits a credencial aceite e o nome exato do ficheiro para o seu ambiente. Para testar com um token e nome de ficheiro aprovados, defina `DOCBITS_FILE_TOKEN` e exporte `DOCBITS_FILENAME` como variável de ambiente; depois aplique a codificação URL ao componente do caminho antes de construir o URL:

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   As credenciais de consulta podem aparecer nos argumentos dos processos do cliente, registos de proxy, histórico do navegador e monitorização; restrinja-as e oculte-as. Confirme qual o ficheiro que corresponde ao documento original ou processado e se são necessários anexos. A implementação pode tentar caminhos alternativos; verifique o conteúdo devolvido em vez de deduzir a sua origem pelo nome solicitado.
5. Transfira os dados e o ficheiro para o destino e registe o resultado associado ao ID do documento DocBits. Prepare o recetor e a transferência para o destino para lidar com notificações duplicadas; verifique se o destino já contém o documento antes de repetir a transferência.

Teste de ponta a ponta um documento conhecido no estado finished. Compare o ID e os valores extraídos no DocBits, no webhook, na resposta da API e no destino. Teste também um documento inexistente ou sem autorização de acesso, uma falha temporária no destino e uma notificação repetida. Acorde como identificar e recuperar notificações em falta ou com falha; não pressuponha uma política específica de novas tentativas do DocBits.

## Importação: enviar dados de fornecedores e pedidos de compra <a id="import-send-supplier-and-purchase-order-data"></a>

![Fluxo de importação e verificação de dados mestre](../../.gitbook/assets/api-integration-import-pt.png)

A importação de dados mestre aceita CSV como dados de formulário multipart. O sistema que chama a API fornece os dados; neste fluxo, o DocBits não os recolhe do sistema de origem. A importação utiliza a organização associada à chave API autenticada; o parâmetro opcional `sub_org_id` seleciona uma suborganização, quando permitido. No Swagger, procure `POST /master_data_lookup/import_data` e verifique o esquema e os tipos suportados no seu ambiente.

| Campo do formulário | Finalidade |
| --- | --- |
| `data_type` | Selecione `supplier` ou `purchase_order`. |
| `file` | Ficheiro CSV a importar. Deixe `csv_data` vazio quando utilizar um ficheiro: um valor não vazio de `csv_data` tem prioridade. |
| `delimiter` | Separador CSV: `,` ou `;`. Defina-o de acordo com o ficheiro. |
| `replace_all` | Por predefinição, `false`. `true` remove os dados existentes do tipo selecionado antes da importação; para fornecedores e pedidos de compra, isto pode afetar os registos existentes da organização. Não o utilize numa importação incremental. |
| `on_conflict` | Por predefinição, `REPLACE`; `IGNORE` ignora registos existentes quando suportado. Isto não impede a eliminação quando `replace_all=true`. Confirme o comportamento na versão implementada. |
| `sub_org_id` | Âmbito opcional de suborganização. Confirme o âmbito e o acesso pretendidos com o administrador. |

Comece por descobrir os conjuntos de dados e os campos disponíveis. Por exemplo, liste os conjuntos de dados e inspecione depois o conjunto de fornecedores:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Se estiver abrangida uma suborganização, acrescente `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"` aos pedidos GET aplicáveis e inclua `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"` na importação. Confirme os nomes dos conjuntos de dados, o mapeamento e as permissões no seu ambiente.

### Definir o fluxo de fornecedores e pedidos <a id="design-the-supplier-and-order-feed"></a>

Comece por definir identificadores estáveis e o mapeamento de cada campo da origem para o DocBits. Importe os fornecedores antes dos pedidos e verifique se o fornecedor correspondente existe. Acorde com o administrador do DocBits como `supplier_id` do pedido referencia o fornecedor na sua configuração; não pressuponha que um identificador do ERP de origem corresponde automaticamente. Um plano de mapeamento típico é:

| Valor de origem | CSV de fornecedores | CSV de pedidos de compra | Verificação da integração |
| --- | --- | --- | --- |
| Identificador do fornecedor | `supplier_number` | `supplier_id` | Confirme a relação entre identificadores no DocBits antes de importar pedidos. |
| Nome do fornecedor | `supplier_name` | `supplier_name` | Mantenha os nomes consistentes com o fornecedor identificado. |
| Identificador da empresa/cliente | `customer_number` | Conforme o mapeamento acordado | Mantenha o âmbito da organização e da empresa consistente. |
| Identificador do pedido | — | `purchase_order_number` | Utilize um valor estável e repita-o em cada linha. |
| Identificador da linha | — | `line_number` | Utilize um valor estável e distinto para cada linha do pedido. |
| Artigo, quantidade, unidade e preço | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Mapeie as unidades e os decimais da origem e verifique a correspondência no DocBits. |

Para a carga inicial, teste um pequeno lote, valide os registos e aumente o volume em lotes controlados. Para atualizações recorrentes, envie os registos alterados com `replace_all=false` e escolha deliberadamente o comportamento em caso de conflito. `REPLACE` não é um PATCH parcial: o importador atribui os valores mapeados da linha fornecida, pelo que campos omitidos podem substituir valores existentes por valores vazios. Envie um registo completo acordado nas atualizações e teste na versão implementada. As linhas de pedidos existentes omitidas num CSV posterior não são eliminadas automaticamente por este importador; acorde e teste uma estratégia separada para linhas removidas ou encerradas. Evite `replace_all=true` numa atualização incremental: elimina o conjunto de dados existente selecionado antes de carregar, mesmo com `IGNORE`.

Comece com um pequeno ficheiro de teste aprovado. Por exemplo, guarde o conteúdo seguinte como `suppliers.csv`, substituindo os valores fictícios por dados de teste adequados:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Envie-o numa importação incremental:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Para um pedido de compra, crie um CSV separado, por exemplo `purchase-orders.csv`. Cada linha representa uma linha do pedido. A primeira linha de um pedido fornece os valores do cabeçalho; repita o mesmo número de pedido e valores de cabeçalho consistentes em cada linha. Estes campos são ilustrativos e não constituem um mapeamento completo para produção:

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Envie este pedido de compra com:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Consulte a [referência dos campos CSV](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md) e obtenha o mapeamento completo para a sua organização, especialmente os identificadores de fornecedor, unidades, estados e identificadores de linha. Verifique o cabeçalho criado e cada linha no DocBits antes de automatizar outras importações.

Para um novo pedido com duas linhas, a implementação conta o cabeçalho e ambas as linhas como três registos inseridos. A importação devolve um indicador de sucesso e uma mensagem JSON, por exemplo para um único novo fornecedor: `{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}`; as contagens estão na mensagem. Inspecione tanto o corpo da resposta como o estado HTTP, incluindo qualquer indicador de sucesso, erros e contagens de registos inseridos/atualizados. Verifique o fornecedor ou pedido de compra e as respetivas linhas no DocBits e repita depois uma importação controlada para confirmar o comportamento escolhido em caso de conflito. Preserve os identificadores da origem e compare as contagens para permitir a investigação de lotes incompletos ou com falhas. Agende novas importações na integração do cliente apenas depois de verificar o mapeamento e o comportamento de atualização.

### Ler e reconciliar os dados <a id="read-back-and-reconcile"></a>

Obtenha a primeira página de registos de fornecedores; utilize `purchase_order` para inspecionar pedidos. Aumente `skip` pelo tamanho da página até verificar todas as páginas relevantes. Utilize a mesma organização e, se aplicável, suborganização da importação. Compare IDs estáveis e campos reais, não apenas contagens. Confirme os filtros e a estrutura da resposta no Swagger do seu ambiente; as leituras de dados mestre podem utilizar cache.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Para obter uma cópia em CSV, a operação seguinte grava a resposta num ficheiro local; selecione o conjunto de dados e o separador adequados. A implementação verificada limita esta exportação a 100 000 registos. Utilize `get_data` com paginação para reconciliações maiores. Verifique o conteúdo e o âmbito antes de utilizar o ficheiro como prova de reconciliação:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Resolução de problemas <a id="troubleshooting"></a>

| Sintoma | O que verificar |
| --- | --- |
| Erro de autenticação ou acesso | URL base, ambiente, chave, organização e permissões; confirme a autenticação da operação no Swagger. |
| Documento não encontrado | ID da notificação, organização, ambiente e acesso ao documento. |
| CSV rejeitado ou apenas uma coluna detetada | Codificação do ficheiro, nomes dos cabeçalhos e separador selecionado. Deixe `csv_data` vazio ao enviar um ficheiro. |
| Importação aceite, mas dados em falta ou inesperados | Corpo da resposta e contagens, organização/suborganização, mapeamento de campos e configuração de conflitos; inspecione os registos no DocBits. |
| Notificação recebida, mas destino vazio | Correlacione pelo ID do documento; verifique separadamente a obtenção, o mapeamento e a transferência para o destino. |

Para obter suporte, forneça o ambiente, a operação, a data e hora, o identificador do documento ou lote e uma resposta de erro sem dados sensíveis. Não partilhe chaves API nem dados sensíveis de documentos sem os ocultar. A implementação da integração e a assistência estão sujeitas ao âmbito dos serviços acordado.

## Âmbito da verificação

Os caminhos e parâmetros das operações foram verificados no contrato OpenAPI de produção publicado e na implementação. Os exemplos não foram executados numa organização de cliente com credenciais reais; valide as credenciais, permissões, comportamento dos webhooks e seleção de ficheiros no seu ambiente de teste.
