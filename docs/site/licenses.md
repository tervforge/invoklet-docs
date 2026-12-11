---
title: Licenses
description: Invoklet's licenses, what they mean for your scripts and plugins, and where the third-party notices are.
---

# Licenses

Invoklet is free and open source. This page sums up the licenses; the license texts themselves
are in the [source repository](https://github.com/tervforge/invoklet) and take precedence over
this summary.

| Part | License |
| --- | --- |
| The Invoklet application and its source code | [GPL-3.0](https://github.com/tervforge/invoklet/blob/main/LICENSE) |
| `Invoklet.Runtime`, the library your scripts are compiled against (`.Dump()`, `Util`) | [MIT](https://github.com/tervforge/invoklet/blob/main/src/runtime/Invoklet.Runtime/LICENSE) |
| Invoklet from the Apple App Store, Mac App Store or Microsoft Store | [MPL-2.0](https://mozilla.org/MPL/2.0/), as an [additional permission](https://github.com/tervforge/invoklet/blob/main/APP-STORE-EXCEPTION.txt) under the GPL-3.0 |
| The [Invoklet Markdown plugin](obsidian.md) for Obsidian | MIT |
| Third-party components shipped with Invoklet | Their own licenses, listed in [THIRD-PARTY-NOTICES.txt](https://github.com/tervforge/invoklet/blob/main/THIRD-PARTY-NOTICES.txt) |

## What this means for your scripts

The only Invoklet assembly a script is compiled against and shipped with is
`Invoklet.Runtime`, which is MIT-licensed, so a program written in Invoklet can be distributed
under any license.

## What this means for the app

You may use, copy and share Invoklet freely. If you distribute a changed version of the
application, the GPL-3.0 applies to it: share its source code under the same license.

The installers show an [end-user agreement](https://github.com/tervforge/invoklet/blob/main/installer/EULA.txt)
that summarizes these terms. It adds no restrictions to the GPL-3.0.

## Contributing

Contributions are welcome under the
[Contributor License Agreement](https://github.com/tervforge/invoklet/blob/main/CLA.md); see
[CONTRIBUTING.md](https://github.com/tervforge/invoklet/blob/main/CONTRIBUTING.md).
