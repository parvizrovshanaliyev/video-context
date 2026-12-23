# Installed local runtime

Project: `/Users/parvizaliyev/Documents/my projects/video-context`.
Engine: pinned `mcp-video-analyzer` 0.12.1, reused directly. Dependencies are pinned in package-lock.json and uv.lock. The wrapper only validates input, strips optional cloud/cookie credentials, and saves reports; it does not implement its own media extraction or speech model.

```sh
"/Users/parvizaliyev/Documents/my projects/video-context/scripts/video-context" doctor
"/Users/parvizaliyev/Documents/my projects/video-context/scripts/video-context" analyze "https://www.instagram.com/reel/EXAMPLE/" --max-frames 6
"/Users/parvizaliyev/Documents/my projects/video-context/scripts/video-context" analyze "https://www.youtube.com/watch?v=VIDEO_ID" --max-frames 6
```

`--detail brief` skips frames and limits transcript entries, so use it only for an overview, not a claim of reading a full long transcript. `--language` can be supplied when the source language is known; do not guess it from the user's language.

For an explicitly supplied local file, the `import` command copies the file into the private inbox and returns its new path. Analyze that returned path. It refuses Photos libraries, non-video types and files above 2 GiB. Never scan a folder for candidates.

Local state: `~/Library/Application Support/VideoContext/` (inbox, runs, models and caches). The JSON summary gives `report_path`, `transcript_segments`, `frame_count`, `ocr_items` and warnings. Read that report only for the user's authorized source; frame paths belong to this run. Never substitute another person's media or unrelated files.

All optional OpenAI/TwelveLabs cloud keys and yt-dlp cookie variables are removed from the child environment. Hugging Face implicit tokens/telemetry are disabled. The local Whisper model may download public weights on first transcription. Native models and packages are not new cloud media-upload services.

The upstream package also provides MCP stdio. It is not globally registered by this skill: raw upstream local-path support is broader than this wrapper's inbox boundary. The CLI route works immediately and avoids changing unrelated MCP configuration. A permanently exposed MCP must preserve equivalent input restrictions before registration.

Alternative: vidIQ was found in the plugin directory for managed Reels/YouTube visual analysis but was not confirmed connected during setup. Do not assume it is available. Mira requires a paid external connector; its public repository alone is not a local video engine.
