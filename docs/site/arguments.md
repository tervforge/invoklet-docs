---
title: Script arguments
description: Declare typed arguments for an Invoklet script, read them in code and keep named sets of values.
---

# Script arguments

Give a script inputs instead of editing its code before each run. Declare the arguments once in
the **Arguments** tab of the [Dependencies window](dependencies.md) (++f4++), then read them as
typed properties of `Arguments`.

## Declare arguments

**Declared arguments** lists each argument with its *Name*, *Type* and default *Value*. Types are
`string`, `int`, `bool`, `double`, `decimal`, `datetime`, `timespan`, `string[]` (one item per
line) and `enum`. For an `enum`, type its values separated by commas, such as `dev, test, prod`,
and pick the default from them. An empty value means the argument has no default. The **+**
button adds an argument and the bin button beside a row removes it.

## Read them in the script

The script reads them as typed properties of `Arguments`, named in PascalCase. An `enum`
argument gets an enum type of its own: `environment` is `Arguments.Environment` of type
`ArgumentsEnvironment`, with values such as `ArgumentsEnvironment.Prod`.

```csharp
if (Arguments.Verbose)
    Console.WriteLine($"Deploying to {Arguments.Environment}, {Arguments.Count} times");
```

## Argument sets

Argument sets are named groups of values, such as `smoke`. Add one with **+** and remove it with
**−**. A set gives a value for some arguments and leaves the others at their defaults.
**Next run uses** picks the set for the next run, or **Defaults** for none.

## How a run passes them

A run passes each argument as `--name value`, and a list as `--name` once per item. An argument
without a value in the set or a default is left out. C# top-level Statements and a Program's
`Main(string[] args)` receive these strings in `args`; Visual Basic Statements and
`Sub Main(args As String())` receive them too.

On the command line, `--args-set NAME` picks a set, and arguments after the script replace them
all; see [Script arguments and options](cli.md#script-arguments-and-options).

## In the file

The declarations and sets are saved in the script's front matter:

```yaml
arguments:
  - name: environment
    type: enum
    default: dev
    values:
      - dev
      - test
      - prod
  - name: count
    type: int
    default: "1"
  - name: verbose
    type: bool
argumentSets:
  smoke:
    environment: test
    verbose: "true"
selectedArgumentSet: smoke
```
