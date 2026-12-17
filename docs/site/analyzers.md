---
title: Diagnostics and analyzers
description: Compiler diagnostics, Roslyn IDE analyzers and quick fixes in C# scripts.
---

# Diagnostics and analyzers

While you edit a C# script, Invoklet analyzes it in the background and underlines problems.
This page explains where those messages come from, how quick fixes work, and what the
analysis does not promise.

<figure markdown="span">
  [![An error underline on the unknown JsonSerializer, with the lightbulb menu offering using System.Text.Json and other fixes](assets/screenshots/diagnostics_light.png#only-light)](assets/screenshots/diagnostics_light.png "Open full-size screenshot")
  [![An error underline on the unknown JsonSerializer, with the lightbulb menu offering using System.Text.Json and other fixes](assets/screenshots/diagnostics.png#only-dark)](assets/screenshots/diagnostics.png "Open full-size screenshot")
</figure>

## Three kinds of analysis

| Source | IDs | Where you see it | When |
| --- | --- | --- | --- |
| C# compiler | `CS…` (for example `CS0103`) | Editor underlines; also printed in the Results tab when you run | While you type and on every run |
| Roslyn IDE analyzers | `IDE…` | Mostly as lightbulb suggestions; many have no underline | While you type |
| Assembly Explorer analysis | none | The Assembly Explorer's analysis pane | When you ask for it |

**Compiler diagnostics** are the same errors and warnings the build reports. In the
editor they appear about half a second after you stop typing. When you run, Invoklet
prints every compiler diagnostic in the Results tab as
`(line,column): severity ID: message`, with line numbers counted in the code block. Any
error stops the run; warnings do not.

**Roslyn IDE analyzers** are the same `IDE` suggestions you know from Visual Studio, such as
"use `var`" or "remove unnecessary using". Most of them are *hidden*: they draw no underline,
but offer a lightbulb fix on the caret's line.

**Assembly Explorer analysis** is a different tool: it searches compiled assemblies for
code that uses, reads, assigns or implements a member. See
[Assembly Explorer](assembly-explorer.md#analyze).

!!! info "Live analysis is C# only"
    Visual Basic scripts have no live diagnostics. Their compiler errors appear in the
    Results tab when you run.

Hover over an underline to read its message. The tooltip shows only the message, not the
diagnostic ID.

## Example: a missing namespace

Download [`analyzer-diagnostics.inv`](examples/analyzer-diagnostics.inv) and open it.
**It is meant to be read in the editor, not run.** The code block is:

```csharp
var settings = JsonSerializer.Serialize(new { Name = "Invoklet", Version = 1 });
Console.WriteLine(settings);

var small = byte.Parse("300");
var large = int.Parse("3000000000");
Console.WriteLine($"{small} {large}");
```

What you see in the editor:

- **Line 1** has an error underline: `JsonSerializer` is not in scope because
  `System.Text.Json` is not imported. If you run now, the Results tab shows
  `(1,16): error CS0103: The name 'JsonSerializer' does not exist in the current context`
  and nothing runs.
- **Lines 4 and 5** have no underline, although both fail when they run: `300` does not fit in a
  `byte`, and `3000000000` does not fit in an `int`, so `Parse` throws an `OverflowException`.
  The compiler cannot see what a string holds, and no analyzer checks it. This is what
  [analysis does not promise](#what-analysis-does-not-promise).

### Applying the quick fix

1. Put the caret on line 1. A lightbulb appears in the gutter on that line.
2. Click the lightbulb. The menu lists the fixes for that line, grouped by kind, with
   `using System.Text.Json;` first.
3. Choose `using System.Text.Json;`.

Invoklet adds `System.Text.Json` to the `namespaces:` list in the script's front matter
rather than inserting a `using` line into the code, and the error disappears.

## Quick fixes and the lightbulb

The lightbulb shows only on the line that holds the caret, and only when that line has
something to offer. Clicking it opens a menu, and nothing changes until you choose an entry.
The entries are Roslyn's built-in fixes and refactorings, for example:

- add a missing namespace (written to the front matter, as above);
- generate a missing variable or method;
- implement an interface or abstract class;
- refactorings offered at the caret position, such as conversions between equivalent
  forms of code.

Refactorings appear when the caret rests for a moment; fixes appear after the background
analysis of your edits.

- **Fix All** appears when an action can fix the same problem in several places. Choose the
  method, class or whole script to fix every match there.
- **Suppress in this script** adds a directive that turns the warning off at the start of the script.
- **Hide fixes in all scripts** removes that rule's actions from the lightbulb menu.

To add every missing namespace at once, use **Resolve All Usings** (++ctrl+alt+u++). It
adds the namespace for each unresolved type that has exactly one candidate.

## A secret written to the output

What a run writes is shown in the results and saved with the script's output, so a secret
written there is no longer kept only in the Secret Store. Invoklet warns about it with `INV0001`,
which is always on.

The warning appears when a secret reaches `.Dump()`, `Console.Write` or `WriteLine` (also on
`Console.Error`), `Debug.Write*` or `Trace.Write*`. A secret is the value of `Util.GetSecret`, or
a connection string that contains `${secret:…}`. Invoklet follows it through variables, strings
built from it, `?:` and `??`, but not into methods of your own. A value computed from a secret,
such as its length, is not a secret.

The lightbulb offers two fixes:

- **Remove .Dump() of the secret '…'** removes only the `.Dump()` call:
  `Util.GetSecret("api").Dump();` becomes `Util.GetSecret("api");`, and a line left as just
  `token;` is removed.
- **Remove the output of the secret '…'** removes a line that writes the secret.

## Settings

Open **Preferences → Languages → .NET → C#**:

| Setting | Effect |
| --- | --- |
| *Code fixes and refactorings (lightbulb)* | Turns the lightbulb on or off. Underlines are not affected. |
| *Excluded diagnostic IDs* | One ID per line, such as `IDE0007`, matched exactly but ignoring case. Hides lightbulb fixes for those diagnostics; underlines stay. Refactorings have no diagnostic ID, so they can't be excluded here. The default list contains `IDE0055` (formatting). |
| *Inlay hints* | Shows or hides inferred types next to `var` and `foreach` variables. Off by default. |

## What analysis does not promise

- IDE analyzers find **specific** patterns. A clean editor does not mean the script is
  correct.
- IDE analyzers run only in the editor, not when the script compiles. They never stop a run
  and don't appear in the Results tab or in the [command-line runner](cli.md).
- Analysis runs after a short pause in typing, so underlines can lag a moment behind fast
  edits.
