# ReClip Headless

A lean, self-hosted media downloader for video and audio links.

It supports a web UI, but this fork is optimised for headless use so agents can fetch metadata or download media without needing a browser.

## What it does

- Download videos from 1000+ supported sites via yt-dlp
- Fetch metadata first with an info command
- Download as video or audio
- Keep output files in a configurable download folder
- Run either locally with Python/uv or in Docker

## Recommended usage

### Headless local use

```bash
uv run --with flask --with yt-dlp python cli.py info "https://..."
uv run --with flask --with yt-dlp python cli.py download "https://..." --format video
uv run --with flask --with yt-dlp python cli.py download "https://..." --format audio
```

### Custom download folder

```bash
RECLIP_DOWNLOAD_DIR=/path/to/downloads \
uv run --with flask --with yt-dlp python cli.py download "https://..."
```

### Docker

```bash
docker build -t reclip .
docker run --rm -it reclip info "https://..."
docker run --rm -it reclip download "https://..." --format video
```

Mount a persistent download folder if needed:

```bash
docker run --rm -it \
  -e RECLIP_DOWNLOAD_DIR=/downloads \
  -v "$PWD/downloads:/downloads" \
  reclip download "https://..."
```

## Files to know

- `cli.py` — headless command entrypoint
- `headless.py` — shared download and metadata logic
- `app.py` — thin Flask web wrapper
- `reclip.sh` — convenience launcher
- `Dockerfile` — headless container image

## Notes for AI agents

- Prefer the CLI path for simple link handling
- Avoid adding npm unless browser automation becomes necessary
- Keep the repo lean and reusable
- Use `RECLIP_DOWNLOAD_DIR` when you need predictable output paths

## Persistent copy

This repo is also preserved locally at:

`/volume1/Hermes/home/.hermes/resources/reclip-headless`
