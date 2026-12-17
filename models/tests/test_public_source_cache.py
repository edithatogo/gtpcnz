from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from models.primarycare_model.data import public_source_snapshot


@pytest.fixture
def registry_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    public_source_snapshot._parse_public_sources.cache_clear()
    monkeypatch.setattr(public_source_snapshot, "PUBLIC_REGISTRY", tmp_path)
    yield tmp_path / "sources.public.v1.yaml"
    public_source_snapshot._parse_public_sources.cache_clear()


def _write_registry(path: Path, label: str) -> None:
    source = {
        "source_id": "synthetic-source",
        "label": label,
        "url_or_reference": "synthetic test fixture",
        "retrieval_date": "2026-12-17",
        "licence_status": "open",
        "public_access_status": "public",
        "checksum": "pending-download",
        "transform_description": "Synthetic fixture for registry cache validation",
        "claim_boundary": "Test fixture only",
    }
    path.write_text(yaml.safe_dump({"sources": [source]}), encoding="utf-8")


def test_public_source_loader_reuses_unchanged_registry(registry_path: Path) -> None:
    _write_registry(registry_path, "First")

    first = public_source_snapshot.load_public_sources()
    second = public_source_snapshot.load_public_sources()

    assert second is first
    assert second[0].label == "First"


def test_public_source_loader_refreshes_changed_registry(registry_path: Path) -> None:
    _write_registry(registry_path, "First")
    first = public_source_snapshot.load_public_sources()
    _write_registry(registry_path, "Later")

    second = public_source_snapshot.load_public_sources()

    assert first[0].label == "First"
    assert second[0].label == "Later"
    assert second is not first


def test_public_source_loader_revalidates_changed_registry(registry_path: Path) -> None:
    _write_registry(registry_path, "Valid")
    public_source_snapshot.load_public_sources()
    registry_path.write_text("sources:\n  - source_id: missing-required-fields\n", encoding="utf-8")

    with pytest.raises(ValidationError):
        public_source_snapshot.load_public_sources()
