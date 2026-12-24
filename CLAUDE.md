# Guide for agents working on this site

This is Arda Dogan's personal website, served by GitHub Pages at
https://ardadogan05.github.io from the `main` branch. Every push to `main`
goes live within about a minute (the "pages build and deployment" Actions run).

**Everything in this repository is public**, including files that no page links to.
Never commit drafts, private notes or an essay Arda hasn't said is ready to publish.
Arda may be publishing essays elsewhere first, and posting too early can break that.
Always get Arda's explicit go-ahead before publishing an essay.

## How the site is built

- Plain HTML/CSS, no framework, no Jekyll (`.nojekyll`).
- `tools/build.py` generates every page. Never edit `index.html` or `essays/**/index.html`
  by hand: change `tools/build.py` (or an essay source) and rebuild:

  ```sh
  python3 tools/build.py .
  ```

- Styles: `assets/style.css`. Images: `assets/img/` (projects), `assets/essays/<slug>/` (essays).
- Look and tone: minimal and editorial, warm paper background with automatic dark mode,
  serif headings. Neutral, professional wording, with no informal intro or bio text.
  Arda likes their Aurelia app (MediaTracker repo) as *inspiration* only. Don't copy it.
- The profile photo loads live from `https://github.com/ardadogan05.png`. Don't replace it
  with a file.

### Python gotcha
Page snippets in `build.py` mix f-strings and plain strings. A placeholder like `{ARROW}`
inside a **non-f-string** is printed literally and has shipped to the live site once.
After every build, check:

```sh
grep -rn '{[A-Za-z_]*}' --include=index.html .   # must print nothing
```

## Adding an essay

1. **Get the text.** Arda usually writes in Google Docs/Drive. Export or read it as plain text
   or Markdown (in Google Docs: File → Download → Markdown, or read it via a Drive connector).
   Ask Arda for the title, an optional one-line subtitle and the publication date if the doc
   doesn't make them clear.
2. **Pick a slug**: short, lowercase, hyphens (for example `on-learning-control-theory`).
   The essay's URL will be `/essays/<slug>/`.
3. **Create `tools/essays/<slug>.md`** using `tools/essay-template.md` as the format:

   ```
   ---
   title: Essay title
   subtitle: Optional one-line subtitle
   date: 2027-03-14          # ISO date; shown as "March 2027", full date goes to search engines
   ---
   ```

   Optional: `postscript: …` adds a short note after the essay, set apart in a small sans-serif box
   (for example, where else it was sent). Give the translation its own translated `postscript:`.

   Optional: `topics: Topic · Topic · Topic` adds a dot-separated topic line under the essay
   title on `/essays/` (matching the project cards) and sets `keywords` in Article JSON-LD.

   Then convert the document:
   - **Paragraphs:** separate them with a blank line. Line breaks inside a paragraph are joined.
   - **Section headings:** use `## Heading`. They are numbered 1, 2, 3 automatically, so
     **remove any numbers already in the doc's headings**. To leave a heading unnumbered
     (intro, conclusion), end it with `{-}`: `## Closing thoughts {-}`.
     Text before the first heading is the unnumbered introduction.
     Only one heading level is supported. Turn deeper Google Docs headings (Heading 3 and below)
     into bold lead-ins (`**Like this.** Text…`), or ask Arda.
   - **Footnotes:** put `[^1]` in the text where the marker goes and `[^1]: Note text.` as its own
     paragraph (anywhere, usually at the end). Google Docs footnotes export as `[^1]` in
     Markdown already. Check that the numbers line up.
   - **Inline:** `**bold**`, `*italic*`, `[link text](https://…)`, `` `code` ``.
     `--` becomes an en dash.
   - **Lists:** lines starting with `- ` or `1. `, as one block. **Quotes:** lines starting with `> `.
   - **Images:** save them as `assets/essays/<slug>/figure-1.png` (or .jpg/.webp, under about
     500 KB each) and put a line on its own:
     `![Alt text describing the image](/assets/essays/<slug>/figure-1.png "Optional caption")`
   - Not supported: tables, nested lists, math. Simplify them or ask Arda. If maths is needed,
     adding KaTeX would be a separate change to the build.
4. **Build** (`python3 tools/build.py .`). The essay page and the Essays list (newest date
   first) update automatically. The "Nothing published yet" message disappears by itself.
5. **Check it** before pushing: serve locally (`python3 -m http.server`) and look at
   `/essays/` and `/essays/<slug>/` at desktop and phone widths. Check the contents list,
   section numbers, every footnote link and back-link, and the images. Run the placeholder grep.
6. **Commit and push to `main`**, but only once Arda has approved publishing. Then confirm
   the deploy succeeded and open the live URL.

### Translation (always add one)
Arda wants every essay in both Norwegian and English. The original is shown by default, and a
toggle switches to the translation. When adding an essay, also write the translation yourself
(Norwegian to English, or English to Norwegian):
- Original: `tools/essays/<slug>.md` with `lang: no` (or `lang: en`) in the header.
- Translation: `tools/essays/<slug>.<lang>.md`, for example `<slug>.en.md`, with its own translated
  `title:` (and `subtitle:` if any), and `translator:` set to the exact model you are running as,
  for example `translator: Claude Opus 5.5`. Arda wants the page to say clearly which model translated it, so it must be true. Keep every link, footnote and heading in the same place,
  with the same URLs. The date is copied from the original.
- The build adds the toggle, a short "translated with AI" note, and "Also in English" on the
  Essays list. Show Arda both versions before publishing.

If an essay is published elsewhere first, Arda may want only a link instead of the full text.
Ask which they want.

## Adding or changing a project

Edit the `PROJECTS` list near the top of `tools/build.py`:

```python
dict(name="Project name", repo="GitHubRepoName", img="file.png",
     alt="What the image shows", pos="center",        # CSS object-position for cropping
     start="2026-06", end="2026-07",                  # year-month, used for label and sorting
     text="One sentence on what it is and what it achieves.",
     meta="Topic · Topic · Language"),
```

- The image goes in `assets/img/`. Usually it's a screenshot or figure from the repo's README.
  Optional `img_dark=` gives a dark-mode version. Clicking a project image opens it enlarged in a
  lightbox (the `LIGHTBOX` snippet in build.py). The title and a visible "Code" link go to the GitHub repo.
  Use images at least about 1200px wide, so they stay sharp when enlarged.
- **Dates:** use the first and last *meaningful* commits
  (`git log --reverse --format=%as | head -1` and `git log -1`). Ignore later typo or README fixes.
  Projects are sorted with the most recently finished first.
- Optional `demo="/demos/<name>/"` adds a filled "Try demo" button. `demos/cart-pole/` is a copy of
  the browser simulation in the cart-pole repo (`animation/`): `sim.js` and `style.css` are unchanged
  copies, and `index.html` is edited by hand (back link, note that it is only a simulation, no ESP32
  tab, no Google Fonts). To update it, copy those two files over again. Keep the note: Arda doesn't
  want visitors to think they are controlling the real ESP32 setup.
- Keep the description to one sentence. Arda found long text and tag pills clunky.
- Arda picks which projects are featured. Don't add repos on your own initiative.

## Experience and education

Edit `EXPERIENCE` / `EDUCATION` in `tools/build.py`. Each entry is
`(dates, title, where, optional note)`, newest first. Page order: Projects, Education, Experience.
Arda chose to show only relevant roles (tutoring), and the retail and basketball coaching jobs
are left out on purpose. A summer 2027 Equinor internship should be added once Arda says it has started.
