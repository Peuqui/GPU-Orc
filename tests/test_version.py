from importlib.metadata import version
from pathlib import Path

import pytest
import yaml
from test_config import CONSUMERS
from test_server import call, url  # noqa: F401  (url is a fixture)

import gpu_orc
from gpu_orc.__main__ import main
from gpu_orc.server import GpuOrcServer


def test_the_version_comes_from_the_package_metadata() -> None:
    assert gpu_orc.__version__ == version("gpu-orc")


def test_health_and_status_name_the_version(url: str) -> None:  # noqa: F811
    assert call(f"{url}/health")[1]["version"] == gpu_orc.__version__
    assert call(f"{url}/status")[1]["version"] == gpu_orc.__version__


def test_cli_prints_the_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out.strip() == f"gpu-orc {gpu_orc.__version__}"


def test_serve_logs_name_and_version_at_start(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch,
) -> None:
    config = tmp_path / "config.yaml"
    config.write_text(yaml.safe_dump({
        "listen": {"host": "127.0.0.1", "port": 0}, "consumers": CONSUMERS, "hold_file": str(tmp_path / "hold.json"),
    }))

    def stop(_server: GpuOrcServer) -> None:
        raise KeyboardInterrupt

    monkeypatch.setattr(GpuOrcServer, "serve_forever", stop)
    assert main(["serve", "--config", str(config)]) == 0
    assert capsys.readouterr().out.startswith(f"gpu-orc {gpu_orc.__version__} listening on ")
