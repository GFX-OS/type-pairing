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

## Building
The master copy is the single file `type-pairing-embed.html`, kept in Andres's Portfolio Design project. Build the dist files from it:
```
python3 tools/build.py build type-pairing-embed.html dist/tp.css dist/tp.js
```
`python3 tools/build.py unbuild dist/tp.css dist/tp.js type-pairing-embed.html` rebuilds the master file from dist. The round trip is byte for byte.
