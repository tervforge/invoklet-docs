---
title: HTTP and OpenAPI connections
description: Call HTTP APIs and OpenAPI/Swagger services from Invoklet scripts through ready clients.
---

# HTTP and OpenAPI connections

Install the **HTTP/OpenAPI** connector first; see [Connections](connections.md#1-install-the-connector-plugins).

## HTTP connections

An HTTP connection has a base address, headers sent with every request and a timeout. In a
script it is an `HttpClient` with those already set:

```csharp
var invoices = await Connections.Billing.GetStringAsync("invoices");
invoices.Dump();
```

## OpenAPI/Swagger connections

An **OpenAPI/Swagger** connection has the same settings as an HTTP one (`baseAddress`, `headers`,
`timeout`). Invoklet looks for the API's description at the usual addresses under the base
address, such as `openapi.json`, `swagger.json`, `swagger/v1/swagger.json` and `v3/api-docs`, and
sends the connection's headers.

The script gets a method for each operation and a class for each schema. Request and response
bodies are JSON:

```csharp
var pets = await Connections.Pets.ListPetsAsync("dog");
var added = await Connections.Pets.AddPetAsync(new Connections.PetsClient.Pet { Name = "Rex" });
```

- A failed call throws an `HttpRequestException` with the status and the response body.
- The connection is also an `HttpClient`, so you can call anything the description leaves out.
- **Tools → Connections** lists the operations by tag with their parameters, request bodies and
  responses, and the models.
- Invoklet reads OpenAPI 3 and Swagger 2 descriptions in JSON. YAML descriptions are not read.
