---
title: Keyboard shortcuts
description: Default Invoklet keys on Windows, Linux and macOS, and how to change them.
---

# Keyboard shortcuts

Every shortcut can be changed in **Tools → Preferences... → Keyboard**. The page lists each
command with its key; type a new combination such as `Ctrl+Shift+R`, `Cmd+,` or `F6`, or clear
the field to remove the key. **Reset** brings back the default, and a warning appears under a
key that another command already uses. Only the keys you change are stored in `settings.json`.

The defaults follow common IDE conventions: ++f5++ runs, ++shift+f5++ stops, ++f10++ and ++f11++
step. On macOS, the Command key (++cmd++) takes the place of Control
where that is the Mac convention.

## General

| Command | Windows and Linux | macOS |
| --- | --- | --- |
| New File | ++ctrl+n++ | ++cmd+n++ |
| Open Script | ++ctrl+o++ | ++cmd+o++ |
| Quick Open | ++ctrl+comma++ | ++ctrl+comma++ |
| Save | ++ctrl+s++ | ++cmd+s++ |
| Save As | ++ctrl+shift+s++ | ++cmd+shift+s++ |
| Close Tab | ++ctrl+w++ | ++cmd+w++ |
| Exit | — (++alt+f4++ closes the window) | ++cmd+q++ |
| Dependencies | ++f4++ | ++f4++ |
| Preferences | — | ++cmd+comma++ |
| Toggle Output Panel | ++ctrl+r++ | ++cmd+r++ |
| Toggle Markdown Preview | ++ctrl+shift+v++ | ++cmd+shift+v++ |
| Toggle Markdown Preview to the Side | ++ctrl+alt+v++ | ++cmd+alt+v++ |
| Revert to Saved, Export Results as HTML, Assembly Explorer, Toggle File Tree, Zoom In, Zoom Out, Reset Zoom | — | — |

## Run and debug

| Command | Windows and Linux | macOS |
| --- | --- | --- |
| Run / Continue | ++f5++ | ++f5++ |
| Stop | ++shift+f5++ | ++shift+f5++ |
| Execute Selection (Statements, Program) | ++ctrl+shift+e++ | ++cmd+shift+e++ |
| Stop and Run Again | ++alt+shift+x++ | ++cmd+shift+f5++ |
| Step Over | ++f10++ | ++f10++ |
| Step Into | ++f11++ | ++f11++ |
| Step Out | ++shift+f11++ | ++shift+f11++ |
| Run to Cursor | ++ctrl+f10++ | ++cmd+f10++ |
| Clear Results | ++ctrl+shift+l++ | ++cmd+shift+l++ |
| Debug Mode, Pause | — | — |

On macOS, function keys may need the ++fn++ key, depending on your keyboard settings.

## Editor

| Command | Windows and Linux | macOS |
| --- | --- | --- |
| Find | ++ctrl+f++ | ++cmd+f++ |
| Replace | ++ctrl+h++ | ++cmd+alt+f++ |
| Find Next / Previous | ++f3++ / ++shift+f3++ | ++f3++ / ++shift+f3++ |
| Replace Next / All | ++alt+r++ / ++alt+a++ | ++alt+r++ / ++alt+a++ |
| Show Completion | ++ctrl+space++ | ++ctrl+shift+space++ |
| Signature Help | ++ctrl+shift+space++ | ++cmd+shift+space++ |
| Go to Definition / Implementation | ++f12++ | ++f12++ |
| Find References | ++shift+f12++ | ++shift+f12++ |
| Rename Symbol | ++f2++ | ++f2++ |
| Jump to Matching Bracket | ++ctrl+bracket-right++ | ++ctrl+bracket-right++ |
| Toggle Line Comment | ++ctrl+slash++ | ++cmd+slash++ |
| Surround With | ++ctrl+alt+j++ | ++cmd+alt+j++ |
| Format Document | ++shift+alt+f++ | ++shift+alt+f++ |
| Format Selection | ++ctrl+shift+f++ | ++cmd+shift+f++ |
| Go to Line | ++ctrl+g++ | ++ctrl+g++ |
| Resolve All Usings | ++ctrl+alt+u++ | ++cmd+alt+u++ |

If the script changes while Rename Symbol is in progress, Invoklet cancels the rename. Press ++f2++ again on the updated code.

## File tree

| Command | Windows and Linux | macOS |
| --- | --- | --- |
| Rename | ++f2++ | ++enter++ |
| Delete | ++del++ | ++cmd+backspace++ |

## Assembly Explorer

| Command | Windows and Linux | macOS |
| --- | --- | --- |
| Back / Forward | ++alt+left++ / ++alt+right++ | ++cmd+bracket-left++ / ++cmd+bracket-right++ |
| Search Types and Members | ++ctrl+shift+f++ | ++cmd+shift+f++ |
| Analyze | ++ctrl+r++ | ++cmd+r++ |
| Remove Assembly | ++del++ | ++cmd+backspace++ |
| Next / Previous Tab | ++ctrl+tab++ / ++ctrl+shift+tab++ | ++ctrl+tab++ / ++ctrl+shift+tab++ |

Save and Close Tab use the General keys above.

## Keys that follow the system

These are not listed in Preferences: text editing uses the platform's own keys (Undo, Redo,
Cut, Copy, Paste, Select All — with ++cmd++ on macOS), ++tab++ expands a snippet, and holding
++ctrl++ (++cmd++ on macOS) while turning the mouse wheel zooms the editor or while clicking a
name in the Assembly Explorer goes to its definition.
