---
title: Installation and first run
description: Install Invoklet on Windows, macOS or Linux and set up the .NET SDK and netcoredbg.
---

# Installation and first run

Invoklet is a desktop application. To compile and run scripts it uses a .NET SDK installed
on your machine, and to debug them it uses the open-source
[netcoredbg](https://github.com/Samsung/netcoredbg) debugger. The first-run setup can
install both for you.

## Download

Download Invoklet from the [releases page](https://github.com/tervforge/invoklet/releases).
The newest release is at the top; pick the file for your system from its **Assets**
list:

=== "Windows"

    | File | What it is |
    | --- | --- |
    | `Invoklet-win-x64.msi` | Installer. Adds a Start Menu shortcut and an entry in *Add or remove programs*. A newer version installs over the old one. |
    | `Invoklet-win-x64.zip` | Portable build. Unzip it anywhere and run `Invoklet.exe`. Nothing is installed. |

=== "macOS"

    | File | What it is |
    | --- | --- |
    | `Invoklet-osx-arm64.dmg` | Disk image for Apple Silicon Macs (M1 and later). |
    | `Invoklet-osx-x64.dmg` | Disk image for Intel Macs. |

    Apple menu → **About This Mac** shows which kind of Mac you have.

=== "Linux"

    | File | What it is |
    | --- | --- |
    | `invoklet_<version>_amd64.deb` | Debian/Ubuntu package. Install it with `sudo apt install ./invoklet_*.deb` or your software center. It puts `invoklet` on `PATH` and adds a menu entry. |
    | `Invoklet-x86_64.AppImage` | Single-file portable build. Make it executable (`chmod +x`) and run it. Nothing is installed system-wide. |
    | `Invoklet-linux-x64.tar.gz` | Archive. Unpack it and run `Invoklet`. |

    The AppImage and tar.gz builds use the system Fontconfig library. On Debian or Ubuntu,
    install it with `sudo apt install libfontconfig1`.

## macOS

For a step-by-step walkthrough and solutions to common problems, see
[Installing Invoklet on macOS](install-macos.md).

1. Open the disk image for your Mac.
2. Drag `Invoklet.app` onto the `Applications` folder shown next to it.
3. Eject the disk image and start Invoklet from Applications.

The build is not yet signed or notarized with an Apple Developer certificate, so on the
first launch macOS may refuse to open it because it cannot verify the developer. To open
it anyway:

1. Open **System Settings → Privacy & Security**.
2. Click **Open Anyway** next to the message about Invoklet, then confirm.

macOS offers that button only for a while after a blocked launch. Depending on your
macOS version and security settings, it may not offer it at all. The disk image also
contains a `Read Me First.txt` with the same steps.

## Linux on Wayland

In a Wayland session, Invoklet runs natively on Wayland and draws its own window frames, with
rounded corners, a shadow, a border in the theme's colors and the same title bar in every window.
The pointer follows the desktop's cursor theme, and the interface uses the desktop's font.

If a window misbehaves, turn off **Preferences → Interface → System → Native Wayland window** and
restart Invoklet. It then runs through XWayland with the system's window frame. If Invoklet
doesn't start at all, start it with `INVOKLET_WAYLAND=0` instead.

On Wayland, only the desktop decides where windows go. On KDE, the setting **Remember window
position and center dialogs** on the same page adds two window rules to KDE's settings
(System Settings → Window Rules). KDE then restores the main window's position and opens dialogs
in the middle of the screen. Turning the setting off removes the rules.

## First run: .NET SDK and debugger

If startup takes a moment, a startup screen shows while Invoklet checks the installed tools and
reopens the scripts from your last session (*Opening scripts…*). The main window then appears
with all its tabs. If startup fails, the screen shows where the log is and a **Close** button.

When Invoklet starts, it checks two prerequisites:

- **.NET SDK** — Invoklet looks for `dotnet` on `PATH`, then in standard installation directories.
  The selected executable must report at least one SDK of version 6 or newer with `--list-sdks`.
  If you configure a specific executable, Invoklet uses that path.
- **netcoredbg** — Invoklet uses the debugger path from Preferences, if that file exists.

If both are present, the main window opens directly. If either is missing, a setup
window opens first. For each item it shows ✅ or ❌, a **Browse…** button to pick an
existing executable, and an **Install** button:

- **Install** for the .NET SDK downloads Microsoft's official `dotnet-install` script
  and installs the latest release (never a preview) of the newest .NET that Invoklet supports,
  .NET 11, for your user account: `%LOCALAPPDATA%\Microsoft\dotnet`
  on Windows, `~/.dotnet` on macOS and Linux.
- **Install** for netcoredbg downloads the latest release for your system from the
  [Samsung/netcoredbg](https://github.com/Samsung/netcoredbg/releases) GitHub releases
  and extracts it into Invoklet's data folder (see
  [Where Invoklet stores data](data-locations.md)).

Before anything is downloaded, a dialog shows the version and the destination folder; **Cancel**
installs nothing. Both installers need internet access, and you can cancel a long install.

You can also click **Continue to Invoklet** without installing anything, and set the paths
later in **Preferences → Languages → .NET** (*Dotnet path* and *Debugger path*). When
*Dotnet path* is empty, Invoklet looks for `dotnet` on `PATH`, then in the folder .NET was
installed to, then in your system's usual install folders, and finally in `~/.dotnet`.

!!! note "What works without each prerequisite"
    Without a .NET SDK, Invoklet cannot compile or run scripts. Without netcoredbg,
    normal runs work but debugging does not.

## Choosing the SDK a script runs with

A script runs on the .NET version named by its `targetSdk`. The SDK drop-down in the toolbar
above the editor shows that version and lets you change it:

- **latest (.NET 11.0.101)** — the newest installed stable SDK; the file keeps
  `targetSdk: latest`, so the script moves to a newer SDK when you install one.
- **.NET 8.0.400** and the other entries — the newest installed SDK of each .NET version
  from .NET 6 to .NET 11; picking one writes its version (`targetSdk: net8.0`) to the file.
  An SDK newer than .NET 11, a preview included, is not listed until Invoklet's C# compiler
  supports it.
- The list comes from the *Dotnet path* in **Preferences → Languages → .NET** (by default the
  `dotnet` on `PATH`). SDKs installed with a different `dotnet` don't appear.

If the version a script names isn't installed, the script runs on the newest SDK instead. The
Results tab starts with a warning, and the status strip shows *net6.0 (not available)*. The
[command-line runner](cli.md) follows the same rule. See [Front matter](inv-format.md#front-matter).

## Updating and uninstalling

Invoklet does not update itself, but once a day it checks for a newer release and shows a notice
above the editor when there is one; **Help → About Invoklet** checks too. To update, download
the new version from the [releases page](https://github.com/tervforge/invoklet/releases):

- **Windows installer**: install the new `.msi` over the old one. Uninstall from
  *Add or remove programs*.
- **Portable builds** (zip, AppImage, tar.gz): replace or delete the files.
- **Debian package**: install the new `.deb` the same way; remove it with your package
  manager.
- **macOS**: replace or delete `Invoklet.app` in Applications.

Your scripts and settings live outside the application folder, so updating or removing
Invoklet does not delete them. See [Where Invoklet stores data](data-locations.md).
