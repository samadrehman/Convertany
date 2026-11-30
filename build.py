#!/usr/bin/env python3
"""
Builds the static site: home page, one landing page per tool, privacy page,
sitemap.xml, robots.txt and favicon.svg.

Run from this folder:  python build.py
Edit the copy in the data blocks below, then re-run.
"""

import os
from string import Template

SITE = "https://samadrehman.github.io/Convertany/"
ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "samadrehman550@gmail.com"
AUTHOR = "Samad Ur Rehman"
BRAND = "Video Toolkit"

# --------------------------------------------------------------------------
# Copy
# --------------------------------------------------------------------------

TOOLS = [
    dict(
        slug="compress-video", key="compress", icon="📦", name="Compress Video",
        short="Reduce file size for WhatsApp, Instagram and email.",
        title="Compress Video Online Free — No Upload, No Watermark",
        desc="Compress MP4 and MOV videos in your browser. Pick 480p, 720p or near-original quality. Free, no signup, no watermark, and your file is never uploaded.",
        h1="Compress Video Online — Free, No Upload, No Watermark",
        lede="Make a video small enough to send on WhatsApp, Instagram or email. The file is read and re-encoded inside your browser tab, so it never leaves your device.",
        steps=[
            ("Pick your video", "Drop in an MP4, MOV or WebM file. Nothing is uploaded — the browser reads it locally."),
            ("Choose a level", "Small (480p) for chat apps, Medium (720p) for social feeds, High for near-original quality."),
            ("Download the result", "A download link appears as soon as encoding finishes."),
        ],
        why=[
            "No upload, so there is no copy of your video on any server to leak or expire.",
            "No watermark, no account and no daily limit.",
            "Works offline after the first visit, because the engine is stored on this site rather than a CDN.",
        ],
        notes=[
            "Compression re-encodes the picture, so a long clip can take a few minutes. Short clips finish in seconds.",
            "Quality can only stay the same or drop. A 240p source will not become 720p.",
            "Very large files (1 GB and up) can exhaust the tab's memory, especially on iPhone.",
        ],
        faq=[
            ("Is it really free?", "Yes. No account, no payment, no trial, and no watermark on the output."),
            ("Are my videos uploaded anywhere?", "No. FFmpeg runs as WebAssembly inside your tab. There is no backend to upload to."),
            ("How much smaller will my file get?", "Usually 40–80% for phone footage. Screen recordings full of sharp text compress far less."),
            ("Can I hit an exact size like 8 MB for WhatsApp?", "Not directly. Choose Small for the smallest result; the final size depends on length and motion."),
            ("Does it work on iPhone?", "Yes, in Safari on iOS 15 or newer. Keep clips short on mobile."),
        ],
    ),
    dict(
        slug="mp4-to-mp3", key="mp3", icon="🎵", name="MP4 to MP3",
        short="Extract the audio track from any video.",
        title="MP4 to MP3 Converter — Free, No Upload, No Signup",
        desc="Extract audio from MP4, MOV or WebM as a 128 kbps MP3. Runs in your browser, free, no signup, no watermark, no upload.",
        h1="MP4 to MP3 Converter — Free and Completely Private",
        lede="Pull the audio out of a video and save it as an MP3. Handy for lectures, podcasts, songs and voice notes.",
        steps=[
            ("Pick the video", "Any common format works — MP4, MOV, WebM and more."),
            ("Extract the audio", "The video stream is dropped and the audio is encoded to MP3."),
            ("Download the MP3", "You get a 128 kbps stereo file named after your video."),
        ],
        why=[
            "Your video is never uploaded, so a private recording stays private.",
            "No watermark, no signup and no queue.",
            "Audio-only output keeps the file small.",
        ],
        notes=[
            "The result is MP3 at 128 kbps. Converting lossy audio again will not recover quality that was never there.",
            "If the video has no audio track, there is nothing to extract and you will get an error.",
            "Very long videos take longer because the whole audio stream has to be re-encoded.",
        ],
        faq=[
            ("Is the MP3 quality good?", "It is 128 kbps stereo, which is fine for speech and acceptable for music. The source quality is the real ceiling."),
            ("Can I extract audio from a MOV or WebM?", "Yes. The container does not matter; FFmpeg reads the streams inside it."),
            ("What if the video has no sound?", "You will get a clear error rather than an empty file."),
            ("Is there a length limit?", "No fixed limit, but very long videos are limited by browser memory."),
        ],
    ),
    dict(
        slug="trim-video", key="trim", icon="✂️", name="Trim Video",
        short="Cut the section you need, keep the quality.",
        title="Trim Video Online Free — Cut Clips, No Watermark",
        desc="Trim a video to the exact section you need. Lossless stream copy, no re-encode, no watermark, no upload. Free and instant.",
        h1="Trim a Video Online — Free, No Watermark, No Upload",
        lede="Cut the part you need and throw away the rest. Trimming copies the video stream, so it is fast and the picture quality does not change.",
        steps=[
            ("Pick your video", "The duration is read locally so the sliders know the length."),
            ("Set start and end", "Drag both handles until the clip covers what you want to keep."),
            ("Download the clip", "The trimmed file is produced without re-encoding."),
        ],
        why=[
            "Lossless: the video stream is copied, not re-encoded, so quality is untouched.",
            "Fast even on large files, because only the selected range is written.",
            "No watermark and no upload.",
        ],
        notes=[
            "Cuts snap to the nearest keyframe, so the result can be a fraction of a second longer or shorter than you asked.",
            "Frame-exact cutting needs a full re-encode, which this tool deliberately avoids to keep quality and speed.",
            "You can trim the start and the end, not cut a hole out of the middle.",
        ],
        faq=[
            ("Does trimming reduce quality?", "No. The video stream is copied byte for byte, so there is no generation loss."),
            ("Why is my cut slightly longer than I asked?", "Video can only be cut cleanly at keyframes. The tool seeks to the nearest one, which is why the result can be off by a fraction of a second."),
            ("Can I trim a MOV or WebM?", "Yes, any format the browser can decode and FFmpeg can read."),
            ("Can I remove a section from the middle?", "Not with this tool. Trim the two ends separately and merge them if you need that."),
        ],
    ),
    dict(
        slug="mute-video", key="mute", icon="🔇", name="Mute Video",
        short="Remove the audio track, keep the picture.",
        title="Mute Video Online Free — Remove Audio Instantly",
        desc="Remove the audio from a video without re-encoding the picture. Instant, free, no watermark, no upload, no signup.",
        h1="Mute a Video Online — Free, No Upload, No Watermark",
        lede="Strip the audio track out of a video and keep the picture exactly as it was. Useful for background clips and screen recordings with private audio.",
        steps=[
            ("Pick your video", "The file is read locally, never uploaded."),
            ("Mute it", "The audio track is dropped and the video stream is copied."),
            ("Download", "The silent file is usually ready in under a second."),
        ],
        why=[
            "The picture is copied, not re-encoded, so quality and file size stay essentially the same.",
            "Fast — often instant, because nothing is being encoded.",
            "No watermark and no upload.",
        ],
        notes=[
            "The output has no audio at all. If you want to replace it instead, use Add Audio.",
            "Muting cannot restore audio that is already missing.",
        ],
        faq=[
            ("Does muting reduce video quality?", "No. The video stream is copied without re-encoding."),
            ("Can I keep part of the audio?", "Not with this tool. It removes the whole track."),
            ("Does it work with any format?", "Yes, as long as the container can hold a video stream without audio, which MP4 and MOV both can."),
            ("What if I want to add different music?", "Use the Add Audio tool instead — it replaces the track."),
        ],
    ),
    dict(
        slug="convert-video", key="convert", icon="🔄", name="Convert Format",
        short="MP4, MOV and WebM conversion.",
        title="Video Converter — MOV to MP4 and WebM, Free & No Upload",
        desc="Convert between MP4, MOV and WebM in your browser. MP4 and MOV are remuxed without quality loss. Free, no watermark, no upload.",
        h1="Convert Video Online — MP4, MOV and WebM",
        lede="Change the container without touching the picture. MP4 and MOV are remuxed losslessly; WebM is re-encoded for browser-friendly playback.",
        steps=[
            ("Pick your video", "Any common input format."),
            ("Choose the target", "MP4 for universal compatibility, MOV for Apple devices, WebM for the web."),
            ("Download", "MP4 and MOV are usually instant because nothing is re-encoded."),
        ],
        why=[
            "MP4 and MOV conversion copies the streams, so there is no quality loss and no waiting.",
            "WebM output is re-encoded to VP8 with Opus audio so it plays in browsers.",
            "No watermark, no upload, no signup.",
        ],
        notes=[
            "WebM has to be re-encoded, so it is noticeably slower than MP4 or MOV.",
            "If a codec cannot live in the target container, the tool retries automatically with a full re-encode.",
            "AVI and MKV are not offered; the browser has to be able to play back the result for you to check it.",
        ],
        faq=[
            ("Will converting reduce quality?", "For MP4 and MOV, no — the streams are copied. For WebM, yes, because VP8 has to re-encode the picture."),
            ("Why is WebM so much slower?", "VP8 is a software encoder running in WebAssembly inside your tab. There is no GPU to help it."),
            ("Can I convert to AVI or MKV?", "Not with this tool. MP4, MOV and WebM cover almost every real use case."),
            ("Will a MOV file open on Windows?", "Windows 10 and 11 handle MOV in most players, but MP4 is the safer choice if you are sending it to someone else."),
        ],
    ),
    dict(
        slug="video-to-gif", key="gif", icon="🎞️", name="Video to GIF",
        short="Create a looping GIF from a clip.",
        title="Video to GIF Converter Free — No Watermark",
        desc="Turn a few seconds of video into a looping GIF with accurate colours. Free, no watermark, no upload, no signup.",
        h1="Turn a Video into a GIF — Free, No Watermark",
        lede="Turn a few seconds of video into a looping GIF for demos, chat reactions or documentation. Colours stay accurate thanks to palette generation.",
        steps=[
            ("Pick your video", "Any clip the browser can decode."),
            ("Set duration and frame rate", "1–10 seconds. Lower frame rates give smaller files."),
            ("Download the GIF", "A single looping file, ready to paste anywhere."),
        ],
        why=[
            "A palette is generated from your clip first, so the GIF does not look washed out.",
            "No watermark and no upload.",
            "No account, no daily limit.",
        ],
        notes=[
            "GIF has no audio and cannot have any.",
            "Files grow quickly: 10 seconds of busy footage can easily pass 10 MB.",
            "The output is 320 px wide, which is the practical sweet spot for chat and forums.",
        ],
        faq=[
            ("Why is the GIF so large?", "GIF is an old format with weak compression. Shortening the clip or lowering the frame rate to 10 is the fastest fix."),
            ("Can I make a longer GIF?", "This tool caps it at 10 seconds on purpose. Longer clips produce files nobody wants to download."),
            ("Does the GIF keep audio?", "No. The GIF format has no audio channel."),
            ("Can I choose the width?", "The output is fixed at 320 px so the file stays shareable."),
        ],
    ),
    dict(
        slug="merge-videos", key="merge", icon="🔗", name="Merge Videos",
        short="Join two clips into one file.",
        title="Merge Videos Online Free — Join Clips, No Watermark",
        desc="Join two videos into one MP4 in your browser. Free, no watermark, no upload. Falls back to re-encoding when the clips do not match.",
        h1="Merge Two Videos Online — Free, No Watermark",
        lede="Join two clips into a single file, in the order you choose. Great for combining an intro with a main clip without installing an editor.",
        steps=[
            ("Pick the first video", "This clip plays first in the result."),
            ("Pick the second video", "This one is appended after it."),
            ("Merge and download", "You get one MP4 containing both clips in order."),
        ],
        why=[
            "No upload, no watermark and no account.",
            "Tries a fast lossless join first and only re-encodes if it has to.",
            "Both clips keep their own audio.",
        ],
        notes=[
            "The fast path needs both clips to share resolution, codec and frame rate. Phone footage from two different devices often does not.",
            "If the clips do not match, the tool re-encodes — slower, and both still need the same resolution.",
            "Only two files at a time are supported.",
        ],
        faq=[
            ("Can I merge more than two videos?", "Not directly. Merge two, download, then merge the result with the next clip."),
            ("What if the resolutions differ?", "The tool retries with a re-encode. If the sizes still do not match, resize one clip first using the compress tool."),
            ("Does the merged video keep audio?", "Yes, both tracks are carried over."),
            ("Is there a length limit?", "Only what your browser's memory allows."),
        ],
    ),
    dict(
        slug="rotate-video", key="rotate", icon="🔃", name="Rotate Video",
        short="Fix a video that was filmed sideways.",
        title="Rotate Video Online Free — Fix Sideways Videos",
        desc="Rotate a video 90°, 180° or 270° in your browser. Free, no watermark, no upload, no signup.",
        h1="Rotate a Video Online — Free, No Upload",
        lede="Fix a clip that was filmed sideways. Rotate it 90°, 180° or 270° and download the corrected file, ready to share.",
        steps=[
            ("Pick your video", "Read locally, never uploaded."),
            ("Choose the angle", "90° clockwise, 180°, or 90° counter-clockwise."),
            ("Download", "The rotated file replaces the original in your download folder."),
        ],
        why=[
            "No upload and no watermark.",
            "The audio track is copied untouched.",
            "Fixes the pixels themselves, so the result is correct in every player, not just the one that honours rotation metadata.",
        ],
        notes=[
            "Rotating has to re-encode the picture, so it takes a little time even for short clips.",
            "A 90° rotation swaps width and height, which is expected.",
            "Rotating twice by 90° is the same as rotating once by 180°.",
        ],
        faq=[
            ("Does rotating reduce quality?", "Slightly, because the picture is re-encoded once. The audio is copied, so it is unaffected."),
            ("Which way is 90°?", "Clockwise. Use 270° for counter-clockwise."),
            ("Can I flip a video instead?", "Not with this tool — rotation only."),
            ("My phone already plays it upright, do I still need this?", "If other devices show it sideways, yes. Some players ignore the rotation flag baked into the file, and this tool fixes the actual pixels."),
        ],
    ),
    dict(
        slug="add-audio", key="addaudio", icon="🎶", name="Add Audio",
        short="Add music or a voice-over to a video.",
        title="Add Music to Video Online Free — No Watermark",
        desc="Add an MP3 or WAV track to a video in your browser. Free, no watermark, no upload. Video is copied, audio is encoded to AAC.",
        h1="Add Audio to a Video Online — Free, No Upload",
        lede="Put a music track or a voice-over onto a silent video. Any existing audio is replaced, and the picture is copied without re-encoding.",
        steps=[
            ("Pick the video", "The picture is copied as-is."),
            ("Pick the audio", "MP3, WAV, M4A and most common audio files work."),
            ("Download", "One MP4 with your new audio track."),
        ],
        why=[
            "The video stream is copied, so the picture loses nothing.",
            "No watermark, no upload and no account.",
            "Audio is encoded to AAC, which plays everywhere.",
        ],
        notes=[
            "The output length follows the shorter of the two files. A 30-second song on a 2-minute clip gives a 30-second video.",
            "Audio is not looped to fill a longer video.",
            "The original audio track is replaced, not mixed.",
        ],
        faq=[
            ("Can I keep the original audio too?", "No. This tool replaces the track. Mixing would need a multi-track editor."),
            ("Will the music loop if it is shorter than the video?", "No. The result is cut to the shorter file."),
            ("Which audio formats work?", "MP3, WAV, M4A, AAC and OGG are all fine."),
            ("Does it reduce video quality?", "No. The video stream is copied without re-encoding."),
        ],
    ),
]

