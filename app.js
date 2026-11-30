/* ============================================================
   Video Toolkit - client-side video processing with FFmpeg.wasm
   Requires being served over http:// (not file://).
   ============================================================ */

// Absolute URL to the vendored core. Derived from this script's own URL so it
// resolves correctly on sub-pages like /compress-video/ as well as the root.
const CORE_BASE = new URL(
    'vendor/',
    (document.currentScript && document.currentScript.src) || document.baseURI
).href;

let ffmpeg = null;
let currentTool = null;
let selectedFile = null;
let additionalFile = null;
let videoDuration = 0;
let lastObjectURL = null;

const TOOL_TITLES = {
    compress: '📦 Compress Video',
    mp3: '🎵 Extract Audio (MP4 to MP3)',
    trim: '✂️ Trim Video',
    mute: '🔇 Mute Video',
    convert: '🔄 Convert Video Format',
    gif: '🎞️ Convert Video to GIF',
    merge: '🔗 Merge Videos',
    rotate: '🔃 Rotate Video',
    addaudio: '🎶 Add Audio to Video'
};

/* ------------------------------------------------------------
   Init
   ------------------------------------------------------------ */

async function initFFmpeg() {
    try {
        const { FFmpeg } = FFmpegWASM;

        ffmpeg = new FFmpeg();

        // coreURL + wasmURL are passed as absolute same-origin URLs, so the worker
        // can importScripts() the core without any blob/CORS workarounds.
        await ffmpeg.load({
            coreURL: CORE_BASE + 'ffmpeg-core.js',
            wasmURL: CORE_BASE + 'ffmpeg-core.wasm'
        });

        // Registered once, not per job.
        ffmpeg.on('progress', ({ progress }) => {
            if (typeof progress !== 'number' || !isFinite(progress)) return;
            updateProgress(Math.min(100, Math.max(0, Math.round(progress * 100))));
        });

        document.getElementById('loadingScreen').style.display = 'none';
        document.getElementById('mainContent').style.display = 'block';
    } catch (error) {
        console.error('Failed to load FFmpeg:', error);
        document.getElementById('loadingScreen').style.display = 'none';
        showFatalError(
            'Could not load the video engine. Make sure the page is served over http:// ' +
            '(run "python -m http.server 8000"), then refresh. Details: ' + error.message
        );
    }
}

/* ------------------------------------------------------------
   Tool selection
   ------------------------------------------------------------ */

