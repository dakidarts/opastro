from __future__ import annotations

import configparser
import tomllib
from importlib import metadata as importlib_metadata
from pathlib import Path


def _version_from_setup_cfg(path: Path) -> str | None:
    parser = configparser.ConfigParser()
    try:
        parser.read(path, encoding="utf-8")
    except Exception:
        return None
    version = parser.get("metadata", "version", fallback="").strip()
    return version or None


def _version_from_pyproject(path: Path) -> str | None:
    try:
        with path.open("rb") as config_file:
            project = tomllib.load(config_file).get("project", {})
    except (OSError, tomllib.TOMLDecodeError):
        return None
    version = str(project.get("version", "")).strip()
    return version or None


def resolve_version(package_name: str = "opastro") -> str:
    # Prefer local repo version when running from source (avoids stale installed metadata).
    repo_root = Path(__file__).resolve().parents[2]
    local_version = _version_from_pyproject(repo_root / "pyproject.toml")
    if local_version:
        return local_version
    repo_setup_cfg = repo_root / "setup.cfg"
    if repo_setup_cfg.exists():
        local_version = _version_from_setup_cfg(repo_setup_cfg)
        if local_version:
            return local_version
    try:
        return importlib_metadata.version(package_name)
    except importlib_metadata.PackageNotFoundError:
        return "dev"
