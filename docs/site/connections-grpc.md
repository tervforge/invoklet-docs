---
title: gRPC connections
description: Call gRPC services from Invoklet scripts with clients generated from server reflection.
---

# gRPC connections

Install the **gRPC** connector first; see [Connections](connections.md#1-install-the-connector-plugins).

A gRPC connection has a host and port, a **Use SSL** checkbox and metadata sent with every call.
The server must offer [server reflection](https://grpc.io/docs/guides/reflection/). Invoklet asks it
for its services when the script is opened or run, and generates the message and client classes
with `protoc` from the Grpc.Tools package, downloaded once from NuGet.

The connection's client has a property for each service, and its calls send the connection's
metadata:

```csharp
var item = await Connections.Inventory.Stock.GetItemAsync(new Inventory.V1.ItemRequest { Sku = "A1" });
item.Dump();
```

`Connections.Inventory.Channel` and `Connections.Inventory.CallInvoker` are there for anything
else, such as a client Invoklet didn't generate. The script needs the `Grpc.Net.Client` and
`Google.Protobuf` packages, which **Add to Script** adds.

## When the server changes

Invoklet keeps what it read from the server and does not ask again on its own. After the server's
services change, do one of the following:

- select the connection on the Dependencies window's **Connections** tab and choose **Refresh**;
- use **Test Connection** in **Tools → Connections**;
- in the command-line runner, pass `--refresh-connections`.

Open scripts that use the connection pick up the new classes at once. A server that can't be
read, because it is down, refuses the metadata or has no reflection, fails the build with the
reason, and the **Connections** tab shows it.

In **Tools → Connections**, double-click a gRPC service, method, or generated file to open its
source in [Assembly Explorer](assembly-explorer.md).