function selectTool(tool) {
    currentTool = tool;

    document.querySelector('.tools-grid').style.display = 'none';
    document.getElementById('toolInterface').style.display = 'block';
    document.getElementById('toolTitle').textContent = TOOL_TITLES[tool];

    // Reset state
    selectedFile = null;
    additionalFile = null;
    videoDuration = 0;
    document.getElementById('videoFile').value = '';
    document.getElementById('additionalFile').value = '';
    document.getElementById('fileInfo').style.display = 'none';
    document.getElementById('resultSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
    document.getElementById('progressSection').style.display = 'none';

    // Additional upload
    const additionalUpload = document.getElementById('additionalUpload');
    const additionalInput = document.getElementById('additionalFile');
    if (tool === 'merge') {
        additionalUpload.style.display = 'block';
        additionalInput.accept = 'video/*';
        document.getElementById('additionalUploadText').textContent = '📁 Select second video file';
    } else if (tool === 'addaudio') {
        additionalUpload.style.display = 'block';
        additionalInput.accept = 'audio/*';
        document.getElementById('additionalUploadText').textContent = '📁 Select audio file (MP3, WAV, M4A)';
    } else {
        additionalUpload.style.display = 'none';
    }

    document.getElementById('toolOptions').innerHTML = buildToolOptions(tool);
}

function goBack() {
    document.querySelector('.tools-grid').style.display = 'grid';
    document.getElementById('toolInterface').style.display = 'none';
    currentTool = null;
    selectedFile = null;
    additionalFile = null;
}

/* ------------------------------------------------------------
   Tool option markup
   ------------------------------------------------------------ */

function buildToolOptions(tool) {
    switch (tool) {
        case 'compress':
            return `
                <div class="option-group">
                    <label>Select Quality Level:</label>
                    <div class="quality-buttons">
                        <button type="button" class="quality-btn" data-quality="small">
                            <h4>Small</h4>
                            <small>Low quality<br>Very small file<br>Good for WhatsApp</small>
                        </button>
                        <button type="button" class="quality-btn selected" data-quality="medium">
                            <h4>Medium</h4>
                            <small>Good quality<br>Medium file<br>Good for Instagram</small>
                        </button>
                        <button type="button" class="quality-btn" data-quality="high">
                            <h4>High</h4>
                            <small>Near original<br>Slightly smaller<br>Good for email</small>
                        </button>
                    </div>
                </div>
                <button type="button" class="process-btn">🚀 Compress Video</button>`;

        case 'mp3':
            return `
                <div class="info-box">
                    <p>✓ Extracts only the audio from your video</p>
                    <p>✓ Output format: MP3 (128 kbps)</p>
                    <p>✓ Perfect for songs, podcasts, lectures</p>
                </div>
                <button type="button" class="process-btn">🎵 Extract Audio</button>`;

        case 'trim':
            return `
                <div id="timeSliders" style="display: none;">
                    <div class="time-slider-group">
                        <label>Start Time:</label>
                        <input type="range" id="startTime" min="0" max="100" value="0" step="0.1">
                        <div class="time-display"><span id="startTimeDisplay">0:00</span></div>
                    </div>
                    <div class="time-slider-group">
                        <label>End Time:</label>
                        <input type="range" id="endTime" min="0" max="100" value="100" step="0.1">
                        <div class="time-display"><span id="endTimeDisplay">0:00</span></div>
                    </div>
                </div>
                <div class="info-box" id="trimHint">
                    <p>✓ Select a video first to choose the cut range</p>
                    <p>✓ Trim points snap to the nearest keyframe (instant, lossless)</p>
                </div>
                <button type="button" class="process-btn" id="processBtn" disabled>✂️ Trim Video</button>`;

        case 'mute':
            return `
                <div class="info-box">
                    <p>✓ Removes all audio from your video</p>
                    <p>✓ Video stream is copied, so quality is unchanged</p>
                </div>
                <button type="button" class="process-btn">🔇 Mute Video</button>`;

        case 'convert':
            return `
                <div class="option-group">
                    <label>Convert to:</label>
                    <select id="outputFormat">
                        <option value="mp4">MP4 (Most compatible)</option>
                        <option value="mov">MOV (Apple devices)</option>
                        <option value="webm">WebM (Web optimized)</option>
                    </select>
                </div>
                <div class="info-box">
                    <p>✓ MP4/MOV: remuxed without re-encoding (fast, lossless)</p>
                    <p>✓ WebM: re-encoded to VP8/Opus, which can take a while</p>
                </div>
                <button type="button" class="process-btn">🔄 Convert Format</button>`;

        case 'gif':
            return `
                <div class="option-group">
                    <label>GIF Duration (seconds):</label>
                    <input type="range" id="gifDuration" min="1" max="10" value="3" step="1">
                    <div class="time-display"><span id="gifDurationDisplay">3s</span></div>
                </div>
                <div class="option-group">
                    <label>Frame Rate:</label>
                    <select id="gifFps">
                        <option value="10">10 FPS (Smaller file)</option>
                        <option value="15" selected>15 FPS (Balanced)</option>
                        <option value="20">20 FPS (Smoother)</option>
                    </select>
                </div>
                <div class="info-box">
                    <p>✓ Creates an animated GIF from the first few seconds</p>
                    <p>✓ Uses a generated palette, so colours stay accurate</p>
                </div>
                <button type="button" class="process-btn">🎞️ Create GIF</button>`;

        case 'merge':
            return `
                <div class="info-box">
                    <p>✓ Videos are joined in order (first, then second)</p>
                    <p>✓ Best results when both clips share resolution and codec</p>
                    <p>✓ Falls back to re-encoding if a straight copy fails</p>
                </div>
                <button type="button" class="process-btn" id="processBtn" disabled>🔗 Merge Videos</button>`;

        case 'rotate':
            return `
                <div class="option-group">
                    <label>Rotation:</label>
                    <select id="rotationAngle">
                        <option value="90">90° Clockwise</option>
                        <option value="180">180° (Upside down)</option>
                        <option value="270">90° Counter-clockwise</option>
                    </select>
                </div>
                <button type="button" class="process-btn">🔃 Rotate Video</button>`;

        case 'addaudio':
            return `
                <div class="info-box">
                    <p>✓ Audio is added to your video</p>
                    <p>✓ Any existing audio track is replaced</p>
                    <p>✓ Output length follows the shorter of the two files</p>
                </div>
                <button type="button" class="process-btn" id="processBtn" disabled>🎶 Add Audio</button>`;

        default:
            return '';
    }
}

/* ------------------------------------------------------------
   File handling
   ------------------------------------------------------------ */

function handleFileSelect(event) {
    const file = event.target.files[0];
    if (!file) return;

    selectedFile = file;
    document.getElementById('fileName').textContent = file.name;
    document.getElementById('fileSize').textContent = formatFileSize(file.size);
    document.getElementById('fileInfo').style.display = 'block';
    hideError();

    enableProcessButtonIfReady();

    if (currentTool === 'trim') {
        loadTrimMetadata(file);
    }
}

function handleAdditionalFile(event) {
    const file = event.target.files[0];
    if (!file) return;

    additionalFile = file;
    hideError();
    enableProcessButtonIfReady();
}

function enableProcessButtonIfReady() {
    const btn = document.getElementById('processBtn');
    if (!btn) return;

    if (currentTool === 'merge') {
        btn.disabled = !(selectedFile && additionalFile);
    } else if (currentTool === 'addaudio') {
        btn.disabled = !(selectedFile && additionalFile);
    } else if (currentTool === 'trim') {
        btn.disabled = !videoDuration;
    }
}

function loadTrimMetadata(file) {
    const video = document.createElement('video');
    video.preload = 'metadata';
    const url = URL.createObjectURL(file);

    video.onloadedmetadata = function () {
        videoDuration = video.duration;

        if (!isFinite(videoDuration) || videoDuration <= 0) {
            URL.revokeObjectURL(url);
            showError('Could not read the duration of this video. Try a different file.');
            return;
        }

        document.getElementById('timeSliders').style.display = 'block';
        const start = document.getElementById('startTime');
        const end = document.getElementById('endTime');
        start.max = videoDuration;
        start.value = 0;
        end.max = videoDuration;
        end.value = videoDuration;

        const hint = document.getElementById('trimHint');
        if (hint) hint.style.display = 'none';

        updateTimeDisplay();
        URL.revokeObjectURL(url);
        enableProcessButtonIfReady();
    };

    video.onerror = function () {
        URL.revokeObjectURL(url);
        showError('This file could not be read as a video.');
    };

    video.src = url;
}

function selectQuality(btn) {
    document.querySelectorAll('.quality-btn').forEach(b => b.classList.remove('selected'));
    btn.classList.add('selected');
}

function updateTimeDisplay() {
    const start = parseFloat(document.getElementById('startTime').value) || 0;
    const end = parseFloat(document.getElementById('endTime').value) || 0;

    document.getElementById('startTimeDisplay').textContent = formatTime(start);
    document.getElementById('endTimeDisplay').textContent = formatTime(end);
}

/* ------------------------------------------------------------
   Job building: one place that knows how to build each command
   ------------------------------------------------------------ */

function baseName(name) {
    return name.replace(/\.[^/.]+$/, '') || 'video';
}

function extOf(name, fallback) {
    const m = /\.([a-z0-9]{1,5})$/i.exec(name || '');
    return m ? m[1].toLowerCase() : (fallback || 'mp4');
}

async function buildJob(tool, inName, extraName) {
    switch (tool) {
        case 'compress': {
            const sel = document.querySelector('.quality-btn.selected');
            const quality = (sel && sel.dataset.quality) || 'medium';

            const settings = {
                small: ['-crf', '28', '-preset', 'slow', '-vf', 'scale=-2:480', '-b:a', '64k'],
                medium: ['-crf', '23', '-preset', 'medium', '-vf', 'scale=-2:720', '-b:a', '128k'],
                high: ['-crf', '18', '-preset', 'fast', '-b:a', '192k']
            }[quality];

            return {
                outName: 'output.mp4',
                outExt: 'mp4',
                downloadName: baseName(selectedFile.name) + '-compressed.mp4',
                attempts: [
                    ['-y', '-i', inName, '-c:v', 'libx264', ...settings, '-c:a', 'aac', 'output.mp4']
                ]
            };
        }

        case 'mp3':
            return {
                outName: 'output.mp3',
                outExt: 'mp3',
                downloadName: baseName(selectedFile.name) + '.mp3',
                attempts: [
                    ['-y', '-i', inName, '-vn', '-acodec', 'libmp3lame', '-b:a', '128k', 'output.mp3']
                ]
            };

        case 'trim': {
            const start = parseFloat(document.getElementById('startTime').value) || 0;
            const end = parseFloat(document.getElementById('endTime').value) || 0;
            const duration = end - start;

            if (duration < 0.2) {
                throw new Error('End time must be at least 0.2s after the start time.');
            }

            // -ss before -i gives a fast, keyframe-aligned seek
            return {
                outName: 'output.mp4',
                outExt: 'mp4',
                downloadName: baseName(selectedFile.name) + '-trimmed.mp4',
                attempts: [
                    ['-y', '-ss', start.toFixed(2), '-i', inName, '-t', duration.toFixed(2),
                     '-c', 'copy', '-avoid_negative_ts', 'make_zero', 'output.mp4']
                ]
            };
        }

        case 'mute':
            return {
                outName: 'output.mp4',
                outExt: 'mp4',
                downloadName: baseName(selectedFile.name) + '-muted.mp4',
                attempts: [
                    ['-y', '-i', inName, '-an', '-c:v', 'copy', 'output.mp4']
                ]
            };

        case 'convert': {
            const target = document.getElementById('outputFormat').value;

            if (target === 'webm') {
                return {
                    outName: 'output.webm',
                    outExt: 'webm',
                    downloadName: baseName(selectedFile.name) + '.webm',
                    attempts: [
                        ['-y', '-i', inName, '-c:v', 'libvpx', '-b:v', '2M',
                         '-c:a', 'libopus', '-b:a', '96k', 'output.webm']
                    ]
                };
            }

            return {
                outName: 'output.' + target,
                outExt: target,
                downloadName: baseName(selectedFile.name) + '.' + target,
                attempts: [
                    // Remux first; if the codecs do not fit the container, re-encode.
                    ['-y', '-i', inName, '-c', 'copy', 'output.' + target],
                    ['-y', '-i', inName, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                     '-c:a', 'aac', 'output.' + target]
                ]
            };
        }

        case 'gif': {
            const seconds = document.getElementById('gifDuration').value;
            const fps = document.getElementById('gifFps').value;
            const filter =
                `fps=${fps},scale=320:-2:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse`;

            return {
                outName: 'output.gif',
                outExt: 'gif',
                downloadName: baseName(selectedFile.name) + '.gif',
                attempts: [
                    ['-y', '-i', inName, '-t', String(seconds),
                     '-filter_complex', filter, '-loop', '0', 'output.gif']
                ]
            };
        }

        case 'merge': {
            await ffmpeg.writeFile('concat.txt', `file '${inName}'\nfile '${extraName}'\n`);

            return {
                outName: 'output.mp4',
                outExt: 'mp4',
                downloadName: 'merged.mp4',
                attempts: [
                    ['-y', '-f', 'concat', '-safe', '0', '-i', 'concat.txt',
                     '-c', 'copy', 'output.mp4'],
                    ['-y', '-f', 'concat', '-safe', '0', '-i', 'concat.txt',
                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                     '-c:a', 'aac', 'output.mp4']
                ]
            };
        }

        case 'rotate': {
            const angle = document.getElementById('rotationAngle').value;

            // transpose: 1 = 90° CW, 2 = 90° CCW
            let filter;
            if (angle === '90') filter = 'transpose=1';
            else if (angle === '180') filter = 'transpose=1,transpose=1';
            else filter = 'transpose=2';

            return {
                outName: 'output.mp4',
                outExt: 'mp4',
                downloadName: baseName(selectedFile.name) + '-rotated.mp4',
                attempts: [
                    ['-y', '-i', inName, '-vf', filter,
                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                     '-c:a', 'copy', 'output.mp4']
                ]
            };
        }

        case 'addaudio':
            return {
                outName: 'output.mp4',
                outExt: 'mp4',
                downloadName: baseName(selectedFile.name) + '-with-audio.mp4',
                attempts: [
                    ['-y', '-i', inName, '-i', extraName,
                     '-map', '0:v:0', '-map', '1:a:0',
                     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                     '-shortest', 'output.mp4']
                ]
            };

        default:
            throw new Error('Unknown tool: ' + tool);
    }
}

/* ------------------------------------------------------------
   Main processing
   ------------------------------------------------------------ */

async function processVideo() {
    if (!ffmpeg) {
        showError('The engine is still loading. Please wait a moment.');
        return;
    }
    if (!selectedFile) {
        showError('Please select a video file first.');
        return;
    }
    if ((currentTool === 'merge' || currentTool === 'addaudio') && !additionalFile) {
        showError('Please select the additional file.');
        return;
    }

    const btn = document.querySelector('.process-btn');
    const written = [];
    let job = null;

    hideError();
    document.getElementById('resultSection').style.display = 'none';
    if (btn) btn.disabled = true;
    showProgress();

    try {
        const { fetchFile } = FFmpegUtil;

        const inName = 'input.' + extOf(selectedFile.name);
        await ffmpeg.writeFile(inName, await fetchFile(selectedFile));
        written.push(inName);

        let extraName = null;
        if (additionalFile) {
            extraName = 'input2.' + extOf(additionalFile.name, 'dat');
            await ffmpeg.writeFile(extraName, await fetchFile(additionalFile));
            written.push(extraName);
        }

        job = await buildJob(currentTool, inName, extraName);

        let exitCode = -1;
        for (const args of job.attempts) {
            exitCode = await ffmpeg.exec(args);
            if (exitCode === 0) break;
            // Remove whatever partial output the failed attempt produced.
            try { await ffmpeg.deleteFile(job.outName); } catch (e) { /* nothing to clean */ }
        }

        if (exitCode !== 0) {
            throw new Error(
                'FFmpeg exited with code ' + exitCode +
                '. The file may use a codec this build does not support.'
            );
        }

        const data = await ffmpeg.readFile(job.outName);
        const blob = new Blob([data], { type: mimeFor(job.outExt) });

        if (lastObjectURL) URL.revokeObjectURL(lastObjectURL);
        lastObjectURL = URL.createObjectURL(blob);

        updateProgress(100);
        showResult(lastObjectURL, job.downloadName, blob.size);
        setTimeout(hideProgress, 600);
    } catch (error) {
        console.error('Processing error:', error);
        hideProgress();
        showError(error.message || String(error));
    } finally {
        // Clean up the virtual filesystem and re-enable the button.
        for (const name of written) {
            try { await ffmpeg.deleteFile(name); } catch (e) { /* already gone */ }
        }
        try { await ffmpeg.deleteFile('concat.txt'); } catch (e) { /* not created */ }
        if (job) {
            try { await ffmpeg.deleteFile(job.outName); } catch (e) { /* already gone */ }
        }
        if (btn) btn.disabled = false;
    }
}

/* ------------------------------------------------------------
   Helpers
   ------------------------------------------------------------ */

function formatFileSize(bytes) {
    if (!bytes) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.min(sizes.length - 1, Math.floor(Math.log(bytes) / Math.log(k)));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function formatTime(seconds) {
    const total = Math.max(0, Math.floor(seconds));
    const mins = Math.floor(total / 60);
    const secs = total % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
}

function mimeFor(ext) {
    return {
        mp4: 'video/mp4',
        mov: 'video/quicktime',
        webm: 'video/webm',
        mp3: 'audio/mpeg',
        gif: 'image/gif'
    }[ext] || 'application/octet-stream';
}

function showProgress() {
    document.getElementById('progressSection').style.display = 'block';
    updateProgress(0);
}

function hideProgress() {
    document.getElementById('progressSection').style.display = 'none';
}

function updateProgress(percent) {
    document.getElementById('progressFill').style.width = percent + '%';
    document.getElementById('progressText').textContent = `Processing... ${percent}%`;
}

function showResult(url, filename, size) {
    const resultSection = document.getElementById('resultSection');
    resultSection.style.display = 'block';

    const info = document.getElementById('resultInfo');
    info.textContent = '';

    const nameP = document.createElement('p');
    nameP.innerHTML = '<strong>File:</strong> ';
    nameP.appendChild(document.createTextNode(filename));

    const sizeP = document.createElement('p');
    sizeP.innerHTML = '<strong>Size:</strong> ';
    sizeP.appendChild(document.createTextNode(formatFileSize(size)));

    info.appendChild(nameP);
    info.appendChild(sizeP);

    const downloadBtn = document.getElementById('downloadBtn');
    downloadBtn.href = url;
    downloadBtn.download = filename;
}

function showError(message) {
    document.getElementById('errorSection').style.display = 'block';
    document.getElementById('errorMessage').textContent = message;
}

function hideError() {
    document.getElementById('errorSection').style.display = 'none';
    document.getElementById('errorMessage').textContent = '';
}

function showFatalError(message) {
    document.getElementById('fatalError').style.display = 'block';
    document.getElementById('fatalErrorMessage').textContent = message;
}

/* ------------------------------------------------------------
   Wiring
   ------------------------------------------------------------ */

document.querySelector('.tools-grid').addEventListener('click', (event) => {
    const card = event.target.closest('.tool-card');
    if (card) selectTool(card.dataset.tool);
});

document.getElementById('backBtn').addEventListener('click', goBack);
document.getElementById('videoFile').addEventListener('change', handleFileSelect);
document.getElementById('additionalFile').addEventListener('change', handleAdditionalFile);

// Delegated so it keeps working after the options panel is rebuilt.
document.getElementById('toolOptions').addEventListener('click', (event) => {
    const qualityBtn = event.target.closest('.quality-btn');
    if (qualityBtn) {
        selectQuality(qualityBtn);
        return;
    }
    const processBtn = event.target.closest('.process-btn');
    if (processBtn && !processBtn.disabled) processVideo();
});

document.getElementById('toolOptions').addEventListener('input', (event) => {
    if (event.target.id === 'startTime' || event.target.id === 'endTime') {
        updateTimeDisplay();
    }
    if (event.target.id === 'gifDuration') {
        document.getElementById('gifDurationDisplay').textContent = event.target.value + 's';
    }
});

// Open the tool this page is dedicated to, if any, once the engine is ready.
window.addEventListener('load', async () => {
    await initFFmpeg();
    const preset = document.body.dataset.tool;
    if (preset && TOOL_TITLES[preset]) selectTool(preset);
});
