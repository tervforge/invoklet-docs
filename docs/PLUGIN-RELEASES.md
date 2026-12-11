# How Invoklet's own plugins are released

The invoklet-plugins repository builds, tests and publishes its packages on every push to its
`main` branch:

- the six connectors share one version, and every theme has its own;
- a version is published only once GitHub Packages confirms it is not there yet, and a published
  version is never replaced: a change to a plugin needs a new version in its
  `invoklet-plugin.json`;
- the repository's CI builds against a pinned Invoklet commit (`InvokletCommit` in
  `Directory.Build.props`), and Invoklet's CI checks pull requests against a pinned
  invoklet-plugins commit; each pin moves together with the versions that need it;
- after publishing, the same workflow deploys the Invoklet plugin feed to GitHub Pages
  (`https://tervforge.github.io/invoklet-plugins/v3/index.json`): a static NuGet v3 feed of every
  published version that anyone can read without signing in. Preferences lists and installs from it.

To build Invoklet with locally built connectors, check out invoklet-plugins beside the Invoklet
checkout and pack it. Invoklet then includes the packages from
`../invoklet-plugins/artifacts/packages`:

```sh
dotnet pack ../invoklet-plugins/PluginPackages.slnx -c Release -o ../invoklet-plugins/artifacts/packages
dotnet build -c Release
```

This file is not part of the published site. It was moved out of the plugin authoring guide,
which is for plugin authors, not for maintainers of the invoklet-plugins repository.
