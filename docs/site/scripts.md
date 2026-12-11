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

You write a `Main` method and whatever else it needs: fields, helper methods and nested
types. In C#, Invoklet puts your code inside a generated class and calls `Main` for you.
`Main` can be static or not, and can take the command-line arguments, a cancellation token or
both:

| `Main` | Notes |
| --- | --- |
| `void Main()`, `async Task Main()` | The usual form. |
| `Main(string[] args)` | Receives the run's [script arguments](#script-arguments) as `--name value`, or the [CLI override](cli.md#script-arguments-and-options). |
| `Main(CancellationToken ct)`, `Main(string[] args, CancellationToken ct)` | `ct` is cancelled when you press **Stop**; see [Stopping a script](results.md#stopping-a-script). |
| `int Main(…)`, `async Task<int> Main(…)` | The returned number is the exit code; anything but 0 shows as *Exit code N*. |

If the script declares several `Main` overloads, Invoklet calls the one with the most
parameters, in this order: arguments and a token, a token, arguments, none. A `Main` inside
`#if DEBUG` or another conditional block counts only when the script's target framework defines
that symbol, just as for the compiler. `DEBUG` and `TRACE` are always defined.

```csharp
void Main()
{
    Console.WriteLine(Greet("Invoklet"));
}

string Greet(string name) => $"Hello, {name}!";
```

A static class with extension methods can sit next to `Main`, as in LINQPad. C# allows extension
methods only in a top-level class, so Invoklet compiles the script's static classes outside the
generated class; other types stay nested in it as usual.

The static classes still see the script's types, methods and fields by their simple names, but
only those marked `internal` or `public`. To extend a type of your own, declare it
`internal class Point …` rather than `class Point …`.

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

A Program script with no statement or method at the top level, written as an ordinary C#
program (`class Program { static void Main() … }`, with using directives and namespaces if you
like), is compiled exactly as written. The compiler then picks the entry point and reports a
missing or ambiguous one.

A new Program script starts with an empty `Main`. Switching a script to **Program** in the
toolbar wraps its code in `Main` (`async Task Main()` when the code uses `await`) and keeps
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

Invoklet keeps your scripts in the **Invoklet Queries** folder in your Documents folder, created
on first start. The **Scripts** section of the sidebar shows its `.inv` files and folders, and
refreshes when files change on disk. The **Samples** section lists the sample scripts that come with Invoklet,
grouped by folder; see [Examples](examples.md).

Right-click the Scripts tree to create C# or Visual Basic files and folders, rename, delete, or
*Show in File Manager*. Drag items to move them.

To open a script from another folder, use [File → Open...](#opening-scripts). To bring in
LINQPad queries, use **File → Import .linq Query...**; see
[Importing .linq queries](cli.md#importing-linq-queries).

## Opening scripts

Use **File → Open…** (++ctrl+o++, or ++cmd+o++ on macOS) to open a `.inv` file from any local
folder. The file stays where it is: opening it neither copies it into `Invoklet Queries` nor runs
it. If the file is already open, Invoklet switches to its tab and keeps any unsaved changes.

**File → Recent Files** lists the last 50 scripts you opened, newest first, and keeps them
across restarts. The full path tells apart scripts with the same name. **Clear Recent Files**
empties the list without deleting files or closing tabs. If a file was moved or deleted, its
entry reports an error; use **Open** to find it in its new place.

### Quick Open

**File → Quick Open…** (++ctrl+comma++, also on macOS) opens a script by name without leaving
the keyboard. Type part of the name, or the first letters of its words: `mfr` finds
`MyFirstReport` and `my_first_report`. The list narrows as you type, shows each script's folder
and when it last changed, and puts recent scripts first. Choose with ++up++ and ++down++, open
with ++enter++ (or **Open**), and close the box with ++esc++.

- **My scripts** searches your `Invoklet Queries` folder and recent scripts from anywhere else.
- **Samples** searches the sample scripts that come with Invoklet; a sample opens as an untitled
  copy.
- **Search inside** also finds scripts whose text contains what you typed.
- **Include other file types** adds the other files of `Invoklet Queries`; they open in the text
  editor.


## External file changes

When another program changes an open script, its tab follows the file. Invoklet checks when
you switch back to Invoklet from another program, and immediately when a script in
`Invoklet Queries` changes:

- A tab without unsaved changes reloads quietly: the code, the header (kind, target,
  packages) and the preview. **Undo** brings back the text the reload replaced.
- A tab with unsaved changes asks whether to **Reload** the file and lose your changes, or
  **Keep My Changes**. Keeping them is the default, and Invoklet doesn't ask again about the
  same version of the file.
- A running script, or a file that was deleted, is left as it is.
- If the file now holds a script in the other language (C# instead of Visual Basic, or the
  other way round), it reopens in a new tab in the same place.

If you keep your changes, the next save asks what to do:

- **Overwrite** replaces the version on disk with yours.
- **Save As…** keeps the version on disk and saves your tab under another name.
- **Cancel** stops the save and keeps your unsaved changes; so does a Save As that you cancel.

The same question comes with the automatic save before Run or Debug, and with the saves needed
before closing a tab or moving a file. Invoklet never merges the two versions.

**File → Revert to Saved** returns to the version on disk at any time, and asks first if that
drops unsaved changes. It has no default key; you can assign one in
[Preferences → Keyboard](shortcuts.md).


## Script arguments

Declare a script's arguments, their types and defaults, and named sets of values in the
**Arguments** tab of the Dependencies window; see [Script arguments](arguments.md). The script
reads them as typed properties of `Arguments`, such as `Arguments.Count`.

Run and Debug also pass them to the script's `args` as `--name value`; see
[How a run passes them](arguments.md#how-a-run-passes-them).


## Conditional code for Invoklet

Invoklet defines the `INVOKLET` preprocessor symbol for C# and Visual Basic scripts,
including scripts run with the command-line runner. Use it to keep Invoklet-only code in a
script that another tool also runs:

```csharp
#if INVOKLET
Console.WriteLine("Running in Invoklet");
#else
Console.WriteLine("Running elsewhere");
#endif
```

In Visual Basic, use `#If INVOKLET Then` with `#Else` and `#End If`.
