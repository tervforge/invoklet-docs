---
title: Frequently asked questions
description: Short answers about Invoklet, LINQPad, the .NET SDK, files, updates, plugins and safety.
---

# Frequently asked questions

??? question "What is Invoklet for?"
    Trying things out in C#: a LINQ query, a call to an API, a look into a database, a piece of
    code you want to understand. Write a few lines, press ++f5++ and see the result. When an
    experiment is worth keeping, save it with your notes as a `.inv` file. See the
    [quick start](quick-start.md).

??? question "How is it different from LINQPad?"
    The idea is the same, and many habits carry over: `.Dump()`, Statements, Program and Expression
    kinds, and `Util` helpers. Invoklet is free and open source and runs on Windows, macOS and
    Linux. Scripts are Markdown files that keep notes next to the code. LINQPad's database drivers,
    SQL and F# queries are not supported. To bring queries over, see
    [Importing .linq queries](cli.md#importing-linq-queries).

??? question "Do I need to install .NET?"
    You need a .NET SDK (6 or newer) to run scripts, but the app itself does not need .NET. If no
    SDK is found, the first-run setup installs one for your user account. See
    [System requirements](requirements.md).

??? question "Where are my scripts and settings?"
    Scripts are in `Invoklet Queries` in your Documents folder. Settings, secrets, connections and
    logs are in Invoklet's data folder. See [Where Invoklet stores data](data-locations.md).

??? question "How do I update Invoklet?"
    Invoklet tells you when a newer release is out. Download it from the releases page and install
    it over the old one; your scripts and settings stay. See
    [Updating and uninstalling](install.md#updating-and-uninstalling).

??? question "Why does macOS refuse to open Invoklet?"
    The macOS build is not yet notarized by Apple, so the first launch needs your approval in
    **System Settings → Privacy & Security**. See
    [Installing Invoklet on macOS](install-macos.md#3-allow-the-first-launch).

??? question "Why can't I connect to my database or API?"
    Connections come from connector plugins, and none is installed by default. Install the
    connector you need from **Preferences → Plugins**. See [Connections](connections.md).

??? question "Is it safe to run a script someone sent me?"
    A script runs with your permissions and can do anything you can, so read it first. Invoklet
    asks before a script reads your secrets. See [Security and privacy](security.md).

??? question "Does Invoklet send my code or data anywhere?"
    No. Invoklet has no telemetry. It goes online only to install tools, restore packages, list
    plugins and check for a new release. See [Network requests](security.md#network-requests).

??? question "Can I run scripts from the command line or in CI?"
    Yes, with the `invoklet` command-line runner. Every release has it as a zip archive for each
    platform, and it runs in GitHub Actions too. See [Command line](cli.md).

??? question "Does Visual Basic work?"
    Visual Basic scripts compile, run and debug. Completion, live errors and refactorings are C#
    only. See the comparison on the [overview](index.md#c-and-visual-basic).

??? question "Can I use the code I write in Invoklet in my own projects?"
    Yes. The library your scripts are compiled against is MIT-licensed, so programs written in
    Invoklet can be distributed under any license. See [Licenses](licenses.md).

??? question "Where do I report a bug or suggest a feature?"
    In the [issues](https://github.com/tervforge/invoklet/issues) of the Invoklet repository, or
    with **Help → Report an Issue**. For a crash, attach the log from the `logs` folder; see
    [Troubleshooting](troubleshooting.md).
