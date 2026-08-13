from __future__ import annotations

from pathlib import Path

import pandas as pd

from .discovery import BatchInfo
from .discovery import list_slides
from .slide import close_slide
from .slide import open_slide


def build_metadata_catalog(
    batches: list[BatchInfo],
) -> pd.DataFrame:
    """
    Build a metadata catalog for one or more pathology batches.

    Parameters
    ----------
    batches
        List of pathology batches.

    Returns
    -------
    pandas.DataFrame
        One row per slide.
    """

    records = []

    for batch in batches:

        slides = list_slides(batch)

        for slide_path in slides:

            slide = open_slide(slide_path)

            file_size_bytes = slide_path.stat().st_size

            record = {
                # -----------------------------
                # Batch information
                # -----------------------------
                "batch": batch.name,
                "cancer_type": batch.cancer_type,

                # -----------------------------
                # File information
                # -----------------------------
                "filename": slide_path.name,
                "slide_id": slide_path.stem,
                "path": str(slide_path),

                "file_size_bytes": file_size_bytes,
                "file_size_mb": file_size_bytes / (1024**2),
                "file_size_gb": file_size_bytes / (1024**3),

                # -----------------------------
                # Image information
                # -----------------------------
                "width": slide.dimensions[0],
                "height": slide.dimensions[1],
                "level_count": slide.level_count,
            }

            # Add every OpenSlide property
            record.update(dict(slide.properties))

            records.append(record)

            close_slide(slide)

    return pd.DataFrame(records)