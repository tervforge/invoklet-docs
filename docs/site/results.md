---
title: Results and runtime helpers
description: Console output, .Dump() tables, DumpOptions, DumpContainer, progress bars, interactive input and other Util helpers.
---

# Results and runtime helpers

Every script is compiled against a small runtime library, `Invoklet.Runtime`. It provides
`.Dump()`, `DumpContainer`, `DumpOptions` and the `Util` class. Its namespace is imported
automatically, so none of these need a `using`. Scripts imported from `.linq` files usually
work as they are.

## The output tabs

Under the editor are three tabs:

- **Results** — console output and `.Dump()` blocks, in the order the script produces
  them. Text the script writes to `Console.Error`, compiler errors and unhandled
  exceptions are shown as errors. When the run ends, the status strip below shows the
  elapsed time and *Success*, *Cancelled*, *Compilation failed* or *Exit code N* when the
  script ends with a non-zero exit code.
- **Debugger** — the debugger panels; see [Debugging](debugging.md).
- **IL** — the IL disassembly of the last successful compile, as read-only text.

The button with the panel icon in the toolbar shows or hides the output area.

The **Output settings** gear at the right of the tabs holds these options. They apply at once,
without running the script again.

| Option | Default | Effect |
| --- | --- | --- |
| *Wrap long lines in results* | On | Output, errors and `.Dump()` text wrap at the pane's width instead of scrolling sideways. |
| *Head a dump with its expression* | Off | `people.Dump()` gets its source text, "people", as a heading with an accent bar. A heading you pass, as in `people.Dump("Team")`, always shows. |
| *Keep the last output after closing* | On | When off, no output is kept on disk: a script opened again starts with empty results. |

