# Browser snippets

Run these with the browser's JavaScript tool on the page named in each heading.

## Commit an upload (`/upload/...` page, after the file input is filled)

Waits until every file finished uploading, sets the commit message, clicks Commit changes.

```js
await (async () => {
  for (let i = 0; i < 40; i++) {
    const b = [...document.querySelectorAll('button[type=submit]')]
      .find(x => x.textContent.trim() === 'Commit changes');
    if (b && !b.disabled && !document.body.innerText.match(/Uploading \d+ of \d+/)) {
      const m = document.querySelector('input[name="message"]');
      if (m) m.value = 'Add files';
      b.click();
      return 'clicked';
    }
    await new Promise(r => setTimeout(r, 500));
  }
  return 'timeout';
})()
```

Wait about 8 seconds before the next navigation: the page shows "Processing your files" first.

## Insert one line into a file (`/edit/main/<file>` page)

GitHub's editor is CodeMirror 6. Its view hangs off a DOM node property. This inserts a line after the first line that starts with ANCHOR.

```js
const els = [...document.querySelectorAll('.cm-editor, .cm-content, .cm-scroller, .cm-line')].slice(0, 5);
let v = null;
for (const e of els) {
  for (const k of Object.keys(e)) {
    const x = e[k];
    if (x && typeof x === 'object' && x.view && x.view.dispatch) v = x.view;
  }
  if (v) break;
}
const doc = v.state.doc;
let n = 0;
for (let i = 1; i <= doc.lines; i++) if (doc.line(i).text.startsWith('ANCHOR')) { n = i; break; }
v.dispatch({ changes: { from: doc.line(n).to, insert: '\nNEW LINE' } });
n + ' || ' + v.state.doc.line(n + 1).text.slice(0, 80);
```

Then click "Commit changes..." (or "Propose changes" on a fork), set the message, confirm.

## Commit dialog on `/new/...` and `/delete/...` pages

Click the top-right "Commit changes..." button, wait 2 seconds, then click the "Commit changes" button inside the dialog. Find both by their text, not by coordinates: the dialog moves.

## Traps

- Typing on a GitHub page while no field has focus triggers shortcuts (`/` opens search). Click the field first.
- Browser waits are capped at 10 seconds per step. Chain several waits for CI.
- A prefilled `/new/main?filename=...&value=...` URL needs the value URL-encoded. Use `scripts/prefill_url.py`.
