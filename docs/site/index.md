---
title: Overview
description: Invoklet is a free desktop scratchpad for C# and .NET on Windows, macOS and Linux, with IntelliSense, a debugger and rich .Dump() output.
---

# A desktop scratchpad for C# and .NET

Try a LINQ query, call an API or look into a database: write a few lines, press ++f5++ and see
what came back with `.Dump()`. Invoklet is free and open source, and runs on Windows, macOS and
Linux.

[Download Invoklet](https://github.com/tervforge/invoklet/releases){ .md-button .md-button--primary }
[Quick start](quick-start.md){ .md-button }

<figure markdown="span">
  [![Invoklet main window with a C# script in the editor and a table of results in the Results tab below it](assets/screenshots/overview_light.png#only-light)](assets/screenshots/overview_light.png "Open full-size screenshot")
  [![Invoklet main window with a C# script in the editor and a table of results in the Results tab below it](assets/screenshots/overview.png#only-dark)](assets/screenshots/overview.png "Open full-size screenshot")
</figure>

## Start here

1. [Install Invoklet](install.md). The first run finds or installs the .NET SDK and the
   debugger for you.
2. Follow the [quick start](quick-start.md): run a first script and read its output in five
   minutes.
3. Take the [tour of the window](tour.md), then open the [examples](examples.md) from the
   **Samples** section.

Coming from LINQPad? Your `.linq` queries [import with few or no changes](cli.md#importing-linq-queries),
and `.Dump()` works the way you expect.

## What you can do

**Explore data with LINQ.** Write statements, a whole program or a single expression. `.Dump()`
turns any value into tables you can fold, with live updates and progress bars.
[Output with Dump](results.md)

**Call an API.** Use plain HTTP, or generated OpenAPI/Swagger and gRPC clients, and browse the
contract before you call it. Credentials stay in the Secret Store, not in the script.
[HTTP and OpenAPI](connections-http.md) · [gRPC](connections-grpc.md)

**Look into a database.** Browse SQLite, PostgreSQL and SQL Server schemas and query them
through typed EF Core contexts.
[Database connections](connections-databases.md)

**Get help from the editor.** C# completion with automatic imports, live errors with lightbulb
fixes, rename and Go to Definition. Set breakpoints and step through the code when something
goes wrong.
[Editor](editor.md) · [Errors and quick fixes](analyzers.md) · [Debugging](debugging.md)

**Keep what works.** A script is a `.inv` file: your code, its packages and your notes in one
Markdown file that reads well on GitHub and in Obsidian. Add NuGet packages, typed arguments and
named sets of values.
[Scripts and kinds](scripts.md) · [Notes and preview](notes.md) · [Packages](dependencies.md) · [Arguments](arguments.md)

## C# and Visual Basic

Invoklet is built for C#. Visual Basic scripts compile, run and debug the same way, but
editor intelligence currently exists only for C#.

| Capability | C# | Visual Basic |
| --- | --- | --- |
| Run, kinds (Statements, Program, Expression) | Yes | Yes |
| Debugger (breakpoints, stepping, locals, watches) | Yes | Yes |
| NuGet packages, assembly references, namespaces | Yes | Yes |
| `.Dump()` and the Invoklet runtime helpers | Yes | Yes |
| Syntax highlighting, brace matching, folding | Yes | Yes (keyword-based folding) |
| Completion, signature help, quick info | Yes | No |
| Live diagnostics, analyzers, quick fixes | Yes | No (errors appear when you run) |
| Semantic highlighting, inlay hints | Yes | No |
| Rename, Find References, Go to Definition, Format Document | Yes | No |
| Snippets | Yes | No |

## Feedback and source code

Invoklet is free and open source under the GPL-3.0; see [Licenses](licenses.md). The code is on
[GitHub](https://github.com/tervforge/invoklet). Report bugs and suggest ideas in its
[issues](https://github.com/tervforge/invoklet/issues), and see what changed in the
[changelog](changelog.md).
