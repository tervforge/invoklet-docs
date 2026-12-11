---
title: Secrets and paths
description: Keep credentials in the Secret Store and machine-specific paths in the Path Store, and control which scripts may read them.
---

# Secrets and paths

Keep passwords, tokens and keys out of your scripts: save them once in **Tools → Secret Store**
and read them by name.

```csharp
var token = Util.GetSecret("billing-api");
```

For files and folders that live in a different place on each machine, use the
[Path Store](#path-store).

<figure markdown="span">
  [![The Secret Store window: three secrets by name, the selected one's value hidden](assets/screenshots/secret-store_light.png#only-light)](assets/screenshots/secret-store_light.png "Open full-size screenshot")
  [![The Secret Store window: three secrets by name, the selected one's value hidden](assets/screenshots/secret-store.png#only-dark)](assets/screenshots/secret-store.png "Open full-size screenshot")
</figure>

The Secret Store window lists the names of your secrets. Select one to change its name or value;
the value stays hidden until you tick **Show**. **Add** and **Remove** change the list, **Save**
saves it and **Cancel** drops your changes. Names ignore letter case: two names must differ in more
than case, and `Util.GetSecret` finds a name in any case. If another Invoklet window changed the store meanwhile,
**Save** says so instead of overwriting it.

The secrets belong to you on this computer and live outside every script, in `secrets.json` in
Invoklet's data folder (see [Where Invoklet stores data](data-locations.md)). On
Windows the values are encrypted for your Windows account. If a secret is missing, Invoklet
can prompt for its value. If no value is supplied, `Util.GetSecret` throws `KeyNotFoundException`.
The command-line runner reads the same store. To use another file, for example on a build server, set the
`INVOKLET_SECRETS_FILE` environment variable to its path.

On macOS and Linux, Invoklet uses Keychain or the Secret Service to store the encryption key. If
the keychain is unavailable, Invoklet warns that a new or already unencrypted store is saved as
plain text with permissions limited to your account. If an encrypted store's key is unavailable,
saving fails and leaves the existing file intact.

When a script calls `Util.GetSecret`, Invoklet or the CLI returns the requested value without
passing the encryption key to the script. Starting the app or listing secret names does not
require unlocking the keychain.

## Script access

Allow only a script you trust: a script can send what it reads anywhere. The first time a script
reads a secret, or saves one with `Util.SetSecret`, Invoklet asks:

| Answer | Effect |
| --- | --- |
| **Don't Allow** | The script gets `UnauthorizedAccessException`; the next run asks again. |
| **Allow Once** | Allowed until Invoklet is closed. |
| **Always Allow** | Remembered for this version of the script. |

Good to know:

- Your own edits, saved in Invoklet, keep the script allowed. If another program changes the
  file, Invoklet asks again.
- Before an allowed script replaces or removes a secret already in the store, Invoklet asks again,
  with **Replace** or **Remove**.
- The same permission is needed before a connection's schema request sends a stored secret to
  the server. In the **Dependencies** window it applies to that one refresh.
- For an unsaved script or **Execute Selection**, the permission lasts for the current run.
- Stopping the script while the prompt is open closes the prompt.
- The command-line runner doesn't ask, since you started the script yourself.

To take access away, open **Tools → Secret Store**. The scripts you always allowed are listed
under **Scripts allowed to use secrets**; **Revoke** removes a script's access at once.

## Path Store

Use **Tools → Path Store** to name a file or folder that can be in a different place on each machine.
Enter a full path or start it with `~` for your home folder. You can save a path before its file or
folder exists. When it moves, update the entry in the Path Store and keep using the same name in your scripts.

```csharp
var dataFolder = Util.GetPath("data");
```

Names are case-insensitive. An unknown name throws `KeyNotFoundException`.
Path Store saves plain text in `paths.json`. The app and the CLI use the same file, and
`INVOKLET_PATHS_FILE` can point both at another one. Scripts read named paths without a prompt.
