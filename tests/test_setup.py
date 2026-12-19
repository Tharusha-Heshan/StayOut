import tomllib
from pathlib import Path

import stayout

ROOT = Path(__file__).resolve().parents[1]


def test_package_imports():
    assert stayout.__version__


def test_config_files_parse():
    defaults = tomllib.loads((ROOT / "config" / "defaults.toml").read_text(encoding="utf-8"))
    assert defaults["fuel"]["effect_s_per_lap"] > 0
    rules = tomllib.loads((ROOT / "config" / "event_rules.toml").read_text(encoding="utf-8"))
    assert rules["2025.Monaco"]["min_stops"] == 2
