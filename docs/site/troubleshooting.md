---
title: Troubleshooting
description: Solutions to common Invoklet problems with the .NET SDK, the debugger, packages, files and macOS.
---

# Troubleshooting

Find your symptom below. If nothing here helps, [report an issue](https://github.com/tervforge/invoklet/issues)
and attach the log from the `logs` folder (see [Where Invoklet stores data](data-locations.md)).

## No .NET SDK found

Symptoms: the setup window shows ❌ next to *.NET SDK*, the SDK drop-down in the toolbar
is empty and Run does nothing, or the command-line runner prints
`No .NET SDK found (checked dotnet --list-sdks).`

- Run `dotnet --list-sdks` in a terminal. Invoklet needs at least one SDK of version 6 or
  newer.
- If Invoklet cannot find the SDK in its standard locations, or you installed it in a custom
  folder, set the full path to the executable in
  **Preferences → Languages → .NET → Dotnet path**, for example
  `/usr/local/share/dotnet/dotnet` on macOS or `C:\Program Files\dotnet\dotnet.exe` on
  Windows.
- Or restart Invoklet and use **Install** in the setup window.

## The debugger does not start or breakpoints are ignored

See [Debugging → Troubleshooting](debugging.md#troubleshooting).

## "Invalid document"

The file is not a valid `.inv` document: the front matter is missing or not closed, the
YAML is invalid, a `kind` or `language` value is not supported, or there is no run block
for the declared language. The Results tab explains which. See
[The .inv file format](inv-format.md#front-matter).

## A package cannot be restored

Check the package ID and version, and that a source in
[Package sources](dependencies.md#package-sources) has the package and is reachable.
Restore warnings and errors are printed in the Results tab.

## `Project references are no longer supported`

Reference the project's built `.dll` instead. See
[Project references are not supported](dependencies.md#project-references-are-not-supported).

## macOS refuses to open Invoklet

The package is ad-hoc signed but has no Apple Developer ID certificate or notarization.
See [Installing Invoklet on macOS](install-macos.md#3-allow-the-first-launch).

## No completion or underlines

These features exist only for C#. Check the `language` of the script; Visual Basic has
no live analysis yet. For C#, give the background analysis a moment after typing, and
check that the file is a valid document.
