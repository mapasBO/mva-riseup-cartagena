"""Shared helpers: load the city config and build guide-compliant paths and names.

Works in the QGIS Python console (QGIS ships PyYAML) and in plain Python.
"""
from __future__ import annotations

import csv
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]


def load_config(city: str = "cartagena") -> dict:
    cfg = yaml.safe_load((REPO / "config" / f"{city}.yaml").read_text(encoding="utf-8"))
    local = REPO / "config" / "local_paths.yaml"
    if not local.exists():
        raise FileNotFoundError(
            "config/local_paths.yaml not found: copy local_paths.example.yaml and edit it")
    cfg["paths"] = yaml.safe_load(local.read_text(encoding="utf-8"))
    return cfg


def city_root(cfg: dict) -> Path:
    """<mva_root>/<ISO3>/<City>"""
    return Path(cfg["paths"]["mva_root"]) / cfg["country_iso3"] / cfg["city"]


def stage_dir(cfg: dict, stage: str, dim: str) -> Path:
    """e.g. stage_dir(cfg, 'Data_Output', 'CC')"""
    if stage not in cfg["stages"] or dim not in cfg["dimensions"]:
        raise ValueError(f"unknown stage/dimension: {stage}/{dim}")
    return city_root(cfg) / stage / dim


def indicator_name(cfg: dict, dim: str, n: int, name: str) -> str:
    return cfg["naming"]["indicator"].format(city=cfg["city"], dim=dim, n=n, name=name)


def read_crosswalk(cfg: dict) -> list[dict]:
    with open(REPO / cfg["crosswalk"], encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))