HOME = dict(
    title="Video Toolkit — 9 Free Video Tools That Never Upload Your Files",
    desc="Compress, trim, convert, mute, merge and rotate videos in your browser. Free, no signup, no watermark, and your files never leave your device.",
    h1="Free Video Tools That Never Upload Your Files",
    lede="Nine everyday video tools that run entirely inside your browser tab. No account, no watermark, no server — your files stay on your device.",
)

PRIVACY = dict(
    slug="privacy",
    title="Privacy Policy — Video Toolkit",
    desc="Video Toolkit processes every file inside your browser — nothing you open is ever uploaded. No accounts. Here is exactly what is and is not collected.",
    h1="Privacy Policy",
)

# --------------------------------------------------------------------------
# Analytics (Google Tag Manager)
# --------------------------------------------------------------------------

GTM_ID = "GTM-KQR4F8R4"

GTM_HEAD = """    <!-- Google Tag Manager -->
    <script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','""" + GTM_ID + """');</script>
    <!-- End Google Tag Manager -->
    <!-- gtag shim so GA4 config tags and custom events can be pushed from this page -->
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());
    </script>"""

GTM_BODY = """    <!-- Google Tag Manager (noscript) -->
    <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=""" + GTM_ID + """"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
    <!-- End Google Tag Manager (noscript) -->"""

