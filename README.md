# Video Toolkit — Browser-Based Video Editor

A video processing toolkit that runs entirely in your browser using FFmpeg.wasm.
No file ever leaves your device — all encoding happens locally in a WebAssembly sandbox.

## Features

| Tool | What it does |
|---|---|
| Compress Video | Re-encodes to H.264 at 480p / 720p / original, 3 quality levels |
| MP4 to MP3 | Extracts the audio track as 128 kbps MP3 |
| Trim Video | Cuts a segment (keyframe-aligned, lossless stream copy) |
| Mute Video | Drops the audio track without touching the video |
| Convert Format | MP4 / MOV (remuxed, lossless) or WebM (VP8 + Opus, re-encoded) |
| Video to GIF | Animated GIF with palette generation for accurate colours |
| Merge Videos | Joins two clips; falls back to re-encoding if streams don't match |
| Rotate Video | 90° / 180° / 270° |
| Add Audio | Replaces the video's audio with a music/voice file |

## How to run

**A local server is required.** Opening `index.html` directly with `file://` will not work —
browsers block Web Workers and WebAssembly module loading from that origin.

```bash
cd video-toolkit

# Python
python -m http.server 8000

# or Node.js
npx serve .

# or VS Code: install "Live Server", right-click index.html -> Open with Live Server
```

Then open <http://localhost:8000>.

## Browser support

- Chrome / Edge — best support (recommended)
- Firefox — works, slightly slower
- Safari — iOS 15+ / macOS 12+, works but slower
- Requires WebAssembly and `SharedArrayBuffer`-free mode (default build, so no special headers needed)

## Tips

- **Everything is local.** The FFmpeg engine ships in `vendor/`, so there is no first-run
  download and no network access at all after the page loads.
- The engine still takes a few seconds to compile the 32 MB WebAssembly module on first load.
- Keep files under ~1 GB. Browser memory is the real limit, not the code.
- Close other tabs while processing large videos.
- Compression re-encodes, so it is the slowest tool. Use "High" to skip downscaling.
- Merging two clips with different resolutions or codecs forces the slower re-encode fallback,
  and even then both clips must share a resolution.
- WebM export is re-encoded to VP8 and is noticeably slower than MP4/MOV.

## Privacy

100% local. There is no backend, no analytics, and no CDN. The only requests are for the
files in this folder.

## Technical notes

- `@ffmpeg/ffmpeg` 0.12.7 + `@ffmpeg/util` 0.12.1 + `@ffmpeg/core` 0.12.6, all vendored in `vendor/`
- The engine is vendored rather than loaded from a CDN on purpose: this build creates its worker
  with `new Worker(...)` against the script's own directory, and browsers refuse cross-origin
  workers, so a CDN `<script>` tag fails with a `SecurityError`
- `coreURL`/`wasmURL` are passed as absolute same-origin URLs (they are resolved relative to the
  worker, not the page, so relative paths would break)
- Pure client-side JavaScript, no build step, no backend
- FFmpeg's virtual filesystem is cleaned up after every job
- Output files are named for convenience (`clip-compressed.mp4`, etc.); internally FFmpeg always
  writes to `output.<ext>` and the result is read back from that exact path

## Files

```
index.html   UI shell
style.css    Styling
app.js       All processing logic
vendor/      FFmpeg engine (do not rename these files)
README.md    This file
```

---

All processing happens in your browser. Nothing is uploaded anywhere.
