# Writing the user guide

Rules for pages under `docs/site`. They keep new pages from bringing back old problems.
This file is not part of the published site.

## One word for one thing

| Use | Don't use |
| --- | --- |
| script | query, snippet, file (when you mean a script) |
| Results tab | output pane, results panel |
| connection | data source, connector (when you mean the saved connection) |
| connector plugin | driver, provider (except once, explained) |
| Secret Store, Path Store | secrets vault, path aliases |
| kind (Statements, Program, Expression) | mode, language |
| **Scripts** section (of the sidebar) | file tree, scripts folder, Queries |
| response (HTTP) | answer |

## Shape of the text

- Open every page with one or two sentences: what is here and who needs it.
- Sentences up to about 25 words, paragraphs up to 3–4 sentences.
- Steps as a numbered list, one action per step.
- Edge cases and internals in `!!! note` or a folded `??? details` block, not in the main text.
- Keys always as `++ctrl+o++`; menu items in bold with arrows: **File → New Invoklet File**.
- No version notes ("added in 0.6.0"): history lives in the changelog.
- No text for maintainers (how the site is built, private repositories, plans) on user pages.
- Code examples complete and runnable, with the expected output under them.
- Every page has `title` and `description` in its front matter.

## Checks

`scripts/docs/check_pages.py` (run in CI before the build) fails on a page without a title or
description and on the app's former name outside the changelog.
