import sys

from atlas.cli import main


def test_cli_version(monkeypatch, capsys):
    # Simulate the command: atlas --version
    monkeypatch.setattr(sys, "argv", ["atlas", "--version"])

    try:
        main()
    except SystemExit as exc:
        assert exc.code == 0

    captured = capsys.readouterr()

    assert captured.out.strip() == "atlas 0.1.0"
