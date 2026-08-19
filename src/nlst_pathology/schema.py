"""
Domain models used throughout the NLST Pathology Exploration project.

These dataclasses represent the main entities manipulated by the
library. They are progressively enriched during the exploration
pipeline and later converted into pandas DataFrames to build the
pathology catalog.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


# =============================================================================
# Batch
# =============================================================================

@dataclass(frozen=True)
class BatchInfo:
    """
    Information describing a pathology batch.
    """

    name: str
    cancer_type: str
    path: Path


# =============================================================================
# Filesystem Inventory
# =============================================================================

@dataclass
class SlideInventory:
    """
    Filesystem information for a pathology slide.
    """

    slide_id: str
    filename: str
    extension: str
    path: Path

    batch: str
    cancer_type: str

    file_size_bytes: int
    file_size_gb: float


# =============================================================================
# OpenSlide Metadata
# =============================================================================

@dataclass
class SlideMetadata:
    """
    Metadata extracted from an SVS file.
    """

    vendor: str | None = None
    scanner: str | None = None

    width: int | None = None
    height: int | None = None

    level_count: int | None = None
    objective_power: float | None = None

    mpp_x: float | None = None
    mpp_y: float | None = None

    quickhash: str | None = None


# =============================================================================
# Catalog Record
# =============================================================================

@dataclass
class SlideRecord:
    """
    Complete representation of a pathology slide.

    This class is the central entity of the exploration pipeline.
    New information discovered during exploration should be added
    here over time.
    """

    # -----------------------------------------------------------------
    # Inventory
    # -----------------------------------------------------------------

    slide_id: str

    filename: str
    extension: str
    path: Path

    batch: str
    cancer_type: str

    file_size_bytes: int
    file_size_gb: float

    # -----------------------------------------------------------------
    # Metadata
    # -----------------------------------------------------------------

    vendor: str | None = None
    scanner: str | None = None

    width: int | None = None
    height: int | None = None

    level_count: int | None = None
    objective_power: float | None = None

    mpp_x: float | None = None
    mpp_y: float | None = None

    quickhash: str | None = None

    # -----------------------------------------------------------------
    # Identifiers
    # -----------------------------------------------------------------

    patient_id: str | None = None
    case_id: str | None = None
    specimen_id: str | None = None
    study_id: str | None = None

    # -----------------------------------------------------------------
    # Matching
    # -----------------------------------------------------------------

    matched_ct: bool = False
    matched_clinical: bool = False

    # -----------------------------------------------------------------
    # Notes
    # -----------------------------------------------------------------

    notes: str | None = None