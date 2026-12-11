---
title: Connections
description: Connect Invoklet scripts to HTTP and OpenAPI services, gRPC servers and databases, with credentials kept in the Secret Store.
---

# Connections

A connection is a saved address of an API or a database. Add it to a C# script and the script
gets a ready client for it, such as `Connections.Billing`, with completion in the editor.

| Type | The script gets | Page |
| --- | --- | --- |
| HTTP | An `HttpClient` with base address, headers and timeout set | [HTTP and OpenAPI](connections-http.md) |
| OpenAPI/Swagger | A method per operation and a class per schema | [HTTP and OpenAPI](connections-http.md#openapiswagger-connections) |
| gRPC | A client per service, from server reflection | [gRPC](connections-grpc.md) |
| SQLite, PostgreSQL, SQL Server | An Entity Framework Core context with a set per table | [Databases](connections-databases.md) |
| PostgreSQL (SQL) | Parameterized SQL through Dapper | [Databases](connections-databases.md#postgresql-sql-connections) |

## 1. Install the connector plugins

Each connection type comes from a connector plugin, and none is included with Invoklet. Open
**Preferences → Plugins** and install the connectors you need from **Available plugins**; see
[Install plugins](install-plugins.md). Restart Invoklet when it asks.

A script whose connection has no installed connector shows
*Driver '…' is not installed or is disabled.*

## 2. Add a connection

1. Open **Tools → Connections**.
2. Select **Add** and pick the type. The form shows that type's settings.
3. Fill them in. Write passwords and tokens as `${secret:name}`; see [Credentials](#credentials).
4. Select **Test Connection**, then **Save**.

<figure markdown="span">
  [![The Connections window: billing, inventory, pets, shop and github with their type icons and test outcomes; shop (SQLite) selected, its tables, columns with types and a foreign key in the Browse resources panel](assets/screenshots/connections_light.png#only-light)](assets/screenshots/connections_light.png "Open full-size screenshot")
  [![The Connections window: billing, inventory, pets, shop and github with their type icons and test outcomes; shop (SQLite) selected, its tables, columns with types and a foreign key in the Browse resources panel](assets/screenshots/connections.png#only-dark)](assets/screenshots/connections.png "Open full-size screenshot")
</figure>

Each connection shows the icon of its type and the result of its last **Test Connection**: a check
mark, a warning (hover to read it) or a spinner while the test runs.

The **Browse resources** panel on the right shows what the connection offers:

- a database: tables and views with their columns, keys and foreign keys;
- a gRPC server: services and methods, with request and response messages;
- an OpenAPI/Swagger API: operations by tag with their parameters, and the models.

A database is read as soon as you select it. A server is read when you select the reload button
or **Test Connection**. For a database path relative to a script, choose that script's folder
first.

## Credentials

Keep secrets out of connection settings:

- `${secret:name}` reads a value from the [Secret Store](secrets.md); **Insert secret** picks one.
- `${env:NAME}` reads an environment variable.
- `$${` writes a literal `${`.

Placeholders are resolved only when the connection is used: when a script runs, when you test the
connection or when its contract is refreshed. Before it fills in a secret to read a connection's
schema, Invoklet asks for the script's [permission](secrets.md#script-access).

**Save** writes your connections to `connections.json` in Invoklet's data folder. A placeholder is
saved as a placeholder, but a password typed straight into a field, header or connection string is
saved as it is. Use placeholders, especially for a script you plan to share.

## Connections in a script

In a C# script, open **Tools → Dependencies…** and the **Connections** tab, pick one of your
connections and choose **Add to Script**. Once you save, the script's code has a client for it,
named after the connection in PascalCase: `billing` is `Connections.Billing`, `orders-db` is
`Connections.OrdersDb`. For an HTTP connection the client is an `HttpClient` with the base address,
headers and timeout already set:

```csharp
var invoices = await Connections.Billing.GetStringAsync("invoices");
invoices.Dump();
```

The editor completes the client and its members right away, before the script runs.

<figure markdown="span">
  [![The editor completing Connections.Billing.GetS with GetStreamAsync and GetStringAsync](assets/screenshots/connections-completion_light.png#only-light)](assets/screenshots/connections-completion_light.png "Open full-size screenshot")
  [![The editor completing Connections.Billing.GetS with GetStreamAsync and GetStringAsync](assets/screenshots/connections-completion.png#only-dark)](assets/screenshots/connections-completion.png "Open full-size screenshot")
</figure>

The script keeps its own copy of the connection under `connections:` in its front matter (see
[Front matter](inv-format.md#front-matter)), so it runs anywhere, also in the
[command-line runner](cli.md). Secrets stay `${secret:name}` placeholders in the file. They are
read from the Secret Store of whoever runs the script, when it runs, tests the connection or
refreshes its contract.

A connection that needs libraries, such as a database driver, brings them as ordinary packages
of the script. **Add to Script** names the packages and versions and asks first, then adds them to
the **Packages** tab, where you update them like any other package. Packages the script already
has, in any version, are left as they are.

For each of the script's connections, the tab shows:

- its name in code;
- whether it is the same as your saved connection;
- anything that would stop the build: a missing secret, setting or package, or a connector
  plugin that is not installed.

**Remove from Script** takes a connection out. **Import to Your Connections** adds a script's
connection to your own list, for example one that came with a script someone shared. If you
already have a different connection of that name, choose **Replace Saved Connection** or
**Keep Existing**.

<figure markdown="span">
  [![The Dependencies window's Connections tab: billing in the script as Connections.Billing, github ready to add](assets/screenshots/dependencies-connections_light.png#only-light)](assets/screenshots/dependencies-connections_light.png "Open full-size screenshot")
  [![The Dependencies window's Connections tab: billing in the script as Connections.Billing, github ready to add](assets/screenshots/dependencies-connections.png#only-dark)](assets/screenshots/dependencies-connections.png "Open full-size screenshot")
</figure>


## Refresh and status

Rows in the sidebar's **Connections** section show whether the active script uses a connection,
and explain a missing connector, secret or environment variable, or a contract that is unavailable
or out of date. **Refresh** on a connection, or **Refresh All**, checks them again. Disabling a
connector makes its connections unavailable after a restart; the command-line runner uses the same
plugins. To write a connector of your own, see [Write a connector plugin](connector-plugins.md).
