---
title: Scripts and kinds
description: What an Invoklet script is, the Statements, Program and Expression kinds, and where scripts are kept.
---

# Scripts and kinds

A script is one `.inv` file: your code plus a few settings, such as the packages it uses. Each
script has a **kind** that decides how Invoklet turns the code into a program. Pick the kind in
the drop-down on the toolbar; Invoklet saves the choice in the file.

| Kind | Write | Good for |
| --- | --- | --- |
| [Statements](#statements) | Top-level statements, like a modern `Program.cs` | Most scripts; the default |
| [Program](#program) | A `Main` method with fields, helpers and types | Code you will move into a project later |
| [Expression](#expression) | One expression, without `;` | Quick queries; the result is dumped |

The file itself is Markdown, so notes can sit around the code. See
[The .inv file format](inv-format.md) for the details, and
[Notes and Markdown preview](notes.md) to read a script as a document.

## Statements

Top-level statements, like a modern C# `Program.cs`. You can declare local functions
and types after the statements.

```csharp
var words = new[] { "alpha", "beta", "gamma" };
words.Select(w => w.ToUpperInvariant()).Dump();
```

In Visual Basic, Invoklet wraps the code in a module with a `Sub Main`, so you write only
the statements:

```vb
Dim names = {"Ada", "Grace", "Linus"}
For Each name In names
    Console.WriteLine($"Hello, {name}!")
Next
names.Select(Function(n) New With {.Name = n, .Letters = n.Length}).Dump("Names")
```

## Program

You write a `Main` method and whatever else it needs: fields, helper methods, nested
types. In C#, Invoklet places your code inside a generated class and calls `Main` for you.
`Main` may be static or not, and may take the command-line arguments, a cancellation token, or
both:

| `Main` | Notes |
| --- | --- |
| `void Main()`, `async Task Main()` | The usual form. |
| `Main(string[] args)` | Receives the run's [script arguments](#script-arguments) as `--name value`, or the [CLI override](cli.md#script-arguments-and-options). |
| `Main(CancellationToken ct)`, `Main(string[] args, CancellationToken ct)` | `ct` is cancelled when you press **Stop**; see [Stopping a script](results.md#stopping-a-script). |
| `int Main(…)`, `async Task<int> Main(…)` | The returned number is the exit code; anything but 0 shows as *Exit code N*. |

If the script declares several `Main` overloads, Invoklet calls the one that takes the most:
arguments and a token, then a token, then arguments, then none. A `Main` under `#if DEBUG` or
another conditional symbol counts only when the script's target framework defines that symbol,
as it does for the compiler (`DEBUG` and `TRACE` are always defined).

```csharp
void Main()
{
    Console.WriteLine(Greet("Invoklet"));
}

string Greet(string name) => $"Hello, {name}!";
```

A static class with extension methods can sit next to `Main`, as in LINQPad. Invoklet then compiles
the script's static classes outside the generated class, because C# allows extension methods only
in a class that isn't nested; other types stay nested in it as usual. The static classes still see
the script's types, methods and fields by their simple names, but only those marked `internal` or
`public`: to extend a type of your own, declare it `internal class Point …` rather than
`class Point …`.

```csharp
void Main()
{
    Console.WriteLine(21.Twice());
}

static class NumberExtensions
{
    public static int Twice(this int value) => value * 2;
}
```

The same applies to generic extension methods, custom `GetAwaiter` methods used by an
asynchronous `Main`, and C# 14 extension blocks.

A Program script without any statement or method at the top level, written as an ordinary C#
program (`class Program { static void Main() … }`, with using directives and namespaces if you
like), is compiled exactly as written. The compiler picks its entry point and reports a missing
or ambiguous one.

A new Program script starts with an empty `Main`, and switching a script to **Program** in the
toolbar wraps its code in `Main` — `async Task Main()` when the code uses `await` — and keeps
methods and types after it. One **Undo** brings the old code back; a script that already has a
`Main` is left as it is.

In Visual Basic the code is compiled as written, so a Program script contains the whole
module (switching to Program wraps the code in one):

```vb
Module Program
    Sub Main()
        Console.WriteLine(Twice(21))
    End Sub

    Function Twice(value As Integer) As Integer
        Return value * 2
    End Function
End Module
```

## Expression

The whole block is one expression, written without a trailing semicolon. Invoklet
evaluates it and renders the result as if you had called `.Dump()` on it.

```csharp
Enumerable.Range(1, 10).Where(n => n % 2 == 0)
```

The [examples](examples.md) include one script of each C# kind.

## Where your scripts live

Invoklet shows the `.inv` files and folders inside **Invoklet Queries** in your Documents folder
(created on first start) in the **Scripts** section of the panel on the left. The tree refreshes
when files change on disk. The **Samples** section lists the sample scripts that come with Invoklet,
grouped by folder; see [Examples](examples.md).

Right-click the Scripts tree to create C# or Visual Basic files and folders, rename, delete, or
*Show in File Manager*. Drag items to move them.

To open a script from another folder, use [File → Open...](#opening-scripts). To bring in
LINQPad queries, use **File → Import .linq Query...**; see
[Importing .linq queries](cli.md#importing-linq-queries).

## Opening scripts

Use **File → Open…** (++ctrl+o++, or ++cmd+o++ on macOS) to open a `.inv` file from
any local folder. It stays in that folder; opening it does not copy it into `Invoklet Queries` or run it.
Opening an already-open path activates its existing tab and preserves unsaved changes.

**File → Recent Files** remembers the last 50 script paths, newest first, across restarts.
The full path distinguishes scripts with the same name. **Clear Recent Files** clears this history
without deleting files or closing tabs. If a file was moved or deleted, opening its old recent
entry reports an error; use Open to choose its new location.

**File → Quick Open…** (++ctrl+comma++, also on macOS) opens a script by name without leaving
the keyboard. Type part of the name, or the first letters of its words (`mfr` finds `MyFirstReport` and
`my_first_report`); the list narrows as you type and shows the folder of each script and when it was last changed, with the
recent scripts first. Use ++up++ and ++down++ to choose and ++enter++ (or **Open**) to open; ++esc++ closes the box.

- **My scripts** and **Samples** choose what is searched: the scripts folder and the recent scripts from anywhere else, and
  the sample scripts bundled with Invoklet (a sample opens as an untitled copy).
- **Search inside** also finds the scripts whose text contains what you typed.
- **Include other file types** adds the other files of the scripts folder; they open in the text editor.


## External file changes

When another program changes an open script, its tab follows the file. Invoklet checks
when you switch back to it from another program, and as soon as a script in the scripts
folder changes:

- A tab without unsaved changes reloads quietly: the code, the header (kind, target,
  packages) and the preview. **Undo** brings back the text the reload replaced.
- A tab with unsaved changes asks whether to **Reload** the file and lose your changes, or
  **Keep My Changes**. Keeping them is the default, and Invoklet doesn't ask again about the
  same version of the file.
- A running script, or a file that was deleted, is left as it is.
- If the file now holds a script in the other language (C# instead of Visual Basic or the
  other way round), it reopens in a new tab in the same place.

**File → Revert to Saved** goes back to the script as it is on disk at any time, asking
first if that drops unsaved changes. It has no default key; you can assign one in
[Preferences](shortcuts.md).

If you keep your changes, the next save asks whether to **Save As…**, **Overwrite** or
**Cancel**. This also applies to the automatic save before Run/Debug and saves required
before closing or file operations. Cancel or an unsuccessful Save As stops that operation
and keeps your unsaved changes. Overwrite explicitly replaces the disk version; Save As
keeps it and saves your tab under another name. Invoklet never merges the two versions.


## Script arguments

Declare a script's arguments, their types and defaults, and named sets of values in the
**Arguments** tab of the Dependencies window; see
[Script arguments](arguments.md). The script reads them as typed
properties of `Arguments`, such as `Arguments.Count`.

Run and Debug also pass them to the script's `args` as `--name value`; see
[How a run passes them](arguments.md#how-a-run-passes-them).


## Conditional code for Invoklet

Invoklet defines the `INVOKLET` preprocessor symbol for C# and Visual Basic scripts,
including scripts run through the CLI. Use it to keep Invoklet-specific code in a
script that is also used by another runner:

```csharp
#if INVOKLET
Console.WriteLine("Running in Invoklet");
#else
Console.WriteLine("Running elsewhere");
#endif
```

In Visual Basic, use `#If INVOKLET Then` with `#Else` and `#End If`.
