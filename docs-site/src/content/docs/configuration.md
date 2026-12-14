---
title: Configuration
description: Provider settings, output codec, and stream delivery for MSX Bridge
---

Install **MSX Bridge** from the Music Assistant Community Catalog. Existing
in-tree installations are migrated automatically when Music Assistant updates.

The provider exposes these settings in the Music Assistant UI under
**Settings → Providers → MSX Bridge**.

## Config Entries

| Key | Default | Description |
|-----|---------|-------------|
| `http_port` | `8099` | Port for the embedded HTTP server |
| `player_idle_timeout` | `30` | Minutes before an idle (unconnected) TV player is unregistered |
| `show_stop_notification` | `false` | Show an informational notice after MSX playback is stopped |
| `group_stream_mode` | `redirect` | Advanced: how audio is delivered to TVs |

## Output Codec

Select **Output codec** for each television in **Settings → Players**. New TVs
default to MP3; existing saved codec choices are preserved. Both stream
delivery modes use this per-player setting. The former provider-level
`output_format` setting has been removed because it was overridden by the
player's codec configuration.

| Format | Independent delivery | Notes |
|--------|----------------------|-------|
| `mp3` | Chunked, no estimated Content-Length | Broad decoder compatibility |
| `aac` | Chunked, no estimated Content-Length | Encoded size varies with content |
| `flac` | Chunked, no estimated Content-Length | Lossless |

New MSX players default to Music Assistant's `chunked` HTTP profile. Existing
explicitly saved per-player `http_profile` values are preserved. If redirected
MP3/AAC playback truncates or never reaches EOF, select `chunked` in the
player's advanced settings; MA Streamserver controls redirected response
headers. Universal Group flow streams remain continuous.

## Player Idle Timeout

TVs are registered as MA players on their first request. The idle timeout
controls when those players are cleaned up:

- **Activity** resets the timer (any HTTP request from the TV)
- **WebSocket connection** counts as activity; disconnection starts the timer
- Values below one minute are clamped to one minute
- Any request from an active TV refreshes its activity timestamp

## Stream Delivery Mode

Controls how audio reaches the TVs (config key `group_stream_mode`):

| Mode | Description | CPU |
|------|-------------|-----|
| `redirect` | TVs are redirected to fetch audio directly from the Music Assistant streamserver | Lowest (no local ffmpeg) |
| `independent` | Each TV gets its own proxied ffmpeg process | Higher (one per TV) |

`redirect` mode lets Music Assistant apply the per-player codec setting and DSP
itself. It falls back to `independent` automatically when the direct URL cannot
be resolved. Tracks that require a continuous queue stream (e.g. crossfade
enabled) are served through the local proxy instead, preserving per-track
progress on the TV.

Music Assistant core migrates the removed legacy `shared` value to
`independent` before the provider loads. Recreate any old native MSX groups as
Music Assistant Universal Groups.

## Stop and Pause Behavior

| Action | Effect on TV | Effect in MA |
|--------|-------------|--------------|
| **Stop** | Closes MSX player immediately | Sets player state to Stopped |
| **Pause** | Pauses playback, keeps MSX player open | Sets player state to Paused |
| **Play** (after pause) | Resumes from paused position | Sets player state to Playing |
| **Quick Stop** | Aborts stream + double WS stop broadcast | Stops immediately |

With `show_stop_notification` enabled, MSX ejects/hides playback immediately and
then shows “Playback stopped.” as an informational notice. No Continue dialog
can revive buffered playback.

## Playback Limitations

- Native progress-marker dragging is disabled for chunked transcodes.
  Forward/rewind and MA seek rebuild the stream at a source position.
- MA dev stops a paused queue after 30 seconds to release its stream. Resume
  uses Music Assistant's saved position.
