---
title: The .inv file format
description: Front matter fields, the run block and the rules Invoklet follows when it reads and writes a .inv script.
---

# The .inv file format

This page is the reference for `.inv` files: what Invoklet reads, what it writes back, and every
front matter field. You rarely need to edit these by hand, since the toolbar and the
Dependencies window change them for you.

## Structure

An Invoklet script is a plain-text `.inv` file. It is a Markdown document with:

1. a YAML **front matter** block between two `---` lines at the very top;
2. exactly one **run block**: a fenced code block whose info string is `csharp run` or
   `vb run`, matching the script's language;
3. any other Markdown you like, before or after the run block.


````markdown
---
version: "1.0"
language: csharp
targetSdk: latest
kind: Statements
---

# Monthly totals

Notes about what this script does.

```csharp run
var total = new[] { 120, 80, 45 }.Sum();
total.Dump("Total");
```

More notes after the code.
````

The file is Markdown-compatible and diffs cleanly in version control. You can read it in
[Obsidian](obsidian.md) or as a [Markdown preview on GitHub](notes.md#preview-on-github)
without a separate `.md` copy.

## How Invoklet edits the file

The editor shows only the code inside the run block. Invoklet keeps the Markdown before
and after the block exactly as it was and writes it back unchanged when it saves. The
front matter is changed through the UI: the **kind** drop-down in the toolbar, the
[Dependencies window](dependencies.md) and code fixes that add a namespace. To edit the
Markdown text around the code, use another text editor, for example
[Obsidian with the Invoklet Markdown plugin](obsidian.md).

When Invoklet saves a script, it writes the front matter again from the fields it knows,
in a fixed order. YAML comments and unknown fields in the header are not kept.

## Front matter

All fields are optional. A missing or empty value falls back to the default.

| Field | Default | Meaning |
| --- | --- | --- |
| `version` | `"1.0"` | Version of the file format. |
| `language` | `csharp` | `csharp` or `vb`. Must match the run block's info string. |
| `targetSdk` | `latest` | The .NET version the script runs on: `latest` for the newest installed stable SDK, or a framework moniker such as `net8.0`. The toolbar's SDK drop-down shows and changes it, and the [command-line runner](cli.md) follows it too. If that version isn't installed, the script runs on the newest SDK with a warning. See [Choosing the SDK](install.md#choosing-the-sdk-a-script-runs-with). |
| `kind` | `Statements` | `Statements`, `Program` or `Expression`. See [Scripts and kinds](scripts.md). |
| `packages` | none | NuGet packages as `PackageId: version` pairs. |
| `references` | none | Paths to `.dll` files. See [Packages and references](dependencies.md). |
| `namespaces` | none | Namespaces imported for the whole script, like global `using` (C#) or project-level `Imports` (VB). |
| `args` | empty list | String arguments passed to the script when running or debugging. CLI arguments can override this list for one invocation. |
| `arguments`, `argumentSets`, `selectedArgumentSet` | none | Declared, typed arguments and named sets of values. See [Script arguments](arguments.md#in-the-file). |
| `connections` | none | The script's connections: each a `name`, a `driver` (such as `http`, `grpc` or `sqlite`) and its `params`. Add them in the Dependencies window. See [Connections in a script](connections.md#connections-in-a-script). |
| `allowUnsafe` | `false` | C# only: `true` compiles the script with unsafe code allowed. Written only when on. See [Compilation](dependencies.md#compilation). |

Field names are case-sensitive camelCase (`targetSdk`, not `TargetSdk`). The values of
`language` and `kind` are case-insensitive. Unknown fields are ignored when the file is
read.

A complete header:

```yaml
---
version: "1.0"
language: csharp
targetSdk: net10.0
kind: Statements
packages:
  Humanizer.Core: 2.14.1
references:
  - $(CurrentQueryPath)/lib/MyHelpers.dll
namespaces:
  - System.Text.Json
  - System.Globalization
---
```

!!! warning "Invalid files are opened as plain text"
    Invoklet refuses to run a file that has no front matter, an unclosed front matter
    block, invalid YAML (for example `kind: Script`), or no run block for the declared
    language. The tab shows the whole file as text, the Results tab explains the
    problem, and the status strip says *Invalid document*. Fix the file and reopen it.

### The run block

The opening fence must be exactly three backticks, the language id, whitespace, and
`run` (for example `` ```csharp run ``). Variations such as `csharp runner` or
`csharprun` are not run blocks. Invoklet uses the first matching block in the file. Other
fenced blocks, such as `csharp` examples without `run`, are ordinary Markdown.

### Namespaces imported by default

C# scripts get the namespaces of the .NET SDK's implicit usings plus Invoklet's runtime
namespace: `System`, `System.Collections.Generic`, `System.IO`, `System.Linq`,
`System.Net.Http`, `System.Threading`, `System.Threading.Tasks` and `Invoklet.Runtime`.
Visual Basic scripts import the same list. Add anything else to `namespaces`, or let a
[quick fix](analyzers.md#quick-fixes-and-the-lightbulb) add it for you.

C# scripts compile with nullable reference types enabled and the default C# language
version of the selected SDK (for example C# 14 for .NET 10 and C# 15 for .NET 11).
The [C# 9 to C# 14](examples.md#c-9-to-c-14) and [C# 15](examples.md#c-15) examples show
what each version added.