# --------------------------------------------------------------------------
# Template
# --------------------------------------------------------------------------

PAGE = Template(r"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>$title</title>
    <meta name="description" content="$desc">
    <link rel="canonical" href="$canonical">
    <meta name="robots" content="index,follow">
    <meta name="author" content="$author">
    <meta name="theme-color" content="#5457e5">

    <meta property="og:type" content="website">
    <meta property="og:site_name" content="$brand">
    <meta property="og:title" content="$title">
    <meta property="og:description" content="$desc">
    <meta property="og:url" content="$canonical">
    <meta property="og:image" content="${site}og-image.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">

    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="$title">
    <meta name="twitter:description" content="$desc">
    <meta name="twitter:image" content="${site}og-image.png">

    <link rel="icon" href="${base}favicon.svg" type="image/svg+xml">
    <link rel="stylesheet" href="${base}style.css">

    <!-- FFmpeg engine is vendored locally: the worker cannot be loaded cross-origin from a CDN -->
    <script src="${base}vendor/ffmpeg.js"></script>
    <script src="${base}vendor/util.js"></script>

    <script type="application/ld+json">
$schema
    </script>

$gtm_head
</head>
<body$body_attrs>
$gtm_body
    <div class="container">
        <nav class="site-nav">
            <a href="${base}">All tools</a>
            <a href="${base}privacy/">Privacy</a>
        </nav>

        <header>
            <h1>$h1</h1>
            <p class="subtitle">$lede</p>
        </header>

        <!-- Fatal error: lives outside #mainContent so it is visible during startup -->
        <div id="fatalError" class="error-section" style="display: none;">
            <p>❌ <span id="fatalErrorMessage"></span></p>
        </div>

        <!-- Loading Screen -->
        <div id="loadingScreen" class="loading-screen">
            <div class="spinner"></div>
            <p>Loading FFmpeg engine...</p>
            <small>Preparing the engine — first load takes a few seconds</small>
        </div>

        <!-- Main Content -->
        <div id="mainContent" style="display: none;">
            <!-- Tool Selection -->
            <div class="tools-grid">
$tool_cards
            </div>

            <!-- Tool Interface -->
            <div id="toolInterface" class="tool-interface" style="display: none;">
                <button class="back-btn" id="backBtn">← Back to Tools</button>

                <h2 id="toolTitle"></h2>

                <!-- File Upload Section -->
                <div class="upload-section">
                    <label class="file-upload">
                        <input type="file" id="videoFile" accept="video/*">
                        <span class="upload-text">📁 Click to select video file</span>
                    </label>

                    <!-- Additional file upload for merge and add audio -->
                    <div id="additionalUpload" style="display: none;">
                        <label class="file-upload">
                            <input type="file" id="additionalFile" accept="video/*">
                            <span class="upload-text" id="additionalUploadText">📁 Select additional file</span>
                        </label>
                    </div>

                    <div id="fileInfo" class="file-info" style="display: none;">
                        <p><strong>Selected:</strong> <span id="fileName"></span></p>
                        <p><strong>Size:</strong> <span id="fileSize"></span></p>
                    </div>
                </div>

                <!-- Tool-specific Options -->
                <div id="toolOptions" class="tool-options"></div>

                <!-- Progress Bar -->
                <div id="progressSection" class="progress-section" style="display: none;">
                    <div class="progress-bar">
                        <div id="progressFill" class="progress-fill"></div>
                    </div>
                    <p id="progressText">Processing...</p>
                </div>

                <!-- Result Section -->
                <div id="resultSection" class="result-section" style="display: none;">
                    <h3>✅ Processing Complete!</h3>
                    <div id="resultInfo"></div>
                    <a id="downloadBtn" class="download-btn" download>⬇️ Download Result</a>
                </div>

                <!-- Error Message -->
                <div id="errorSection" class="error-section" style="display: none;">
                    <p>❌ <span id="errorMessage"></span></p>
                </div>
            </div>
        </div>

$content

        <footer class="site-footer">
            <div class="footer-links">
$footer_links
            </div>
            <p>Built by $author · <a href="mailto:$email">$email</a></p>
            <p>100% free. No watermark, no signup, no upload — every file is processed in your browser.</p>
        </footer>
    </div>

    <script src="${base}app.js"></script>
</body>
</html>
""")

# --------------------------------------------------------------------------
# Renderers
# --------------------------------------------------------------------------


def tool_cards():
    return "\n".join(
        f'''                <button class="tool-card" data-tool="{t["key"]}">
                    <div class="icon">{t["icon"]}</div>
                    <h3>{t["name"]}</h3>
                    <p>{t["short"]}</p>
                </button>'''
        for t in TOOLS
    )


def footer_links():
    return "\n".join(
        f'                <a href="${{base}}{t["slug"]}/">{t["name"]}</a>' for t in TOOLS
    )


def schema_home():
    return f'''        {{
            "@context": "https://schema.org",
            "@graph": [
                {{
                    "@type": "WebSite",
                    "@id": "{SITE}#website",
                    "url": "{SITE}",
                    "name": "{BRAND}",
                    "description": "{HOME["desc"]}",
                    "inLanguage": "en"
                }},
                {{
                    "@type": "WebApplication",
                    "name": "{BRAND}",
                    "url": "{SITE}",
                    "applicationCategory": "MultimediaApplication",
                    "operatingSystem": "Any modern web browser",
                    "browserRequirements": "Requires JavaScript and WebAssembly",
                    "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "USD" }},
                    "author": {{ "@type": "Person", "name": "{AUTHOR}", "email": "{EMAIL}" }}
                }}
            ]
        }}'''


def schema_tool(t):
    canonical = SITE + t["slug"] + "/"
    return f'''        {{
            "@context": "https://schema.org",
            "@graph": [
                {{
                    "@type": "WebApplication",
                    "name": "{t["name"]} — {BRAND}",
                    "url": "{canonical}",
                    "description": "{t["desc"]}",
                    "applicationCategory": "MultimediaApplication",
                    "operatingSystem": "Any modern web browser",
                    "browserRequirements": "Requires JavaScript and WebAssembly",
                    "isAccessibleForFree": true,
                    "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "USD" }},
                    "author": {{ "@type": "Person", "name": "{AUTHOR}", "email": "{EMAIL}" }}
                }},
                {{
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {{ "@type": "ListItem", "position": 1, "name": "All tools", "item": "{SITE}" }},
                        {{ "@type": "ListItem", "position": 2, "name": "{t["name"]}", "item": "{canonical}" }}
                    ]
                }}
            ]
        }}'''


def related(t):
    others = [x for x in TOOLS if x["slug"] != t["slug"]][:3]
    items = "\n".join(
        f'                    <a href="../{o["slug"]}/"><strong>{o["name"]}</strong><span>{o["short"]}</span></a>'
        for o in others
    )
    return f'''        <section class="related">
            <h2>Other free tools</h2>
            <div class="related-grid">
{items}
            </div>
        </section>'''


def content_tool(t):
    steps = "\n".join(
        f"                    <li><strong>{s[0]}</strong> — {s[1]}</li>" for s in t["steps"]
    )
    why = "\n".join(f"                    <li>{w}</li>" for w in t["why"])
    notes = "\n".join(f"                    <li>{n}</li>" for n in t["notes"])
    faq = "\n".join(
        f'''                <div class="faq-item">
                    <h3>{q}</h3>
                    <p>{a}</p>
                </div>'''
        for q, a in t["faq"]
    )
    return f'''        <article class="page-content">
            <h2>How it works</h2>
            <ol class="steps">
{steps}
            </ol>

            <h2>Why use this tool</h2>
            <ul>
{why}
            </ul>

            <h2>Good to know</h2>
            <ul>
{notes}
            </ul>

            <h2>Questions</h2>
{faq}
        </article>

{related(t)}'''


def content_home():
    return f'''        <article class="page-content">
            <h2>Nine tools, one page, zero uploads</h2>
            <p>Every tool below runs the same way: your browser reads the file from disk, processes it locally with FFmpeg compiled to WebAssembly, and hands you a download link. Nothing is sent anywhere, so there is no upload step, no storage bill and no queue.</p>
            <p>That also means it is genuinely free — there is no server to pay for, no account to create and no watermark to upsell you out of.</p>

            <h2>How it works</h2>
            <ol class="steps">
                <li><strong>Pick a tool</strong> — each one is a separate page with its own instructions.</li>
                <li><strong>Select your file</strong> — it is opened locally by the browser.</li>
                <li><strong>Download the result</strong> — processing finishes in the tab, and the file saves straight to your device.</li>
            </ol>

            <h2>Why browser-based</h2>
            <ul>
                <li><strong>Privacy by architecture.</strong> There is no backend, so there is nothing to breach, log or retain.</li>
                <li><strong>No watermark and no limits.</strong> Free means free here, not "free until you want the clean file".</li>
                <li><strong>Works offline.</strong> The engine is stored on this site, so after the first visit the tools keep working without a connection.</li>
                <li><strong>No install.</strong> No desktop app, no extension, no signup.</li>
            </ul>

            <h2>Good to know</h2>
            <ul>
                <li>The engine is about 32 MB and loads once per browser. Expect a short wait the first time.</li>
                <li>Processing speed depends on your device, not your connection.</li>
                <li>Very large files can hit browser memory limits, especially on mobile.</li>
            </ul>

            <h2>Questions</h2>
            <div class="faq-item">
                <h3>Is everything really free?</h3>
                <p>Yes. Every tool, every quality level, no watermark, no account and no payment.</p>
            </div>
            <div class="faq-item">
                <h3>Are my files uploaded?</h3>
                <p>No. There is no server component. The page downloads the engine once, then works entirely on your machine.</p>
            </div>
            <div class="faq-item">
                <h3>Do the output files have a watermark?</h3>
                <p>No. Output is byte-for-byte your content, re-encoded only where the operation requires it.</p>
            </div>
            <div class="faq-item">
                <h3>Why is the first load slow?</h3>
                <p>The browser downloads and compiles a 32 MB WebAssembly build of FFmpeg. It is cached afterwards, so later visits are fast.</p>
            </div>
        </article>'''


def content_privacy():
    return f'''        <article class="page-content">
            <h2>The short version</h2>
            <p>This site does not collect, store or transmit your files. There is no account system, no database and no server-side processing. Every video and audio file you open is read by your own browser and processed on your own device.</p>
            <p>We do use Google Analytics to count visits and see which tools are used. That measures the pages you load, not your media — your videos never leave your device.</p>

            <h2>What happens to your files</h2>
            <p>When you select a file, the browser reads it from your disk into memory. FFmpeg, compiled to WebAssembly, processes it inside the tab, and the result is offered back to you as a download. At no point is the file sent over the network. Closing or reloading the tab discards everything.</p>

            <h2>Cookies and analytics</h2>
            <p>This site uses Google Tag Manager to load Google Analytics. Google Analytics sets cookies and collects standard usage data such as pages viewed, approximate location (derived from IP address), browser and device type, and referring site. We use this only to understand which tools are useful and to improve the site. We do not sell it or use it for advertising.</p>
            <p>No file you process is ever included in that data. If you prefer not to be measured, block third-party scripts, use a browser that blocks tracking by default, or install Google's <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Analytics opt-out add-on</a>. The tools keep working exactly the same either way.</p>
            <p>Apart from Google Analytics, the engine is served from this same domain rather than a third-party CDN, so no other third-party requests are made.</p>

            <h2>Hosting</h2>
            <p>The site is served as static files by GitHub Pages. As with any web host, GitHub's servers see the usual request metadata (IP address, browser type) when you load a page. That is ordinary web server logging and is outside this project's control.</p>

            <h2>Contact</h2>
            <p>Questions about this policy can go to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
        </article>'''


# --------------------------------------------------------------------------
# Writers
# --------------------------------------------------------------------------


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True) if os.path.dirname(full) else None
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", path)


def page(title, desc, canonical, base, body_attrs, h1, lede, content, schema):
    return PAGE.substitute(
        title=title, desc=desc, canonical=canonical, base=base,
        body_attrs=body_attrs, h1=h1, lede=lede, content=content,
        schema=schema, tool_cards=tool_cards(), footer_links=footer_links(),
        author=AUTHOR, email=EMAIL, brand=BRAND, site=SITE,
        gtm_head=GTM_HEAD, gtm_body=GTM_BODY,
    )


def strip_app(html):
    """Remove the app shell, engine scripts and app.js from a content-only page."""
    start = html.index('        <!-- Loading Screen -->')
    end = html.index('        <article class="page-content">')
    html = html[:start] + html[end:]
    keep = [line for line in html.split("\n")
            if "vendor/ffmpeg.js" not in line
            and "vendor/util.js" not in line
            and 'src="../app.js"' not in line]
    return "\n".join(keep)


def main():
    # Home
    write("index.html", page(
        HOME["title"], HOME["desc"], SITE, "", ' data-tool=""',
        HOME["h1"], HOME["lede"], content_home(), schema_home(),
    ))

    # Tool pages
    for t in TOOLS:
        write(os.path.join(t["slug"], "index.html"), page(
            t["title"], t["desc"], SITE + t["slug"] + "/", "../",
            f' data-tool="{t["key"]}"',
            t["h1"], t["lede"], content_tool(t), schema_tool(t),
        ))

    # Privacy (static content only — no engine, no app shell)
    priv = page(
        PRIVACY["title"], PRIVACY["desc"], SITE + "privacy/", "../", "",
        PRIVACY["h1"], "No accounts, no upload — and your files never leave your device.",
        content_privacy(), schema_home(),
    )
    write("privacy/index.html", strip_app(priv))

    # Sitemap
    urls = [(SITE, "1.0")] + [(SITE + t["slug"] + "/", "0.9") for t in TOOLS] + [(SITE + "privacy/", "0.3")]
    body = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n  </url>"
        for u, p in urls
    )
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n')

    # Robots
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")

    print("done")


if __name__ == "__main__":
    main()
