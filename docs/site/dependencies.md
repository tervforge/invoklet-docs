---
title: Packages and references
description: Add NuGet packages, assembly references and namespace imports to a script with the Dependencies window.
---

# Packages and references

A script's dependencies live in its front matter: `packages`, `references` and
`namespaces`. You can edit them in the **Dependencies** window instead of typing YAML.

<figure markdown="span">
  [![The Dependencies window on the Packages tab: the local cache filtered on the left, online search results for Humanizer in the middle and the selected package's details and versions on the right](assets/screenshots/dependencies_light.png#only-light)](assets/screenshots/dependencies_light.png "Open full-size screenshot")
  [![The Dependencies window on the Packages tab: the local cache filtered on the left, online search results for Humanizer in the middle and the selected package's details and versions on the right](assets/screenshots/dependencies.png#only-dark)](assets/screenshots/dependencies.png "Open full-size screenshot")
</figure>

## Open the Dependencies window

Choose **Tools → Dependencies...** or press ++f4++. The window edits the script in the active
tab and has six tabs: **Packages**, **References**, **Namespace Imports**, **Arguments**,
**Compilation** (C# scripts only) and **Connections**.

Click **Save** to apply your changes, or **Cancel** to discard them. **Save** updates the front
matter, writes the file if it already has a name, and refreshes completion so the editor knows
the new types.

## NuGet packages

The **Packages** tab has three columns:

- **Left** — the packages already in this script, followed by the packages in your local
  NuGet cache. Type in *Search local package cache* to filter them.
- **Middle** — online search. Type in *Search online*: the search starts after a short pause,
  or at once when you press ++enter++. The arrow buttons page through the results. The drop-down
  picks the source: *All sources*, one enabled source, or *(configure sources...)*.
- **Right** — *Include Prerelease*, and the details of the selected package with a
  **Version** list.

Select a package and a version, then:

- **Add** puts the package in the script;
- **Update** changes the version of a package the script already uses;
- **Remove** takes it out of the script.

Each row also has small buttons for these actions: **+** adds the package, the circular arrows
update it and the bin removes it; hover over a button to see its name. A mark next to a package
shows that the script already uses it.

In the file, packages are stored as `PackageId: version` pairs:

```yaml
packages:
  Humanizer.Core: 2.14.1
```

When you run the script, Invoklet restores the packages itself, without `dotnet restore`, and
caches the result. Later runs with the same packages and code skip the restore and compile
steps. A package that is not in your local cache needs its package source to be reachable.

### Package sources

Choose *(configure sources...)* in the source drop-down to open **NuGet Package Sources**.
There you can add and remove sources, reorder them (**Move to Top**, **Move Up**,
**Move Down**), turn each one on or off, and set:

- **Name** and **Source** — a feed URL such as `https://example.com/nuget/v3/index.json`,
  or a local folder (use the **...** button);
- **Authentication** — *None*, or *Basic* with a username and a password or personal
  access token.

Invoklet uses these sources to search and to restore every script. It keeps them in its own
`NuGet.Config` in its data folder, which it creates the first time from your current NuGet
settings. Your global NuGet settings are not changed. See
[Where Invoklet stores data](data-locations.md).

## Assembly references

The **References** tab lists `.dll` files the script references. Type a path in
*Path to a .dll* or use **Browse…**, then click the **+** button. The bin button beside a
reference takes it out.

```yaml
references:
  - "C:/Tools/MyCompany.Utilities.dll"
  - $(CurrentQueryPath)/lib/Helpers.dll
```

- Only paths ending in `.dll` are used as assembly references.
- Other `.dll` files in the same folder that the referenced assembly depends on are found
  automatically.
- A relative path such as `lib/Helpers.dll` is relative to the `.inv` file, in the editor, the
  runner and the command line alike. An unsaved tab has no folder yet: save it first or use an
  absolute path.
- A missing DLL gives a warning and is not loaded. Compilation fails if the script needs types
  from it.
- Paths are written with `/`. Windows drive paths (`C:\Tools\Helpers.dll`) and UNC paths
  (`\\server\share\Helpers.dll`) are recognized too. On macOS and Linux, a Windows path gives an
  error; Invoklet does not guess where the drive is mounted. Drive-relative paths such as
  `C:lib/Helpers.dll` are rejected as ambiguous.
- On macOS and Linux, a backslash in a relative or Unix path can be part of a file name, so it is
  kept as it is. Use `/` between folders.
- **Save As** into another folder adjusts relative references so they still point to the same
  DLLs. Moving a script in the **Scripts** section does not adjust them, so check its references
  after a move. Referenced files are never copied.

The saved header keeps macros as they are. Invoklet expands them only when it looks for the
references, in the editor, the runner and the command line:

| Macro | Expands to |
| --- | --- |
| `$(CurrentQueryPath)` | The folder that contains the running `.inv` file. Requires a saved script; reported as an error for an unsaved tab. |
| `$(MyDocuments)` | Your Documents folder. |
| `$(RuntimeDirectory)` | The folder of the .NET runtime that Invoklet itself runs on. |

### Project references are not supported

Invoklet compiles scripts itself with Roslyn, without MSBuild, so a script cannot reference a
`.csproj` or `.vbproj`. If `references` contains one, the run stops with:

```text
Project references are no longer supported: MyLibrary.csproj. Reference the project's built .dll instead.
```

Build the project with your usual tools and reference the resulting `.dll` instead.

## Namespace imports

The **Namespace Imports** tab is a text box with one namespace per line, such as
`System.Text.Json`. These namespaces are imported for the whole script, as global `using`
directives in C# or project-level `Imports` in Visual Basic. They are saved in `namespaces` in
the front matter.

You rarely type them yourself. Accepting a completion item from another namespace, a
`using …;` [quick fix](analyzers.md#quick-fixes-and-the-lightbulb) and **Resolve All Usings**
(++ctrl+alt+u++) all add namespaces here. The
[default namespaces](inv-format.md#namespaces-imported-by-default) are always imported and don't
need to be added.

## Script arguments

The **Arguments** tab declares the values a script takes and names sets of them. See
[Script arguments](arguments.md).

## Compilation

The **Compilation** tab, shown for C# scripts only, has **Allow unsafe code**. It compiles the
script with C#'s `/unsafe` option, which pointers, `fixed` buffers and `sizeof` of your own
structs need, and is saved as `allowUnsafe: true` in the front matter. It is off unless the script
turns it on, also for imported LINQPad queries.

It is a compiler setting, not a sandbox: a script always runs with your full permissions.

## Connections

The **Connections** tab adds your saved connections (**Tools → Connections**) to the script, so
its code gets a client for each. It can also copy a script's connection into your own list. See
[Connections in a script](connections.md#connections-in-a-script).
