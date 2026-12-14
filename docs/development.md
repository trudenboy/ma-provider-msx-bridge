[← Configuration](configuration.md) · [Back to README](../README.md) · [Contributing →](contributing.md)

# Development

## Prerequisites

- Python 3.14+
- [uv](https://github.com/astral-sh/uv) — used by MA for venv and dependency management

## Setup

```bash
# Clone the provider
git clone https://github.com/trudenboy/ma-provider-msx-bridge.git

# Create the venv, MA checkout, dependencies, and provider symlink
cd ma-provider-msx-bridge
./scripts/setup.sh
```

`setup.sh` does the following:
1. Creates `.venv/` with uv
2. Installs MA and test dependencies
3. Symlinks `provider/` into `ma-server/music_assistant/providers/msx_bridge`

## Running the Server

```bash
source .venv/bin/activate
cd ma-server && python -m music_assistant --log-level debug
```

The test-server script provides start/stop/status/log commands:

```bash
./scripts/test-server.sh start
./scripts/test-server.sh status
./scripts/test-server.sh log
./scripts/test-server.sh stop
```

## Running Tests

Run the provider suite against the mounted upstream Music Assistant checkout:

```bash
./scripts/test-upstream.sh test
```

For playback-client changes, run the Node.js smoke check from the provider root:

```bash
node scripts/e2e/client-smoke.cjs provider/static/plugin.html
```

It checks the shared client, native media feedback, search-handler composition,
volume actions, repeated initialization, and connection cleanup without a device.

### Test Structure

| File | Covers |
|------|--------|
| `test_audio_stream.py` | Independent ffmpeg stream proxy, pacing, and cleanup |
| `test_http_server.py` | HTTP routes, responses, and error cases |
| `test_library_contracts.py` | Music Assistant library API contracts |
| `test_mappers.py` | MA → MSX JSON mappers |
| `test_models.py` | Pydantic model validation |
| `test_native_completion.py` | Native decoder completion and repeat semantics |
| `test_party_qr_cover.py` | Party QR endpoints and cover compositor |
| `test_player.py` | MSXPlayer state machine, media events, seek/pause |
| `test_playlist.py` | MSX native playlist endpoints |
| `test_provider.py` | Provider lifecycle, player registration, protocol wiring |
| `test_queue_notifications.py` | Queue and WebSocket notification suppression |
| `test_init.py` | Config entry setup and capabilities |

## Linting & Type Checking

```bash
./scripts/test-upstream.sh lint
./scripts/test-upstream.sh type
./scripts/test-upstream.sh all
```

## Code Standards

- `from __future__ import annotations` at the top of every file
- Type hints on all functions
- All I/O uses `async/await` (aiohttp)
- Follow patterns from MA reference providers (`_demo_player_provider`, `sendspin`)

### Commit Message Format

`type(scope): description`

| Type | When |
|------|------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `refactor` | Code restructuring without behavior change |
| `test` | Adding or updating tests |
| `chore` | Maintenance, dependency updates |

Examples:
```
feat(provider): add search endpoint for MSX content pages
fix(player): correct elapsed time calculation on pause
docs: update README with architecture diagrams
```

## Key Files

| File | Purpose |
|------|---------|
| `provider/provider.py` | `MSXBridgeProvider` — main provider class |
| `provider/player.py` | `MSXPlayer` — per-TV player state |
| `provider/http_server.py` | All HTTP routes |
| `provider/constants.py` | Config keys and defaults |
| `tests/conftest.py` | `MockMusicAssistant` and shared fixtures |
| `scripts/setup.sh` | Dev environment setup |
| `scripts/test-upstream.sh` | Official MA compatibility gate |

See [CLAUDE.md](../CLAUDE.md) for detailed MA conventions, key flows, and gotchas.

## See Also

- [Architecture](architecture.md) — provider structure and key flows
- [Contributing](contributing.md) — PR process, review guidelines
- [API Reference](api.md) — all HTTP endpoints for testing manually

## Native device acceptance

Use [the MSX E2E runner](e2e/runner.md) on the isolated Docker stand. Provider type and compatibility checks use `./scripts/test-upstream.sh all` against current official MA; the standalone repository environment can resolve an older MA installation and is not the authoritative contract gate. Core fixes must also pass the relevant controller suite and full MA pre-commit in the patched checkout.
