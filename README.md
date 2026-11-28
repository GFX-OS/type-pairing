# Type Pairing

An interactive type pairing tool for andresramirez.design. Pick a Google Font pairing and explore its type scale, leading, a live mockup and type anatomy.

## Files
- `dist/tp.css`: all styles, scoped under `.tpt`, with a reset so site styles can't leak in.
- `dist/tp.js`: loader that renders the markup into `#tp-mount` and runs the tool.
- `index.html`: local test page.

## Webflow embed
```html
<div id="tp-mount"><p style="color:#A9B3CC">Loading the type pairing tool. If nothing appears, please enable JavaScript.</p></div>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/GFX-OS/type-pairing@COMMIT/dist/tp.css">
<script src="https://cdn.jsdelivr.net/gh/GFX-OS/type-pairing@COMMIT/dist/tp.js"></script>
```
Releases are pinned by commit. To ship a new version: push, then swap the commit in both URLs and publish.
