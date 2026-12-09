---
title: Examples
description: Downloadable .inv example scripts with explanations and expected output.
---

# Examples

These scripts are small and safe: they use only in-memory data, do not read or write
files, do not use the network and do not need NuGet packages. Each one is a complete
`.inv` file with a short explanation in its Markdown.

**To use one:** open the **Samples** section in the panel on the left and click a sample in its
folder. It opens as a new, unsaved script — nothing runs until you press **Run**, and nothing is
written until you save it, which asks where to put the copy. The examples on this page come with
Invoklet; you can also download one (right-click the link and save it if your browser opens the file
as text) and open it with **File → Open...**, or put it in the `Invoklet Queries` folder in your
Documents folder and open it from the **Scripts** section.

Numbers in the output are formatted with your system's culture, so you may see `49,90`
instead of `49.90`.

## quick-start.inv

[Download `quick-start.inv`](examples/quick-start.inv) · Statements · used in the
[quick start](quick-start.md)

Prints one line and dumps a two-row table.

```text
Hello from Invoklet! 2 languages are supported.
Supported languages
  Position | Name           | Letters
  1        | "C#"           | 2
  2        | "Visual Basic" | 12
```

## products-overview.inv

[Download `products-overview.inv`](examples/products-overview.inv) · Statements

LINQ over an in-memory product list, with a `record` declared after the statements.
Produces four Results blocks:

- **All products** — a table of five products with Name, Category, Price and InStock;
- **Out of stock** — a one-item list: `"Laptop stand"`;
- **By category** — three rows (Accessories, Displays, Peripherals) with Count,
  StockValue and a nested **Items** table per category;
- **Total stock value** — `2823.30`.

## program-kind.inv

[Download `program-kind.inv`](examples/program-kind.inv) · Program

A `void Main()` with a static helper method, a class and a record. Output:

```text
Inventory
  Name       | Quantity
  "Keyboard" | 5
  "Mouse"    | 5
Total items: 10
```

## expression-kind.inv

[Download `expression-kind.inv`](examples/expression-kind.inv) · Expression

A single LINQ expression with no `.Dump()` call and no semicolon. Invoklet renders the
result as a table with Number, Square and IsLarge for the even numbers 2 to 10; the
heading is the expression's own source text.

## debugging-loop.inv

[Download `debugging-loop.inv`](examples/debugging-loop.inv) · Statements · used in
[Debugging](debugging.md#practice-script)

A five-iteration loop that calls a local function, for practising breakpoints,
conditions, stepping and watches. Without the debugger it prints:

```text
i = 1, square = 1, running total = 1
i = 2, square = 4, running total = 5
i = 3, square = 9, running total = 14
i = 4, square = 16, running total = 30
i = 5, square = 25, running total = 55
Sum of squares 1..5
55
```

## C# 15

These three samples are in the **C# 15** folder of **Samples**. They target .NET 11
(`targetSdk: net11.0`) and need the .NET 11 SDK; on an older SDK they don't compile.

### unions.inv

[Download `unions.inv`](examples/unions.inv) · Statements

A `union Pet(Cat, Dog)` and a `switch` that handles both cases, then a union that holds
another union or a string. It prints:

```text
Tom the cat has 9 lives
Rex is a Beagle
Felix the cat has 7 lives
```

The **Pets** and **Lookups** blocks show the case each union holds, each cat or dog with
its own members.

### closed-hierarchies.inv

[Download `closed-hierarchies.inv`](examples/closed-hierarchies.inv) · Statements

A `closed record Shape` with three subtypes and a `switch` over them with no `_` fallback.
The **Areas** table lists Circle 7.07, Rectangle 6 and Square 16.

### more-csharp-15.inv

[Download `more-csharp-15.inv`](examples/more-csharp-15.inv) · Program

Labeled `break`, a collection expression with `with(...)` arguments and an extension
indexer. It dumps the pair `(3, 7)`, the names Ada, Grace and Linus (duplicates that differ
only in case removed) and the fourth even number, `6`.

## analyzer-diagnostics.inv

[Download `analyzer-diagnostics.inv`](examples/analyzer-diagnostics.inv) · Statements ·
used in [Diagnostics and analyzers](analyzers.md#example-a-missing-namespace)

**Not meant to run.** Open it to see a compiler error with a `using` quick fix. As
downloaded, Run stops with error `CS0103`; after the quick fix is applied, it prints
`{"Name":"Invoklet","Version":1}` and then reaches the parsing statements.

## live-output.inv

[Download `live-output.inv`](examples/live-output.inv) · Statements · used in
[Results and runtime helpers](results.md#live-updating-output)

A `Util.ProgressBar` and a `DumpContainer` that update in place for about one second,
then a **Processed values** list: 10, 20, 30, 40, 50. The progress bar ends at 100% with
the caption *Done*, and the status block reads `"Processed 5 of 5 items"`.

## sample-query.linq

[Download `sample-query.linq`](examples/sample-query.linq) · `.linq` query

A *Statements* query in the `.linq` format for trying **File → Import .linq Query...** or
`invoklet convert`. See [Importing .linq queries](cli.md#importing-linq-queries).

## Visual Basic

There is no Visual Basic download, but you can try one quickly: choose
**File → New RPad File → Visual Basic**, pick the *Statements* kind, and paste:

```vb
Dim names = {"Ada", "Grace", "Linus"}
For Each name In names
    Console.WriteLine($"Hello, {name}!")
Next
names.Select(Function(n) New With {.Name = n, .Letters = n.Length}).Dump("Names")
```

It prints three greetings and a **Names** table with each name and its length.
