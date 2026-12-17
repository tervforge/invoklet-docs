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
result as a table with Number, Square and IsLarge for the even numbers 2 to 10. With
*Head a dump with its expression* on, the expression's source text heads the table.

## debugging-loop.inv

[Download `debugging-loop.inv`](examples/debugging-loop.inv) · Statements · used in
[Debugging](debugging.md#practice-script)

A loop of five iterations that calls a local function, for practicing breakpoints,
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

## C# 9 to C# 14

The **C# 9** to **C# 14** folders of **Samples** show what each C# version added. Each sample
targets the oldest .NET whose C# has its features: C# 10 is the C# of .NET 6, C# 11 of .NET 7,
C# 12 of .NET 8, C# 13 of .NET 9 and C# 14 of .NET 10. C# 9 came with .NET 5, which Invoklet
doesn't run scripts on, so its sample targets .NET 6, whose C# 10 includes C# 9.

If that SDK isn't installed, the sample runs on the newest SDK you have, and both the editor and
`invoklet run` warn that the `targetSdk` isn't available. A newer C# compiles all of these
samples.

### records-and-patterns.inv

[Download `records-and-patterns.inv`](examples/records-and-patterns.inv) · Statements · C# 9

Records with value equality and `with` copies, an `init`-only property, target-typed `new`
and the `and`, `or`, `not` and relational patterns. The **Temperatures** table describes
-5 °C as freezing and 40 °C as too hot.

### record-structs-and-property-patterns.inv

[Download `record-structs-and-property-patterns.inv`](examples/record-structs-and-property-patterns.inv) · Statements · C# 10

A `record struct`, an extended property pattern (`{ Address.Country: "Norway" }`), a constant
interpolated string and lambdas with a natural type and an explicit return type.

### raw-strings-and-list-patterns.inv

[Download `raw-strings-and-list-patterns.inv`](examples/raw-strings-and-list-patterns.inv) · Statements · C# 11

A raw interpolated JSON string, list patterns that tell arrays apart by their shape, and a
UTF-8 string literal (`"héllo"u8` is 6 bytes).

### required-members-and-generic-math.inv

[Download `required-members-and-generic-math.inv`](examples/required-members-and-generic-math.inv) · Statements · C# 11

`required` properties, and one generic `Sum` for `int`, `double`, `decimal` and a `Money`
type of its own, through static abstract interface members.

### primary-constructors-and-collections.inv

[Download `primary-constructors-and-collections.inv`](examples/primary-constructors-and-collections.inv) · Statements · C# 12

A class with a primary constructor, collection expressions with `..` spreads, a `using` alias
for a tuple, a lambda with a default parameter and an inline array.

### params-collections-and-lock.inv

[Download `params-collections-and-lock.inv`](examples/params-collections-and-lock.inv) · Statements · C# 13

`params` spans and lists, a `lock` on the new `Lock` type from many threads, the `\e` escape,
`^` indexes in an object initializer and a `ref struct` that implements an interface.

### extension-members-and-field.inv

[Download `extension-members-and-field.inv`](examples/extension-members-and-field.inv) · Program · C# 14

Extension properties and a static extension method in an `extension` block, a property that
uses the `field` keyword, null-conditional assignment, `nameof(Dictionary<,>)` and a lambda
with an `out` parameter and no types.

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
`{"Name":"Invoklet","Version":1}` and then stops with an `OverflowException` on line 4.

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
**File → New Invoklet File → Visual Basic**, pick the *Statements* kind, and paste:

```vb
Dim names = {"Ada", "Grace", "Linus"}
For Each name In names
    Console.WriteLine($"Hello, {name}!")
Next
names.Select(Function(n) New With {.Name = n, .Letters = n.Length}).Dump("Names")
```

It prints three greetings and a **Names** table with each name and its length.