Each run starts with empty results either way. The same menu has the debugger's
[exception break options](debugging.md#breaking-on-exceptions).

## `.Dump()`

`.Dump()` renders any value in the Results tab and returns the same value, so you can put
it in the middle of an expression:

```csharp
var evens = Enumerable.Range(1, 10)
    .Where(n => n % 2 == 0)
    .Dump("Even numbers")      // renders the list ...
    .Sum();                    // ... and the chain continues
evens.Dump();
```

How values are shown:

- A collection of objects becomes a table with one column per public property or field.
  A collection of simple values becomes a two-column table (`#`, `Value`).
- The first row of each table and object shows its type and size (`String[2]`,
  `List<Int32> (2 items)`), an arrow to fold it and a **…** menu. A heading is a line above it.
- With the results focused, ++tab++ and ++shift+tab++ move through the arrows and menus, and
  ++enter++ or ++space++ uses the selected one.
- Nested objects and collections start folded: click the arrow to open one in place. Their values
  were read when `.Dump()` ran, up to **3 levels** deep by default, so they still open after the
  script has ended, and after a restart. Deeper values show as text.
- Collections show at most **1000 rows** by default; the rest is summarized as
  "… N more".
- Strings are shown in quotes and very long strings are shortened. `null` is shown as
  `null`.
- Dictionaries, enums, dates, numbers and booleans have their own formatting.

Without a label, a dump has no heading. Turn on *Head a dump with its expression* in the
**Output settings** menu to head it with the source text instead: `total.Dump()` is then headed
`total`.

### Overloads

| Call | Effect |
| --- | --- |
| `x.Dump()` | No heading, or the expression text with *Head a dump with its expression* on. |
| `x.Dump("label")` | Custom heading. |
| `x.Dump(5)` | Expands nested values 5 levels deep. No heading. |
| `x.Dump(5, 1)` | 5 levels deep; levels after the first start collapsed (click to expand). |
| `x.Dump("label", 5)` | Heading and depth. |
| `x.Dump(true)`, `x.Dump("label", true)` | Accepted for compatibility with imported scripts; the result looks the same as without `true`. |
| `x.Dump(new DumpOptions { … })` | Full control, see below. |

### `DumpOptions` and `Util.DumpDefaults`

```csharp
people.Dump(new DumpOptions
{
    Description = "People",
    MaxDepth = 2,
    MaxRows = 50,
    MembersToExclude = "Password,InternalId",
});
```

| Property | Meaning |
| --- | --- |
| `Description` | Heading text. |
| `MaxDepth` | Nesting levels to expand (default 3). |
| `CollapseTo` | Levels after this one start collapsed. |
| `MaxRows` | Maximum rows per collection (default 1000). |
| `MembersToInclude`, `MembersToExclude` | Comma-separated member names to show or hide. |
| `IncludePrivateMembers` | Also show non-public properties and fields. |
| `AlphabetizeMembers` | Sort columns by name. |
| `NoTotals` | Hide the row-count footer under tables. |
| `RepeatHeadersAt` | Repeat the header row every N rows. |
| `ForceExpansion` | Render expanded even for types that start collapsed by default. |
| `UseInvariantCultureForNumbers` | Format numbers with the invariant culture. |
| `FormatStrings` | Format strings for integers, real numbers, dates and times. |
| `ToDataGrid` | Accepted for compatibility with imported scripts; currently has no visible effect. |

To change the defaults for the rest of a run, set properties on `Util.DumpDefaults`, for
example `Util.DumpDefaults.MaxDepth = 5;`.

A type can control which members `.Dump()` shows by implementing `ICustomMemberProvider`.

## Clearing the results

**Run → Clear Results** (++ctrl+shift+l++, ++cmd+shift+l++ on macOS) empties the Results tab of
the current script. A new run clears it too.

## Saving the results

**File → Export Results as HTML…**, or **Save results as HTML…** in the Results tab's context
menu, saves all results as one HTML page in the colors of the current theme. The page opens in
any browser. The suggested name is the script's own, in its folder. If there are no results,
Invoklet says so instead of saving an empty page.

### A table as CSV

Every table has a **…** button in its first row. Choose **Export to CSV…** to save that table:

- The file starts with the column names, then one line per row, with the values as the results
  show them. `null` becomes an empty field, and a nested table becomes the text of its cell.
- A folded table is saved whole.
- The file is UTF-8 with a byte order mark, so Excel reads accented letters and other alphabets
  correctly.
- A value that a spreadsheet would read as a formula (starting with `=`, `+`, `@`, or `-` not
  followed by a number) gets a `'` in front, so opening the file cannot run it.

Output saved by an earlier version of Invoklet has the button in the header of the last column
instead.

## Highlights, styles and headings

`Util.Highlight`, `Util.HighlightIf`, `Util.WithStyle` and `Util.WithHeading` change how a value
looks in the output of `.Dump()`. They return a wrapper that is dumped like the value itself, so
they work on their own or inside what you dump, for example in a column of a table:

```csharp
Util.Highlight(42).Dump();                          // the theme's marker; Util.Highlight(x, "lightgreen") picks another color
Util.WithStyle("late", "color:red; font-weight:bold").Dump();
Util.WithHeading(orders, "Open orders").Dump();     // a heading above the value

orders.Select(o => new { o.Id, Qty = Util.HighlightIf(o.Qty, q => q < 5) }).Dump();
```

`Util.WithCssClass(value, "my-class")` gives a value a CSS class of your own, and
`Util.HtmlHead.AddStyles(css)` adds the rules for it to the output from that point on:

```csharp
Util.HtmlHead.AddStyles(".late { color: crimson; font-weight: bold; }");
Util.WithCssClass("overdue", "late").Dump();
```

The terminal runner shows the value and ignores the styles.

Use `Util.Code(source, language).Dump()` to show highlighted code in the results. The language
is a `CodeLanguage` value: `CSharp` (the default), `Sql`, `Json`, `Xml` or `PlainText`. The copy
icon in the top-right corner copies the source.

```csharp
Util.Code("SELECT Id, Name FROM Users;", CodeLanguage.Sql).Dump("SQL");
```

`HighlightIf` highlights only when the condition holds, and otherwise returns the value as it
is. In the [command-line runner](cli.md), a highlight has a yellow background, a heading is an
underlined line, and styles are ignored.

## Live-updating output

`DumpContainer` is a placeholder block. Dump it once, then change its content: the block
updates in place instead of adding a new one.

```csharp
var status = new DumpContainer("Starting...");
status.Dump("Status");
status.Content = "Halfway there";       // replaces the content in place
status.AppendContent("Still working");  // adds to it
status.ClearContent();                  // empties it
```

It also has `UpdateContent`, `Refresh`, `Style` (inline CSS for the block) and `DumpDepth`.

`Util.ProgressBar` works the same way:

```csharp
var progress = new Util.ProgressBar(0, "Processing").Dump();
for (var i = 1; i <= 5; i++)
{
    Thread.Sleep(200);
    progress.PercentComplete = i * 20;  // the same bar updates
}
progress.Caption = "Done";
```

The `live-output.inv` sample combines both. In the [command-line runner](cli.md), each update
is printed below the previous output instead of replacing it.

## Interactive input

A script can ask for input in the Results tab while it runs:

```csharp
var name = Util.ReadLine("Your name?");
var age = Util.ReadLine<int>("Your age?");
var secret = Util.GetPassword("Password?");   // typed text is masked on screen
$"{name} is {age}".Dump();
```

An input bar with the prompt appears under the output tabs, and the script waits. Type the
answer and press ++enter++. `ReadLine<T>` converts the answer with the invariant culture and
works for types such as `int`, `double`, `bool` and `DateTime`. If the run is cancelled before
you answer, the result is `null` (or the type's default value).

Input works in normal runs and in debug sessions. The command-line runner asks in the terminal:
the prompt goes to standard error and the answer is read from standard input, without echo for a
password.

## Other `Util` helpers

| Member | What it does |
| --- | --- |
| `Util.CurrentQueryPath` | Full path of the running `.inv` file, or `null` for an unsaved tab. |
| `Util.GetSecret(name)` | A secret saved in **Tools → Secret Store**; see [Secret Store](secrets.md). |
| `Util.Cache(func, key, duration)`, `Util.CacheAsync(…)` | Returns the cached result for `key`, or runs the function and caches its result. The cache is kept between runs; `duration` optionally limits how long. |
| `Util.SaveString`, `Util.LoadString`, `Util.SaveBytes`, `Util.LoadBytes` | Save and load files by name in Invoklet's per-user data folder. |
| `Util.Try(action)`, `Util.Try(func)` | Runs code and returns the exception instead of throwing it. |
| `Util.KeepRunning()` | Keeps the script running until the returned object is disposed, for timers or background work. |
| `Util.CancellationToken` | Cancelled when you press **Stop**; see [Stopping a script](#stopping-a-script). |
| `Util.Cmd(…)` | Runs an external program, streams its output into the Results tab and returns its exit code. An overload captures the output into a string instead. |

`Util.Cache` and the `Save…` methods write files under the `UserData` folder inside
Invoklet's data folder (see [Where Invoklet stores data](data-locations.md)).
Cached entries stay there until they expire or you delete the files.

## Stopping a script

**Stop** (++shift+f5++) ends a running script at once, unless the script listens for it. A
script that uses `Util.CancellationToken`, or a Program script whose `Main` takes a
`CancellationToken`, sees the token cancelled. It then has up to 3 seconds to close files,
connections and child processes before Invoklet ends it:

```csharp
async Task Main(string[] args, CancellationToken ct)
{
    using var connection = await OpenConnectionAsync();
    try
    {
        await ProcessAsync(connection, ct);
    }
    finally
    {
        Console.WriteLine("Closing the connection");
    }
}
```

The run still counts as cancelled. Under the debugger, Stop always ends the script at once.

<a id="sidebar-navigation"></a>
<a id="connections-in-a-script"></a>
<a id="connections_1"></a>
<a id="grpc-connections"></a>
<a id="grpc-connections_1"></a>
<a id="sqlite-connections"></a>
<a id="sqlite-connections_1"></a>
<a id="postgresql-and-sql-server-connections"></a>

## Connections

See [Connections](connections.md) for the sidebar, connection setup and typed clients.

<a id="secret-store"></a>

## Secrets

See [Secret Store](secrets.md) for credentials, storage and script access.
