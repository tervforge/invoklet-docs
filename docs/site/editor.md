---
title: Editor
description: Syntax and semantic highlighting, completion, signature help, navigation, rename and formatting in the Invoklet editor.
---

# Editor

The editor is the code area of a tab. For C#, completion, live errors, navigation and
refactoring come from the Roslyn compiler, which follows your text as you type. Visual Basic
gets the simpler features described in [Visual Basic](#visual-basic).

<figure markdown="span">
  [![A highlighted C# script with the completion list open after a dot, Take selected and its documentation beside the list](assets/screenshots/editor-highlighting_light.png#only-light)](assets/screenshots/editor-highlighting_light.png "Open full-size screenshot")
  [![A highlighted C# script with the completion list open after a dot, Take selected and its documentation beside the list](assets/screenshots/editor-highlighting.png#only-dark)](assets/screenshots/editor-highlighting.png "Open full-size screenshot")
</figure>

## Running a selection and restarting

In a **Statements** or **Program** script, select some lines and choose
**Run → Execute Selection** (++ctrl+shift+e++, or ++cmd+shift+e++ on macOS). Only the selection
runs, as Statements, with the script's arguments, packages, namespaces and references. The file
is not saved.

- Select complete statements, with any declarations they need: nothing is kept from earlier runs.
- With a rectangular selection (hold ++alt++ while you select), only the selected columns run.
- In a Program script, the selected lines run without the rest of the script. A selection that
  uses a method, field, type or variable declared outside it fails to compile, and the output
  says why.
- The selection runs without the debugger. Expression scripts have nothing to select.

**Run → Stop and Run Again** (++alt+shift+x++, or ++cmd+shift+f5++ on macOS) stops the running
script, waits for it to end and runs the whole script again, in debug mode if that is on.
Pressing it again while the script is stopping does not queue a second run, and **Stop** cancels
the queued one. The new run saves first as usual; cancelling that save cancels the run.

You can change or remove both keys in **Preferences → Keyboard**.

## Recovering unsaved tabs

With **Preferences → Editor → Restore open tabs and unsaved changes** on (the default), Invoklet
saves your workspace on this computer when you exit normally. Restart Invoklet after changing the
setting.

On the next launch, Invoklet restores the tab order, the active tab, unsaved text, the caret and
selection, and script settings such as arguments, references and packages. Your script files are
not changed by this. Tabs without changes are read again from disk, and a file that has gone
missing can be recovered from its saved text. A tab you close with **Don't Save** is discarded.

When you close Invoklet with unsaved tabs, it asks once what to do with them:

- **Save All** saves every unsaved tab. Untitled tabs ask for a name, and files changed on disk
  ask as usual. If you cancel or a save fails, Invoklet stays open; files already saved stay
  saved.
- **Keep in Stash** closes without writing the files; the changes come back on the next launch.
- **Cancel** keeps Invoklet open.

!!! warning "Not an autosave"
    Recovery works when you exit Invoklet normally. The latest edits are not guaranteed after a
    crash or a forced quit. Results, running processes, undo history and separate text editor
    windows are not restored.

On startup, a notice above the editor says what was restored; **Dismiss** hides it.

??? details "How recovery works"
    - Recovery data is stored in the `recovery` folder of [Invoklet's data folder](data-locations.md).
      If the newest checkpoint is damaged, Invoklet falls back to the previous one.
    - Invoklet waits for a pending Save As or file move before writing the checkpoint. If writing
      fails, the window stays open so you can retry or save your work.
    - Each running Invoklet window keeps its own recovery data. On startup Invoklet restores the most
      recent session and also brings in the unsaved drafts of other windows closed since; a running
      window's drafts are left alone.
    - A draft of a file that is already open comes back as an untitled copy named after the file,
      so neither version is overwritten. It can't be saved over that file.
    - Another window's draft data is deleted once Invoklet has kept the restored drafts in two of
      its own checkpoints.
    - Draft data that cannot be read is kept unchanged, and the notice lists its folders so you can
      copy them.

## Highlighting

- **Syntax highlighting** uses TextMate grammars for both languages. Choose the color
  theme in **Preferences → Interface → Editor theme**; the defaults are *Dark+* and
  *Light+*.
- **Code inside strings** (C#): the expressions in an interpolated string, such as
  `{user.Name}` in `$"Hello, {user.Name}!"`, are colored like ordinary code; only the text
  around them keeps the string color.
- **Semantic highlighting** (C#) colors identifiers by what they are after Roslyn has
  analyzed the code: types, interfaces, methods, properties, fields, events and
  namespaces each get their own color.
- **Occurrences** (C#): when the caret is on a symbol, the other uses of that symbol in
  the script are highlighted.
- **Brace matching** highlights the matching bracket. ++ctrl+bracket-right++ jumps to it.
- **Toggle Line Comment** (++ctrl+slash++, ++cmd+slash++ on macOS) comments or uncomments every
  line the selection touches, or the caret's line, with `//` in C# and `'` in Visual Basic.

- **TODO comments** use an accent color for the marker and its description. The editor recognizes
  `TODO` in comments regardless of capitalization.
  Start typing `to` after `//` to autocomplete `TODO:` in C#.

## Editing C# strings

Press ++enter++ in the text of a C# string to insert a line break into its value.
The editor rewrites the literal when needed and places the caret after the break.
This works with ordinary, verbatim, raw, and interpolated strings. Use Undo to revert
the edit in one step. Inside an interpolation expression, Enter behaves as it does in
the surrounding C# code.

### Language highlighting inside strings

An editor clue gives a C# string the syntax colors of another language. Put the clue
on its own line immediately above a statement with one C# string literal.

| Language | Clue |
| --- | --- |
| SQL | `` //clue: `lang=sql` `` |
| XML | `` //clue: `lang=xml` `` |
| HTML | `` //clue: `lang=html` `` |
| JSON | `` //clue: `lang=json` `` |

The completion list offers `clue` after `//` and suggests `lang=` and the supported
language names as you type. To open the list manually, press ++ctrl+space++
(++ctrl+shift+space++ on macOS).

Clues work with ordinary, verbatim, raw, and interpolated strings. Inside an
interpolated string, expressions such as `{{tenantId}}` keep their C# highlighting.

```csharp
var tenantId = 42;

//clue: `lang=json`
var payload = $$"""
    {
        "tenantId": {{tenantId}},
        "enabled": true
    }
    """;

payload.Dump();
```

Results shows the JSON as text with `42` in place of `{{tenantId}}`.

!!! note
    Keep the hint directly above the statement. A blank line or another comment breaks
    the link. If the statement contains multiple string literals, they keep their usual
    C# highlighting.

## Completion

Completion (C#) opens automatically while you type:

- after `.` and `?.` for members, namespaces and static members;
- after `new ` for types you can construct, and after `override ` for members you can
  override (accepting one inserts a stub with a generated body);
- after `<` for generic type arguments;
- where an argument starts in a call, with `name:` for each parameter you can still pass by
  name;
- while you type an identifier or keyword.

Press ++ctrl+space++ (++ctrl+shift+space++ on macOS, where the system uses Control-Space to
switch input sources) to open it yourself. The list fits the context, so there are no member
suggestions inside strings or comments, for example. Members declared in your own script are
shown in bold, and overloads are combined into one entry.

**Matching**: the list matches the start of a name first, then any part of it, then the first
letters of its words: `ArgEnv` or `ae` finds `ArgumentsEnvironment`, and `SBu` finds
`StringBuilder`. When two items match equally well, `Dump` comes first.

**Automatic imports**: the list also offers types from namespaces that are not imported yet.
Types from the script's NuGet packages and references appear as soon as you type, and types
from .NET itself after three letters. Each shows its namespace, so when two libraries have a
type with the same name, you can pick the one you mean. Accepting one adds its namespace to the
`namespaces:` list in the front matter instead of inserting a `using` line.

**Commit characters**: with **Preferences → Editor → Accept completion when typing
punctuation** on (the default), typing punctuation such as `.`, `(` or `;` accepts the
selected item and then inserts the character. Space and `=` never accept an item. With the
option off, accept an item with ++enter++, ++tab++ or a click.

### Snippets

In C#, type a snippet keyword and press ++tab++ to expand it. The caret lands where you
continue typing.

| Keyword | Expands to |
| --- | --- |
| `for`, `foreach`, `while`, `do` | Loops |
| `if`, `ife` | `if` and `if`/`else` |
| `try`, `tryf` | `try`/`catch (Exception ex)` and `try`/`finally` |
| `sw` | `switch` with a `case` and `default` |
| `prop`, `propg` | Auto-property with `set` or `private set` |
| `class`, `interface`, `ctor` | Type and constructor skeletons |
| `using`, `lock` | `using (var resource = …)` and `lock (…)` blocks |

After `prop` or `propg` expands, ++tab++ moves from the type to the name, and ++enter++ or
++esc++ leaves the snippet.

Typing `{` does not insert `}`. Instead, pressing ++enter++ in a new, empty class, struct,
record or interface body offers a property template: ++tab++ inserts it, and any other key
leaves the code as it is.

## Signature help and quick info

- **Signature help** (C#) opens when you type `(` or `,` in a call, or with
  ++ctrl+shift+space++ (++cmd+shift+space++ on macOS). It picks the overload that matches the
  arguments typed so far, highlights the current parameter and shows its documentation. In a
  nested call such as `Send(new Message(` it shows the inner call, and the outer one again once
  you type the inner `)`. A named argument such as `timeout:` highlights that parameter. A long
  signature shows one parameter per line instead of running off the editor.
- **Quick info** (C#): rest the mouse pointer over a symbol for a moment to see its
  signature and documentation.
- **Inlay hints** (C#) show the inferred type next to `var` declarations and `foreach`
  variables. They are off by default; turn them on in **Preferences → Languages → .NET → C#**.

## Navigation and refactoring

These commands work on the symbol at the caret in C# scripts. The table shows the Windows and
Linux keys; see [Keyboard shortcuts](shortcuts.md) for macOS and for changing them.

| Command | Key | What it does |
| --- | --- | --- |
| Go to Definition / Implementation | ++f12++ | If the symbol has implementations (for example an interface method), goes to the implementation, or shows a menu when there are several. Otherwise goes to the definition. A definition outside your script opens decompiled in the [Assembly Explorer](assembly-explorer.md). |
| Find References | ++shift+f12++ | Shows a menu of every line in the script that uses the symbol; pick one to jump there. |
| Rename | ++f2++ | Opens a box over the name; the new name replaces every occurrence in the script as one undoable edit. |
| Format Document | ++shift+alt+f++ | Reformats the whole script with Roslyn's formatter. |
| Format Selection | ++ctrl+shift+f++ | Reformats the lines of the selection, or the line of the caret when nothing is selected; the rest of the script stays as it is. |
| Resolve All Usings | ++ctrl+alt+u++ | Adds the namespace for every unresolved type that has exactly one match. |
| Go to Line | ++ctrl+g++ | Asks for a line number and moves the caret there. |

In the **Scripts** section, ++f2++ renames the selected file instead: the key acts on the part
of the window that has focus.

## Find and replace

Press ++ctrl+f++ to search the script, or ++ctrl+h++ (++cmd+alt+f++ on macOS) to search
and replace. A search bar opens at the top of the editor; the arrow at its left shows or
hides the replace row. Text selected within one line becomes the search text.

<figure markdown="span">
  [![The search strip over the editor: word in the search field, the replacement row open, 10 of 10 matches, and every match highlighted in the code](assets/screenshots/editor-search_light.png#only-light)](assets/screenshots/editor-search_light.png "Open full-size screenshot")
  [![The search strip over the editor: word in the search field, the replacement row open, 10 of 10 matches, and every match highlighted in the code](assets/screenshots/editor-search.png#only-dark)](assets/screenshots/editor-search.png "Open full-size screenshot")
</figure>

- Every match is highlighted as you type, and the bar counts them, for example *3 of 10*.
- The buttons inside the search field turn on **Match case** (*Cc*), **Match whole words**
  (*W*) and **regular expressions** (*.\**).
- ++f3++ and ++shift+f3++, or the arrows, go to the next and previous match.
- **Replace** (++alt+r++) replaces the current match and moves to the next one;
  **Replace All** (++alt+a++) replaces every match as one undoable edit.
- ++escape++ closes the bar.

You can change all of these keys in **Preferences → Keyboard**, and the button tooltips show
the keys you set. In a narrow window, every button stays within reach.

## Folding, display and zoom

Marks beside the scroll bar show the errors, warnings, messages and breakpoints of the whole
script, and the current line while debugging. Click a mark to go to its line, or point at it to
see what it stands for. Where several lines share a mark, it shows the most important one.

- **Folding**: C# blocks of several lines fold at their braces. Visual Basic blocks fold at
  keyword pairs such as `Sub` … `End Sub`. Point at the folding column in the gutter to see the
  arrows of open blocks; a folded block always shows its arrow. Turn folding off with
  **Preferences → Editor → Show code folding**.
- **Display options** in **Preferences → Editor**: line numbers, visible tabs, spaces
  and line ends, a column ruler at column 80, word wrap, font size and font family.
- **Zoom**: hold ++ctrl++ (++cmd++ on macOS) and turn the mouse wheel, use **View → Zoom In**
  and **Zoom Out**, or use the percentage button at the right of the status strip. The button
  offers *Zoom In*, *Zoom Out*, *Reset (100%)* and presets from 50% to 200% of the font size
  set in Preferences.

### Interface scale and shared code zoom

**Preferences → Interface → Interface scale** changes the size of the interface,
including code, results, panels, dialogs, icons and click targets. The default is 100%;
choose a preset from 90% to 200%. The native macOS menu bar keeps its system size.

Code zoom works on top of the interface scale. All editor tabs and separate code windows share
it, and both settings are kept after a restart. Change it with the mouse wheel,
**View → Zoom In / Zoom Out** or the percentage button in the status strip.
**Preferences → Editor → Code zoom** shows the current value.

For example, font size 12 with interface scale 125% and code zoom 110% shows code at size 16.5.
Resetting one of the two leaves the other as it is; to return to the original size, reset both
to 100%.

## Visual Basic

Visual Basic scripts compile, run and debug like C# scripts, and the editor gives them syntax
highlighting, brace matching and keyword-based folding. There is no completion,
signature help, quick info, live diagnostics, quick fixes, semantic highlighting, inlay
hints, snippets, rename, navigation or formatting for Visual Basic yet. Compiler errors
appear in the Results tab when you run the script.

## Tabs and spaces

In **Preferences → Editor → Editing**, turn on **Use tab characters for indentation** to
indent with tabs, or leave it off to indent with spaces. **Indent / tab width** sets both the
indent size and the width of a tab (1–16 columns, default 4). The settings apply at once to open
editors, automatic indentation and C# formatting. They don't change existing text; use
**Format Document** to re-indent it.
