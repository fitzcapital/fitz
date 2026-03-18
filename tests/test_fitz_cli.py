"""Tests for the installable Fitz CLI."""

from __future__ import annotations

import pytest

import fitz_cli


def test_main_dispatches_status_command(monkeypatch: pytest.MonkeyPatch):
    calls: list[str] = []

    def _fake_status_main() -> int:
        calls.append("status")
        return 7

    monkeypatch.setattr(fitz_cli, "_run_status_main", _fake_status_main)

    exit_code = fitz_cli.main(["status"])

    assert exit_code == 7
    assert calls == ["status"]


def test_main_requires_subcommand():
    with pytest.raises(SystemExit) as excinfo:
        fitz_cli.main([])

    assert excinfo.value.code == 2
