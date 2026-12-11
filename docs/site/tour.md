---
title: Tour of the window
description: The parts of the Invoklet window: sidebar, toolbar, editor tabs, the Results, Debugger and IL tabs, and separate windows.
---

# Tour of the window

<figure markdown="span">
  [![Invoklet main window with a C# script in the editor and a table of results in the Results tab below it](assets/screenshots/overview_light.png#only-light)](assets/screenshots/overview_light.png "Open full-size screenshot")
  [![Invoklet main window with a C# script in the editor and a table of results in the Results tab below it](assets/screenshots/overview.png#only-dark)](assets/screenshots/overview.png "Open full-size screenshot")
</figure>

The window has four parts:

1. the **sidebar** on the left, with your connections, scripts and samples;
2. the **tabs** of the open scripts;
3. the **toolbar and editor** of the selected tab;
4. the **output area** under the editor.

## Sidebar

The sidebar on the left has three sections. Each one folds, and they work the same way with the
mouse and the keyboard.

| Section | Shows | More |
| --- | --- | --- |
| **Connections** | Your saved connections, in groups you make | [Connections](connections.md) |
| **Scripts** | The scripts in your `Invoklet Queries` folder | [Where your scripts live](scripts.md#where-your-scripts-live) |
| **Samples** | The sample scripts that come with Invoklet | [Examples](examples.md) |

- Drag the line between two open sections to share the height differently.
- Move a connection to another group with its context menu, the keyboard or drag and drop. Groups
  are only for you: they do not change any script.
- Drag a connection onto the editor to add it to the script, like **Add to Script**.
- Invoklet remembers the heights and which sections, groups and folders are open.

**View → Toggle File Tree** shows or hides the sidebar.

## Toolbar

The toolbar above the editor holds, from left to right, the main controls of the tab:

- **Run** and **Stop** (++f5++ and ++shift+f5++);
- the **SDK** drop-down: the .NET version the script runs on (see
  [Choosing the SDK](install.md#choosing-the-sdk-a-script-runs-with));
- the **kind** drop-down: Statements, Program or Expression (see [Scripts and kinds](scripts.md));
- the **argument set** for the next run, when the script has arguments (see
  [Script arguments](arguments.md));
- the **debug mode** button (see [Debugging](debugging.md));
- the **preview** button (see [Markdown preview](notes.md#markdown-preview));
- the **output panel** button, which shows or hides the output area.

The debugger's stepping buttons follow them; see [Debugging](debugging.md).

## Output area

Under the editor are three tabs:

- **Results**: console output and `.Dump()` blocks; see [Output with Dump](results.md).
- **Debugger**: locals, watches, call stack and threads; see [Debugging](debugging.md).
- **IL**: the IL of the last successful compile.

The status strip under them shows the state of the last run and the time it took.
**View → Toggle Output Panel** (++ctrl+r++) shows or hides the output area.

## Tabs and windows

Each open script has a tab. A tab that is not selected shows its state where the selected tab
has its close button:

| Mark | Meaning |
| --- | --- |
| Grey dot | Nothing has happened to it |
| Coloured dot | Unsaved changes |
| Triangle | Running or being debugged |
| Two bars | Paused in the debugger |
| Warning sign | Its last run failed |

The tooltip names the state. Pointing at the tab brings the close button back.

Drag a tab along the strip to change the order. A line shows where it will go, and the strip
scrolls when you carry the tab to one of its ends.

### A tab in its own window

Drop a tab well below the strip, or outside the window, to open it in a window of its own.
**Move to New Window** in the tab's context menu does the same. That window shows only the tab's
editor and results; the sidebar stays in the main window.

- Closing the window, or the tab, puts the tab back into the main window as it was, unsaved
  changes included.
- New scripts always open in the main window. Opening a script that already has a window of its
  own brings that window forward.
- Closing the main window takes every tab back before asking about unsaved changes, and quits
  Invoklet. The next launch opens all tabs in the main window.
