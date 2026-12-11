---
title: System requirements
description: Operating systems, processors and .NET SDKs that Invoklet needs to run scripts and debug them.
---

# System requirements

## Operating system

| System | Versions | Processors | Downloads |
| --- | --- | --- | --- |
| Windows | 64-bit Windows 10 or 11 | x64 | `.msi` installer, portable `.zip` |
| macOS | macOS 11 Big Sur or later | Apple Silicon and Intel | `.dmg` for each processor |
| Linux | 64-bit distributions with X11 or Wayland | x64 | `.deb`, AppImage, `.tar.gz` |

The application carries its own .NET runtime, so you don't need to install .NET to start it.
The AppImage and `.tar.gz` builds need the system Fontconfig library (`libfontconfig1` on
Debian and Ubuntu). See [Installation and first run](install.md#download) for which file to pick.

## .NET SDK for your scripts

Invoklet compiles your scripts with a .NET SDK installed on your machine.

- You need at least one SDK of **.NET 6 or newer**.
- A script can target any installed SDK from .NET 6 to .NET 11; see
  [Choosing the SDK](install.md#choosing-the-sdk-a-script-runs-with).
- C# 15 needs the .NET 11 SDK, C# 14 the .NET 10 SDK.
- No SDK yet? The first-run setup installs the latest .NET 11 for your user account.

## Debugger

Debugging uses the open-source [netcoredbg](https://github.com/Samsung/netcoredbg) debugger. The
first-run setup can download it for you. Without it, scripts run normally but cannot be
debugged.

## Network

Invoklet works offline once the SDK is installed. It goes online to install the SDK and the
debugger, to restore NuGet packages, to list and install plugins, and to check for a newer
release. See [Security and privacy](security.md#network-requests) for the full list.
