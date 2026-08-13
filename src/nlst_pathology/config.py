"""
Global configuration for the NLST Pathology Exploration project.

This module centralizes filesystem paths and global constants used
throughout the project.
"""

from pathlib import Path

# =============================================================================
# Project Paths
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SRC_ROOT = PROJECT_ROOT / "src"

NOTEBOOKS_ROOT = PROJECT_ROOT / "notebooks"

OUTPUT_ROOT = PROJECT_ROOT / "outputs"

# =============================================================================
# NLST Dataset Paths
# =============================================================================

DATA_ROOT = Path("/nfs/home/lucas_piovani/NLST-Datasets")

PATHOLOGY_ROOT = DATA_ROOT / "2-NLST-Pathology-Image-Batches"

# =============================================================================
# Output Directories
# =============================================================================

CATALOG_ROOT = OUTPUT_ROOT / "catalogs"

# =============================================================================
# Image Parameters
# =============================================================================

THUMBNAIL_SIZE = (512, 512)

SUPPORTED_SLIDE_EXTENSIONS = {
    ".svs",
}

# =============================================================================
# OpenSlide Metadata Keys
# =============================================================================

OPENSLIDE_KEYS = [
    "openslide.vendor",
    "openslide.level-count",
    "openslide.objective-power",
    "openslide.quickhash-1",
    "openslide.comment",
]

# =============================================================================
# Aperio Metadata Keys
# =============================================================================

APERIO_KEYS = [
    "aperio.AppMag",
    "aperio.Date",
    "aperio.Filename",
    "aperio.MPP",
    "aperio.ScanScope ID",
]

# =============================================================================
# Utility
# =============================================================================


def ensure_output_directories() -> None:
    """
    Create the standard output directories if they do not exist.
    """

    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    CATALOG_ROOT.mkdir(parents=True, exist_ok=True)