# Acesso direto à base de dados (DB Access)

O DB Access dá à sua organização acesso de leitura aos dados do DocBits através de uma ligação à base de dados, para que possa consultá-los com um cliente de base de dados como o DBeaver. As credenciais são criadas por organização; não estão associadas a um usuário individual.

## Pré-requisitos

* O módulo **AI Document Warehouse** exige uma assinatura do Clickhouse (consulte [Módulos](../README.md)). Contacte o seu contacto DocBits se não estiver disponível na sua organização.
* Precisa de acesso a **Settings → Document Processing → Module** (grupo **Document Processing** da barra lateral).

## Ativar o DB Access e obter as credenciais

1. Vá para **Settings → Document Processing → Module**.
2. Use os interruptores para ativar as funcionalidades de que precisa:
   * **AI Document Warehouse**: ativa as funcionalidades de armazém relacionadas com IA.
   * **DB Access**: ativa o acesso à base de dados para a organização.
3. A página mostra então os detalhes da ligação:
   * **Username**: um nome de usuário exclusivo.
   * **Password**: guarde-a com segurança. Copie-a de imediato e mantenha-a fora de documentos partilhados.
   * **Database**: o nome da base de dados.
   * **Host**: o nome do host.
   * **Port**: a porta do servidor de base de dados.
   * **SSL Mode**: a ligação exige `sslmode=require`.
4. Use o ícone de cópia ao lado de cada campo para copiar o valor para o seu cliente de base de dados.

## Ligar com o DBeaver

### Ligar através do host

1. Escolha **PostgreSQL** como tipo de ligação.
2. Preencha host, porta, base de dados, nome de usuário e senha.
3. No separador **SSL**, selecione **Use SSL** e defina **SSL mode** como **require**.

### Ligar através de URL

Preencha os campos do URL com os valores da página Module:

* Substitua Host pelo host fornecido.
* Substitua Port pela porta fornecida.
* Substitua Database pelo nome da base de dados fornecido.
* Use o nome de usuário e a senha fornecidos.

### Testar e explorar

1. Selecione **Test Connection** para verificar as credenciais e os detalhes da ligação. Se o teste for bem-sucedido, ligue.
2. No seu cliente de base de dados, abra a seção **schema** ou **tabelas** e confira as tabelas disponíveis.

## Permissões e riscos

* Quem tiver as credenciais pode consultar os dados da organização através da ligação à base de dados. Partilhe-as apenas com pessoas autorizadas a ver estes dados.
* Os direitos de acesso do usuário da base de dados (por exemplo, se é só de leitura) não estão descritos nesta página. Confirme-os com o suporte DocBits antes de entregar as credenciais a outras pessoas.
* Não guarde a senha em locais desprotegidos. Se a senha ficar conhecida de pessoas não autorizadas, contacte o suporte.
