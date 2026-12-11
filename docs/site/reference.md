---
title: Menus and settings
description: Every Invoklet menu command and every page of Preferences.
---

# Menus and settings

This page lists the commands of each menu and the settings on each page of **Preferences**.
For keys, see [Keyboard shortcuts](shortcuts.md); for where files go, see
[Where Invoklet stores data](data-locations.md).

## Menu

The menu is the same on every system: at the top of the window on Windows and Linux, in the menu
bar on macOS. Every toolbar button and shortcut has a menu item too, and each item shows its
shortcut.

| Menu | Commands |
| --- | --- |
| **File** | New File, New Invoklet File, Open..., Quick Open..., Recent Files, Open Text File..., Import .linq Query..., Save, Save As..., Export Results as HTML..., Revert to Saved, Close Tab, Exit (++cmd+q++ on macOS) |
| **Edit** | Undo, Redo, Cut, Copy, Paste, Select All, Format Document, Format Selection, Go to Line..., Resolve All Usings |
| **View** | Toggle File Tree, Toggle Output Panel, Markdown Preview, Markdown Preview to the Side, Zoom In, Zoom Out, Reset Zoom |
| **Run** | Run / Continue, Stop, Execute Selection, Clear Results, Stop and Run Again, Debug Mode, Step Over, Step Into, Step Out, Pause, Run to Cursor |
| **Tools** | Dependencies..., Assembly Explorer..., Connections..., Secret Store..., Path Store..., Preferences... |
| **Help** | User Guide, Release Notes, Report an Issue, About Invoklet |

Commands that work on a script, such as Run or Zoom In, act on the active tab. On macOS the
menu bar holds only Invoklet's own commands: About Invoklet is under **Help**, and **File → Exit**
quits, from any Invoklet window.

## Preferences

Open **Tools → Preferences...**. Settings are grouped in a tree on the left; type in
*Search settings...* to find a page or a setting by its label, description, options, or value.
Invoklet opens the first matching page and highlights the matches. Changes apply immediately.

<figure markdown="span">
  [![The Interface page of Preferences: interface scale, appearance and the interface and editor themes](assets/screenshots/preferences_light.png#only-light)](assets/screenshots/preferences_light.png "Open full-size screenshot")
  [![The Interface page of Preferences: interface scale, appearance and the interface and editor themes](assets/screenshots/preferences.png#only-dark)](assets/screenshots/preferences.png "Open full-size screenshot")
</figure>

| Page | Settings |
| --- | --- |
| **Interface** | *Interface scale*, 90% to 200%, with *Reset to 100%* (see [Interface scale and shared code zoom](editor.md#interface-scale-and-shared-code-zoom)). *Appearance*: System, Dark or Light. *Interface theme* and *Editor theme* for the current appearance (defaults: *Invoklet Midnight* / *Invoklet Warm Light* and *Dark+* / *Light+*). More themes come as [plugins](themes.md). |
| **Interface → System** | What Invoklet does differently on this system. On Linux: *Native Wayland window* (on by default; see [Linux on Wayland](install.md#linux-on-wayland)) and, on KDE, *Remember window position and center dialogs*. |
| **Editor** | *Restore open tabs and unsaved changes* (on by default; see [Recovering unsaved tabs](editor.md#recovering-unsaved-tabs)). Font family, font size and *Code zoom*; show line numbers, code folding, tabs, spaces, end of line, column ruler (column 80); word wrap; *Accept completion when typing punctuation*; *New files* (File → New File): language and kind. |
| **Keyboard** | Every key binding, grouped by area, with Reset and conflict warnings; see [Keyboard shortcuts](shortcuts.md). |
| **Languages → .NET** | *Dotnet path* (auto-detected from `PATH` and standard installation directories) and *Debugger path* (the `netcoredbg` executable). Shared by C# and Visual Basic. |
| **Languages → .NET → C#** | *Inlay hints*; *Code fixes and refactorings (lightbulb)*; *Excluded diagnostic IDs*. See [Diagnostics and analyzers](analyzers.md#settings). |
| **Plugins** | Lists loaded and rejected plugins with verification status and diagnostics. Install plugins from the plugin feed or a `.nupkg` file, and enable, disable, or remove them; see [Install plugins](install-plugins.md). *Refresh* checks the inventory for changes. *Restart now* applies pending changes after the usual confirmation for unsaved work. |
| **Logging** | What Invoklet writes about its own work to the `logs` folder and the console: *Off* (nothing, and no log file), *Fatal errors only* (crashes of Invoklet itself and a start that failed; the default), *Errors*, *Warnings*, *Information* or *Debug* (everything, including parts of your scripts). Takes effect at once. |
| **Experimental** | *Invoklet analyzers (RPAD… warnings in C# scripts)*, off by default. The secret-output warning `INV0001` is always on and does not depend on this setting. |
| **Languages → .NET → Visual Basic** | No settings yet. |
