---
title: Security and privacy
description: What Invoklet scripts and plugins can do, where secrets are kept, and which network requests the app makes.
---

# Security and privacy

Invoklet runs code on your computer: your scripts, the NuGet packages they use and the plugins
you install. This page explains what that code can do, how Invoklet protects your secrets and
what the app sends over the network.

## Scripts and packages run as you

A script runs as an ordinary .NET program with your user account's permissions. It can read and
write your files, use the network and start other programs. Invoklet has no sandbox: the
*Allow unsafe code* option is a compiler setting, not a security boundary.

- Run only scripts you trust, especially ones that others share with you. Read a shared script
  before you run it.
- NuGet packages a script references run with the same permissions. Use packages and sources you
  trust; see [Package sources](dependencies.md#package-sources).
- A `.linq` query imported from elsewhere is a script like any other.

## Plugins

Connector and library plugins are .NET code that runs inside Invoklet with the same permissions.
Themes are data only and contain no code.

- No code from a package runs while it is listed, downloaded or reviewed. It runs only after you
  approve it and restart.
- Approval records a hash of the package contents. Invoklet checks it at every start and does not
  load a plugin whose files changed.
- Install plugins only from publishers you trust. See [Install plugins](install-plugins.md#safety).

## Secrets

The [Secret Store](secrets.md) keeps passwords, tokens and keys outside your scripts, in
`secrets.json` in Invoklet's data folder.

- On Windows the values are encrypted for your Windows account. On macOS and Linux the
  encryption key is kept in Keychain or the Secret Service.
- A script must be allowed before it reads a secret. Invoklet asks the first time, and you can
  revoke the permission in **Tools → Secret Store**.
- Invoklet warns (`INV0001`) when a script writes a secret to its output, because the output is
  saved with the script.
- Connections store `${secret:name}` placeholders, not the values, so a script you share carries
  no credentials.

Named paths in the Path Store are saved as plain text, and scripts read them without asking.

## Network requests

Invoklet sends no telemetry and has no account. It goes online only in these cases:

| When | Where | Why |
| --- | --- | --- |
| Once a day at start, and in **Help → About Invoklet** | `api.github.com` | Check for a newer Invoklet release. A notice appears when there is one. |
| You select **Install** in the first-run setup | `dot.net`, `builds.dotnet.microsoft.com`, GitHub | Download the .NET SDK and the netcoredbg debugger. A dialog asks first. |
| You open **Preferences → Plugins** or install a plugin | The Invoklet plugin feed on `tervforge.github.io`, or the feed in `INVOKLET_PLUGIN_FEED` | List, download and update plugins. No credentials are sent. |
| You search packages or a script restores them | Your NuGet sources, `nuget.org` by default | Find and download NuGet packages. |
| A script uses a gRPC connection for the first time | NuGet | Download the `Grpc.Tools` code generator once. |
| A script or a connection test runs | Wherever the script or connection points | Your own requests. |
| You choose **Help → User Guide** or another link | Your web browser opens the page | |

Logs stay on your computer, in the `logs` folder of Invoklet's
[data folder](data-locations.md). By default they hold only fatal errors; at the *Debug* level
they can include parts of your scripts. Attach a log to a bug report only after reading it.
