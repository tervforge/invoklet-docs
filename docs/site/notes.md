---
title: Notes and Markdown preview
description: Keep notes next to your code in .inv scripts, preview them in Invoklet, and read them on GitHub or in Obsidian.
---

# Notes and Markdown preview

A `.inv` script is a Markdown document with one runnable code block. Write notes above and
below the code: what the script does, where the data comes from, what the output means. The
notes travel with the code in one file that you can version, share and review.

Invoklet's editor shows only the code. To read the whole script as a document, use the
Markdown preview. To edit the notes, use another text editor, such as
[Obsidian with the Invoklet Markdown plugin](obsidian.md).

## Markdown preview

Open the preview in one of three ways:

- **View → Markdown Preview** (++ctrl+shift+v++, on macOS ++cmd+shift+v++) shows the preview in
  place of the editor; the same key brings the editor back.
- **View → Markdown Preview to the Side** (++ctrl+alt+v++, on macOS ++cmd+alt+v++) shows it beside
  the editor; drag the line between them to resize. The same key closes it.
- The **preview button** on the tab's toolbar, next to the debug-mode button, does the same as
  Markdown Preview to the Side, and is lit while any preview is shown; clicking it then hides the
  preview.

The preview shows the front matter as a table of settings, then the Markdown around the
code, with the code highlighted in the editor's colors and font. It follows what you type
after a short pause, and the kind, SDK and dependencies as soon as they change. The preview is
read-only. Whether it is shown, and where the dividers between the editor, the preview and the
output are, is the same for every tab, including tabs opened later.

Side by side, the editor and the preview scroll together: scroll either one and the other
follows to the same line. When you leave the preview shown in place of the editor, the editor
opens where you stopped reading.

<figure markdown="span">
  [![The products-overview example with the editor on the left and its Markdown preview on the right: the header as a table of settings, the title, the notes and the highlighted code](assets/screenshots/markdown-preview_light.png#only-light)](assets/screenshots/markdown-preview_light.png "Open full-size screenshot")
  [![The products-overview example with the editor on the left and its Markdown preview on the right: the header as a table of settings, the title, the notes and the highlighted code](assets/screenshots/markdown-preview.png#only-dark)](assets/screenshots/markdown-preview.png "Open full-size screenshot")
</figure>

## Preview on GitHub

GitHub renders a `.inv` file as Markdown when the file carries a file-type hint. Add this HTML
comment at the end of the file, outside the code block:

```html
<!-- vim: set filetype=markdown: -->
```

The comment stays invisible in the rendered document, and GitHub then shows a **Preview**
button for the file. The file keeps its `.inv` extension; no separate `.md` copy is needed.

![A .inv file rendered as Markdown on GitHub, with metadata, a title and highlighted C# code](assets/screenshots/github-inv-preview.png)

For Markdown highlighting and diffs in the repository, add this line to `.gitattributes`:

```text
*.inv linguist-language=Markdown diff=markdown
```

Rendering support varies by host. On GitLab, the Markdown syntax-highlighting setting alone does
not turn on a rendered `.inv` preview.

## Obsidian

The Invoklet Markdown plugin opens `.inv` files in Obsidian as notes, with the code highlighted
and the parts Invoklet needs protected. See [View your scripts in Obsidian](obsidian.md).
