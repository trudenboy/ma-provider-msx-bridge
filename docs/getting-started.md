[Back to README](../README.md) · [Architecture →](architecture.md)

# Getting Started

## Prerequisites

- [Music Assistant](https://music-assistant.io/) server
- [Media Station X](https://msx.benzac.de/) app installed on your Smart TV
- Python 3.14+
- [uv](https://github.com/astral-sh/uv) (used by MA for venv management)

## Installation

Install **MSX Bridge** from the Music Assistant Community Catalog. Existing
in-tree installations are migrated automatically when Music Assistant updates.

For a development checkout:

```bash
# 1. Clone the provider
git clone https://github.com/trudenboy/ma-provider-msx-bridge.git

# 2. Create the venv, MA checkout, dependencies, and provider symlink
cd ma-provider-msx-bridge
./scripts/setup.sh

# 3. Start the MA server (provider auto-loads)
source .venv/bin/activate
cd ma-server && python -m music_assistant --log-level debug
```

The provider starts an HTTP server on port `8099` by default. You can change this in MA Settings → MSX Bridge Provider.

## Configure Your TV

1. Open the **MSX app** on your Smart TV
2. Go to **Settings → Start Parameter**
3. Enter: `http://<YOUR_SERVER_IP>:8099/msx/start.json`
4. Restart MSX

The TV will load the menu automatically on next start.

## Verify It Works

Open the status dashboard in a browser:

```
http://<YOUR_SERVER_IP>:8099/
```

You should see:
- Provider status: **running**
- Registered players (appears after the TV connects for the first time)
- Quick-stop buttons per player

If the TV connected successfully, it will appear as a player in Music Assistant (under **Players**).

## What Happens Next

1. Browse your MA library on the TV (Albums, Artists, Playlists, Tracks, Search)
2. Click a track or album — playback starts on the TV
3. Control playback from the MA UI or the TV remote

## See Also

- [Architecture](architecture.md) — how the provider and TV communicate
- [Configuration](configuration.md) — change port, audio codec, timeout settings
- [Development](development.md) — run tests, lint, contribute code
