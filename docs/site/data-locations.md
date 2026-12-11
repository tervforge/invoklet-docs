---
title: Where Invoklet stores data
description: Where Invoklet keeps your scripts, settings, secrets, connections, logs and build output.
---

# Where Invoklet stores data

Your scripts live in your Documents folder. Everything else Invoklet keeps is in its data
folder, so updating or removing the app leaves it in place.

| What | Location |
| --- | --- |
| Your scripts | `Invoklet Queries` in your Documents folder |
| Settings, including Recent Files | `settings.json` in Invoklet's data folder |
| Drafts of open tabs and unsaved changes | `recovery` folder in Invoklet's data folder |
| NuGet sources | `NuGet.Config` in Invoklet's data folder |
| Your connections from **Tools → Connections** | `connections.json` in Invoklet's data folder |
| Secrets from **Tools → Secret Store** | `secrets.json` in Invoklet's data folder (`INVOKLET_SECRETS_FILE` points elsewhere) |
| Named paths from **Tools → Path Store** | `paths.json` in Invoklet's data folder (`INVOKLET_PATHS_FILE` points elsewhere) |
| Debugger installed by the setup window | `netcoredbg` folder in Invoklet's data folder |
| Files written by `Util.Cache` and `Util.SaveString`/`SaveBytes` | `UserData` folder in Invoklet's data folder |
| Logs | `logs` folder in Invoklet's data folder |
| Build output | `Invoklet` folder in the system temporary folder. A saved script keeps its build folder between runs; folders unused for 14 days are removed when Invoklet starts. |
| Build output of the `invoklet` command | `cli-builds` folder in Invoklet's data folder, one folder for each script; folders unused for 14 days are removed. |

Invoklet's data folder is:

| System | Folder |
| --- | --- |
| Windows | `%APPDATA%\Invoklet` |
| macOS | `~/Library/Application Support/Invoklet` |
| Linux | `~/.config/Invoklet` (or `$XDG_CONFIG_HOME/Invoklet`) |
