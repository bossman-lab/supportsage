"""Shared fixtures for SupportSage tests."""
import json
import os
import tempfile
import pytest
from pathlib import Path

from supportsage.learning.feedback import (
    FeedbackDB, PrintFeedback, SupportConfig, FeedbackDB,
)
from supportsage.learning.profile import PrinterProfile, MaterialProfile, ProfileManager


@pytest.fixture
def tmp_data_dir():
    """Create a temporary data directory for learning state."""
    with tempfile.TemporaryDirectory() as td:
        old = os.environ.get("_SUPPORTSAGE_TEST_DATA_DIR")
        os.environ["_SUPPORTSAGE_TEST_DATA_DIR"] = td
        yield td
        if old:
            os.environ["_SUPPORTSAGE_TEST_DATA_DIR"] = old
        else:
            os.environ.pop("_SUPPORTSAGE_TEST_DATA_DIR", None)


@pytest.fixture
def sample_config() -> SupportConfig:
    return SupportConfig(
        angle_threshold=50.0,
        strategy="balanced",
        support_type="tree",
        branch_radius=1.2,
        merge_distance=4.0,
        interface_thickness=0.3,
        density_mult=1.0,
    )


@pytest.fixture
def sample_record(sample_config) -> PrintFeedback:
    return PrintFeedback(
        model_hash="abc123def456",
        model_name="bracket.stl",
        support_config=sample_config,
        quality_score=85.0,
        defects={"stringing": 2.0},
        printer="bambu_x1c",
        material="PLA",
        user_rating=4,
        duration_min=120.0,
        notes="Good result",
    )


@pytest.fixture
def filled_db(sample_record) -> FeedbackDB:
    db = FeedbackDB()
    db.add(sample_record)
    # Add a few more
    for i in range(5):
        r = PrintFeedback(
            model_hash=f"model_{i:04x}",
            model_name=f"test_{i}.stl",
            support_config=SupportConfig(
                angle_threshold=45.0 + i * 5,
                strategy=["light", "balanced", "heavy"][i % 3],
                support_type="tree" if i % 2 == 0 else "pillar",
            ),
            quality_score=70.0 + i * 3,
            printer="bambu_x1c" if i % 2 == 0 else "prusa_mk4",
            material="PLA" if i < 3 else "PETG",
        )
        db.add(r)
    return db


@pytest.fixture
def sample_printer() -> PrinterProfile:
    return PrinterProfile(
        name="test_printer",
        model="Test Printer 1",
        nozzle_diameter=0.4,
        max_volumetric_speed=20.0,
        build_volume=(200, 200, 200),
        max_bridge_length=15.0,
    )


@pytest.fixture
def sample_material() -> MaterialProfile:
    return MaterialProfile(
        name="Test PLA",
        brand="TestBrand",
        type="PLA",
        nozzle_temp_c=215,
        bed_temp_c=60,
        fan_speed=100,
        retraction_distance=0.8,
    )
