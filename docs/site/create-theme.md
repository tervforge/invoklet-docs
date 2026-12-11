---
title: Create a theme
description: Make a light and dark palette for Invoklet, try it locally and pack it as a plugin.
---

# Create a theme

A theme is a data plugin. One package can contain a light palette, a dark palette and optional
TextMate editor themes. Start with a folder named `ocean` containing these three files.

### `invoklet-plugin.json`

```json
{
  "id": "example.theme.ocean",
  "version": "1.0.0",
  "displayName": "Ocean",
  "roles": { "theme": 1 },
  "assets": { "themes": ["ocean-dark.json", "ocean-light.json"] }
}
```

### `ocean-dark.json`

```json
{
  "id": "example.theme.ocean-dark",
  "name": "Ocean Dark",
  "base": "dark",
  "extends": "invoklet.theme.midnight",
  "colors": { "Invoklet.Sidebar.BackgroundBrush": "#162B36" }
}
```

### `ocean-light.json`

```json
{
  "id": "example.theme.ocean-light",
  "name": "Ocean Light",
  "base": "light",
  "extends": "invoklet.theme.warm-light",
  "colors": { "Invoklet.Sidebar.BackgroundBrush": "#E3F1F4" }
}
```

The plugin ID (the manifest's `id`) turns both palettes on or off on the Plugins page, and the
Interface page saves the ID of each palette. Use unique, stable IDs for your package and its
palettes.

To extend a palette from another package, put its palette ID in `extends` and its plugin ID (the
manifest's `id`, without a publisher prefix) in your manifest's `dependsOn` array. The two built-in
palettes this example extends are always available. See [Themes](themes.md) for TextMate assets and [Theme keys](theme-keys.md) for
the available colors, metrics and icons.

## Try it locally

Launch Invoklet with `--plugins-dev` and the path to the `ocean` folder. On Windows, run this
from the folder that contains `ocean`, substituting your executable path.

```powershell
& 'C:\path\to\Invoklet.exe' --plugins-dev (Resolve-Path ./ocean).Path
```

Check **Preferences → Plugins** for diagnostics and **Preferences → Interface** for Ocean
Dark and Ocean Light. Restart Invoklet after editing a file.

## Build a NuGet package

With the .NET 10 SDK, save this as `Ocean.csproj` in the same folder.

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <PackageId>example.theme.ocean</PackageId>
    <Version>1.0.0</Version>
    <Authors>Example</Authors>
    <Description>Ocean light and dark palettes for Invoklet.</Description>
    <IncludeBuildOutput>false</IncludeBuildOutput>
    <SuppressDependenciesWhenPacking>true</SuppressDependenciesWhenPacking>
  </PropertyGroup>
  <ItemGroup>
    <None Update="invoklet-plugin.json;ocean-dark.json;ocean-light.json"
          Pack="true" PackagePath="plugin/" />
  </ItemGroup>
</Project>
```

```sh
dotnet pack Ocean.csproj -c Release -o artifacts
```

Keep the manifest and project versions in sync. Include any extra theme assets under
`plugin/` with the relative paths used by your palette files. For example, package
`editor/ocean.json` at `plugin/editor/ocean.json`.

Quit the development instance and launch Invoklet normally. In **Preferences → Plugins**, select
**Install a plugin package from a file** and choose the generated `.nupkg`. Approve it and restart.
