# Planear a integração com a API do DocBits

Este plano ajuda um integrador de sistemas a ligar o sistema de um cliente ao DocBits. Abrange a entrada de dados de fornecedores e pedidos de compra e a saída de documentos processados e respetivos dados. Consulte o [guia da API passo a passo](import-and-export.md) para operações, exemplos e precauções.

![Plano de integração do DocBits, da preparação à monitorização](../../.gitbook/assets/api-integration-overview-pt.png)

| Etapa | Responsável | Resultado |
| --- | --- | --- |
| 1. Acordar o âmbito | Cliente, administrador do DocBits e integrador | Ambientes, organização, conjuntos de dados, tipos de documento, mapeamento e responsabilidades aprovados. |
| 2. Estabelecer a ligação | Administrador e integrador | Credenciais de teste funcionais e verificação de ligação de leitura bem-sucedida. |
| 3. Carregar fornecedores | Integrador e responsável pelo sistema de origem | Ficheiro de fornecedores mapeado, importação bem-sucedida e registos verificados. |
| 4. Carregar pedidos de compra | Integrador e responsável pelo sistema de origem | Cabeçalhos e linhas mapeados, fornecedores associados e registos verificados. |
| 5. Carregar documentos, se necessário | Integrador | IDs de documentos de teste e estado de processamento verificado. |
| 6. Entregar dados e ficheiros de documentos concluídos | Administrador e integrador | Notificação, obtenção e transferência para o destino acordadas, com resultados registados. |
| 7. Testar e operar | Cliente e integrador | Evidências de teste aceites, agendamento, monitorização e responsabilidade pela recuperação. |

## 1. Acordar o âmbito e a passagem de responsabilidades

O cliente é responsável pelos sistemas de origem e destino e pelos respetivos mapeamentos. O integrador implementa pedidos, transformações, novas tentativas e monitorização. Acorde a assistência e as responsabilidades do DocBits antes da implementação.

O administrador do DocBits fornece:

- URLs base da API e URLs do Swagger para teste e produção, bem como os IDs da organização pretendida e da suborganização opcional.
- Uma chave API dedicada com as permissões necessárias, entregue através de um canal seguro aprovado, e a identificação do responsável pela rotação e revogação.
- Tipos de documento, conjuntos de dados de fornecedores e pedidos de compra, definições dos campos e relação entre os identificadores de fornecedor nos dois conjuntos de dados.
- Evento de notificação, conteúdo, autenticação do recetor e contrato de resposta acordados; para obtenção de ficheiros, o token aceite e a seleção do nome do ficheiro.
- Contacto de suporte, restrições do ambiente e tratamento esperado de falhas.

O integrador regista o mapeamento e valida as suposições com dados de teste representativos. Siga a [lista de preparação](import-and-export.md#admin-and-integrator-checklist).

## 2. Estabelecer a ligação e consultar o Swagger

Abra o URL do Swagger do ambiente selecionado, autorize utilizando `X-API-KEY` e faça um pedido de leitura para listar os tipos de documento. Confirme o âmbito da organização e as permissões antes de qualquer escrita. Consulte os [exemplos de ligação e operações](import-and-export.md#before-you-start).

## 3. Mapear e carregar fornecedores

Acorde identificadores estáveis de fornecedor e cliente e mapeie os campos da origem para as colunas CSV do DocBits. Importe um pequeno lote de fornecedores, examine a resposta e leia os registos de volta. Confirme quais as alterações na origem que exigem atualização e como tratar fornecedores removidos. Consulte o [mapeamento e importação de fornecedores](import-and-export.md#import-send-supplier-and-purchase-order-data).

## 4. Mapear e carregar pedidos de compra

Depois de verificar os fornecedores, mapeie cada cabeçalho e linha de pedido, incluindo IDs estáveis de pedido e linha, referência do fornecedor, quantidades, unidades e preços. Repita os valores do cabeçalho em múltiplas linhas. Teste um pedido com duas linhas e verifique ambas e a relação com o fornecedor no DocBits. Acorde a carga inicial, as atualizações incrementais e o tratamento de linhas removidas ou encerradas. Consulte o [exemplo e a reconciliação](import-and-export.md#design-the-supplier-and-order-feed).

## 5. Carregar documentos, se necessário

Se a integração do cliente fornecer documentos ao DocBits, submeta um ficheiro de teste e guarde o ID de documento devolvido. Verifique o estado de processamento e os erros separadamente. Consulte [carregamento e estado](import-and-export.md#upload-a-document-and-check-its-status).

## 6. Obter e entregar dados e ficheiros dos documentos

Acorde se a integração recebe um webhook de exportação configurado com dados do documento ou uma notificação de estado finished configurada separadamente com um ID. Os contratos e os momentos de execução diferem. Implemente um recetor, obtenha os dados e ficheiros necessários quando aplicável, mapeie-os para o destino e registe cada resultado pelo ID do documento. Consulte [webhook e obtenção](import-and-export.md#export-receive-a-notification-and-retrieve-a-document).

## 7. Testar, agendar e monitorizar

Teste notificações normais e repetidas, falta de acesso, um CSV inválido, atualizações e falhas no destino. Compare os registos da origem, os resultados no DocBits e os registos no destino; registe IDs, erros e ações de recuperação sem registar segredos. Acorde os horários de importação, responsáveis pelos alertas, reconciliação, novas tentativas seguras e recuperação de trabalho em falta antes de passar a produção. Consulte [leitura de verificação](import-and-export.md#read-back-and-reconcile) e [resolução de problemas](import-and-export.md#troubleshooting).
