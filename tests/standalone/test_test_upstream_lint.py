"""Exercise the upstream compatibility lint wrapper's hook selection."""

# Exercise a fixed local script through a subprocess boundary.
# ruff: noqa: S603

import os
import shutil
import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "test-upstream.sh"


def test_lint_skips_moved_provider_hook(tmp_path: Path) -> None:
    """The mounted moved provider must not trip upstream's check_moved_providers."""
    git = shutil.which("git")
    bash = shutil.which("bash")
    assert git is not None
    assert bash is not None
    server = tmp_path / "ma-server"
    bin_dir = server / ".venv" / "bin"
    bin_dir.mkdir(parents=True)
    (server / "music_assistant" / "providers").mkdir(parents=True)
    (server / "tests" / "providers").mkdir(parents=True)
    python = bin_dir / "python"
    python.write_text("#!/bin/sh\n")
    python.chmod(0o755)
    (bin_dir / "activate").write_text('export PATH="$PWD/.venv/bin:$PATH"\n')
    record = tmp_path / "skip.txt"
    pre_commit = bin_dir / "pre-commit"
    pre_commit.write_text('#!/bin/sh\nprintf "%s" "$SKIP" > "$RECORD_FILE"\n')
    pre_commit.chmod(0o755)
    subprocess.run([git, "init", "-q"], cwd=server, check=True)

    result = subprocess.run(
        [bash, str(SCRIPT), "lint"],
        env={
            **os.environ,
            "MA_SERVER_DIR": str(server),
            "RECORD_FILE": str(record),
        },
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr or result.stdout
    assert "check_moved_providers" in record.read_text().split(",")
