---
title: Database connections
description: Query SQLite, PostgreSQL and SQL Server from Invoklet scripts with Entity Framework Core or Dapper.
---

# Database connections

Install the connector for your database first: **SQLite**, **PostgreSQL** or **SQL Server**; see
[Connections](connections.md#1-install-the-connector-plugins). The database connectors share the
EF Core library plugin, which Invoklet offers to install with them.

## SQLite connections

In **Connections**, choose **Create database…** beside **Database file** to create an empty SQLite
database. Invoklet fills in the selected path. Use **Browse…** to open an existing database file.

A SQLite connection names a database file, either a full path or one relative to the script's
folder (so `data/shop.db` travels with the script). Invoklet reads its tables and views when the
script is opened or run, and the connection becomes an
[Entity Framework Core](https://learn.microsoft.com/ef/core/) context with a set for each of them,
named in PascalCase: the table `order_items` is `Connections.Shop.OrderItems`, of `OrderItem`
rows. Query them with LINQ, and change them with `SaveChanges()`:

```csharp
Connections.Shop.Customers.Where(c => c.City == "Oslo").OrderBy(c => c.Name).Dump();

Connections.Shop.Customers.Add(new Connections.ShopClient.Customer { Name = "Eve", City = "Bergen" });
Connections.Shop.SaveChanges();
```

A foreign key becomes a pair of navigation properties: `order.Customer` on the table that holds
the key and `customer.Orders` on the table it points to. When a table has two keys to the same
table, the names say which, such as `ParcelShippers` and `ParcelReceivers`. Load them as in any EF
Core code: add `using Microsoft.EntityFrameworkCore;` and `.Include(o => o.Customer)`.

Good to know:

- **Browse…** picks the file and enters its full path; type a relative path by hand.
- The row classes are named after the connection, not after the tables read: outside
  `Connections`, `Customer` of the connection `Shop` is `InvokletDatabases.Shop.Database.Customer`.
  The name stays when tables are added or changed, and changes only when the connection is renamed.
- Views, tables without a primary key and tables whose key can be `NULL` can be read but not
  changed. Computed columns are read but never written.
- **Read only** opens the file for reading only.
- Invoklet never creates the file at build time: a missing file fails the build with its full
  path.
- A relative path needs the script to be saved. **Test Connection** in **Tools → Connections**
  needs a full path.
- The script needs `Microsoft.EntityFrameworkCore.Sqlite`, which **Add to Script** adds in the
  release that fits the script's target framework: EF Core 8 for `net8.0`, 9 for `net9.0`, 10
  otherwise.

## PostgreSQL and SQL Server connections

A **PostgreSQL** or **SQL Server** connection is one connection string, with `${secret:name}` for
the password, and an optional **Schema** that limits what is read.

The form shows the string's main settings as fields above the whole text: **Host**, **Port**,
**Database**, **Username** and **Password** for PostgreSQL; **Server**, **Database**, **User** and
**Password** for SQL Server. A field changes only its own setting. Write other settings, such as
`SSL Mode=Require` or `TrustServerCertificate=true`, in the text; they are kept as they are.
Synonyms the server accepts are recognized, such as `Server` for `Host`.

A new connection starts with the server's defaults:

| Server | Default connection string |
| --- | --- |
| PostgreSQL | `Host=localhost;Port=5432;Database=postgres;Username=postgres` |
| SQL Server | `Server=localhost;Database=master;User Id=sa;TrustServerCertificate=true` |

**Sign in with** chooses how the connection signs in, and shows only the fields that way uses:

| Server | Ways to sign in |
|--------|-----------------|
| PostgreSQL | **Password**; **pgpass file** (no password field; the file named, else `PGPASSFILE`, else `~/.pgpass`); **Kerberos (GSSAPI)** (`Integrated Security=true`) |
| SQL Server | **SQL Server login**; **Windows (Integrated Security)** (`Integrated Security=true`, no user or password); **Microsoft Entra ID** (`Authentication=Active Directory Default`) |

The choice is stored in the connection string and read back from it. A string with no password
and no pgpass file opens as **Password** with the password empty; PostgreSQL then looks it up in
pgpass anyway.

Invoklet reads the database the way `dotnet ef dbcontext scaffold` does: tables, views, columns
with their types and defaults, keys and foreign keys. The connection becomes an EF Core context
like the SQLite one, such as `Connections.Shop.Customers`. The script needs the provider package,
`Npgsql.EntityFrameworkCore.PostgreSQL` or `Microsoft.EntityFrameworkCore.SqlServer`, which
**Add to Script** adds in the release that fits the script's target framework.

### Without a password in the string

- **PostgreSQL** reads the password from your pgpass file when the string has none: the file named
  by `Passfile=` or the `PGPASSFILE` variable, else `~/.pgpass` (`%APPDATA%\postgresql\pgpass.conf`
  on Windows). Each line is `host:port:database:user:password`. Invoklet and the script read it as
  you, so nothing is stored in Invoklet or in the script. When no line matches, the error names the
  `host:port:database:user` it looked for.
- **SQL Server** signs in as your Windows account with `Integrated Security=true`. On macOS and
  Linux that needs a Kerberos ticket (`kinit`), and the error says so when it is missing.

`${env:NAME}` and `${secret:name}` work anywhere in the string.

## PostgreSQL (SQL) connections

Use **PostgreSQL (SQL)** for parameterized queries through Dapper. In the plugin's connection form,
**Sign in with → pgpass file** keeps the password in the file. The suggested path is the standard
per-user file, and you can enter a different path. **Test Connection** and scripts expand `~` to
the current user's home directory.
