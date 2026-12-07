# Direct database access (DB Access)

DB Access gives your organization read access to its DocBits data through a database connection, so that you can query it with a database client such as DBeaver. The credentials are created per organization; they are not tied to an individual user.

## Prerequisites

* The **AI Document Warehouse** module requires a Clickhouse subscription (see [Module](../README.md)). Ask your DocBits contact if it is not available in your organization.
* You need access to **Settings → Document Processing → Module** (sidebar group **Document Processing**).

## Enable DB Access and get the credentials

1. Go to **Settings → Document Processing → Module**.
2. Use the toggles to enable the features you need:
   * **AI Document Warehouse**: enables the AI-related warehouse features.
   * **DB Access**: enables the database access for the organization.
3. The page then shows the connection details:
   * **Username**: a unique username.
   * **Password**: store it securely. Copy it right away and keep it out of shared documents.
   * **Database**: the name of the database.
   * **Host**: the host name.
   * **Port**: the port of the database server.
   * **SSL Mode**: the connection requires `sslmode=require`.
4. Use the copy icon next to each field to copy the value into your database client.

## Connect with DBeaver

### Connect via host

1. Choose **PostgreSQL** as the connection type.
2. Fill in host, port, database, username and password.
3. On the **SSL** tab, select **Use SSL** and set **SSL mode** to **require**.

### Connect via URL

Fill in the URL fields with the values from the Module page:

* Replace Host with the provided host.
* Replace Port with the provided port.
* Replace Database with the provided database name.
* Use the provided username and password.

### Test and explore

1. Select **Test Connection** to check the credentials and connection details. If the test succeeds, connect.
2. In your database client, open the **schema** or **tables** section and check the available tables.

## Permissions and risks

* Anyone who has the credentials can query the organization's data through the database connection. Share them only with people who are allowed to see this data.
* The access rights of the database user (for example whether it is read-only) are not described on this page. Confirm them with DocBits support before you grant the credentials to others.
* Do not store the password in unprotected places. If the password becomes known to unauthorized persons, contact support.
