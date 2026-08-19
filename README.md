# PUB-NLST-Multimodal-Exploration

## NLST Pathology Datasets Exploration

Initial exploratory analyses of the pathology image collections from the National Lung Screening Trial (NLST), aiming to understand their organization, metadata, and potential relationships with other NLST datasets (CT scans, clinical data, pathology reports, outcomes, etc.).

---

## Overview

The NLST contains several heterogeneous datasets collected throughout the lung cancer screening trial. Among them are digital pathology slides stored as **Whole Slide Images (WSIs)** in `.svs` format.

This repository focuses on the initial exploration of these pathology datasets with the following objectives:

- understand the structure of each pathology collection;
- characterize every pathology batch;
- inspect the metadata embedded in each Whole Slide Image;
- generate visual summaries of the dataset;
- identify possible identifiers that may allow matching pathology slides with other NLST datasets;
- build reusable catalogs to support future multimodal integration.

The long-term objective is to construct a unified multimodal dataset linking pathology, CT imaging and clinical information.

---

## Repository Structure

```text
.
├── notebooks
│   ├── exploration
│   │   └── 01_pathology_batch1_exploration.ipynb
│   └── analysis
│
├── outputs
│   ├── batch1
│   │   ├── inventory
│   │   ├── metadata
│   │   ├── reports
│   │   └── thumbnails
│   │
│   └── catalogs
│
├── src
│   └── nlst_pathology
│       ├── catalog.py
│       ├── config.py
│       ├── discovery.py
│       ├── inventory.py
│       ├── matching.py
│       ├── schema.py
│       ├── slide.py
│       ├── utils.py
│       └── visualization.py
│
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Project Philosophy

Instead of writing monolithic notebooks, the project separates reusable functionality into a lightweight Python library.

The notebooks become responsible only for orchestrating the exploration, while the reusable logic lives inside `src/nlst_pathology`.

This makes the exploration:

- reproducible;
- modular;
- reusable across pathology batches;
- easier to extend as new NLST datasets are explored.

---

## Library Modules

### `config.py`

Centralizes project configuration.

Contains:

- project paths
- dataset locations
- output folders
- thumbnail configuration
- supported slide extensions

---

### `discovery.py`

Responsible for discovering pathology datasets.

Main responsibilities:

- locate cancer collections
- locate batches
- enumerate `.svs` files
- summarize dataset organization

---

### `inventory.py`

Computes high-level statistics for pathology batches.

Examples:

- number of slides
- storage usage
- file size statistics
- descriptive summaries

---

### `slide.py`

Wrapper around OpenSlide.

Provides utilities to:

- open slides
- inspect dimensions
- inspect pyramid levels
- extract metadata
- summarize slides
- safely close slide objects

---

### `catalog.py`

Builds metadata catalogs.

Produces one row per Whole Slide Image, combining:

- batch information
- filesystem information
- image properties
- OpenSlide metadata
- Aperio metadata

This catalog becomes the main artifact for downstream analyses.

---

### `matching.py`

Reserved for future multimodal integration.

Future responsibilities include matching pathology slides with:

- CT scans
- pathology reports
- clinical datasets
- patient identifiers
- outcomes
- mortality data

---

### `schema.py`

Defines shared schemas used across the project.

Provides dataclasses describing:

- slide metadata
- pathology catalogs
- inventory summaries

---

### `utils.py`

General-purpose helper functions.

Examples:

- filesystem utilities
- directory creation
- formatting
- miscellaneous helpers

---

### `visualization.py`

Visualization utilities.

Examples:

- thumbnail generation
- thumbnail grids
- contact sheets
- gallery visualization
- exploratory quality control

---

## Notebook Workflow

Each notebook follows the same workflow regardless of the pathology batch being explored.

### 1. Dataset discovery

Locate all available batches.

```python
discover_batches()
```

---

### 2. Inventory

Compute descriptive statistics.

Examples:

- number of slides
- storage usage
- file size distribution

---

### 3. Metadata extraction

Extract metadata from every Whole Slide Image.

Produces the metadata catalog.

---

### 4. Visual exploration

Generate thumbnails.

Examples:

- random slides
- largest slides
- gallery visualization

---

### 5. Exploratory analysis

Investigate:

- scanner metadata
- magnification
- image resolutions
- metadata completeness
- possible identifiers

---

## Metadata Catalog

The main artifact generated during the exploration is the **metadata catalog**.

Each row corresponds to **one Whole Slide Image (WSI)**.

This table is intended to serve as the central reference dataset for future multimodal matching.

---

## Metadata Fields

| **Column** | **Description** | **Example** |
|------------|-----------------|-------------|
| `batch` | Pathology batch where the slide belongs. | `batch1` |
| `cancer_type` | Cancer subtype collection. | `2-1-Adenocarcinoma` |
| `filename` | Original SVS filename. | `10015.svs` |
| `slide_id` | Identifier derived from the filename. Candidate for future dataset matching. | `10015` |
| `path` | Absolute file path. | `/.../batch1/10015.svs` |
| `file_size_bytes` | File size in bytes. | `1087542952` |
| `file_size_mb` | File size in megabytes. | `1037.4` |
| `file_size_gb` | File size in gigabytes. | `1.01` |
| `width` | Width of the highest-resolution image. | `89295` |
| `height` | Height of the highest-resolution image. | `85227` |
| `image_area` | Total image area (`width × height`). | `7610154465` |
| `level_count` | Number of resolution pyramid levels. | `4` |
| `aperio.AppMag` | Scanner magnification. | `40x` |
| `aperio.DSR ID` | Internal scanner/server identifier. | `ap1293-dsr` |
| `aperio.Date` | Scanning date. | `07/15/09` |
| `aperio.Filename` | Filename stored by the scanner. | `10015` |
| `aperio.Focus Offset` | Focus correction applied during scanning. | `0.000000` |
| `aperio.ICC Profile` | Color calibration profile. | `ScanScope v1` |
| `aperio.ImageID` | Internal image identifier. | `10015` |
| `aperio.Left` | Horizontal origin of scanned region. | `28.810900` |
| `aperio.LineAreaXOffset` | Horizontal camera offset. | `0.000000` |
| `aperio.LineAreaYOffset` | Vertical camera offset. | `0.000000` |
| `aperio.LineCameraSkew` | Camera skew correction. | `0.000000` |
| `aperio.MPP` | Microns per pixel. | `0.2500` |
| `aperio.OriginalWidth` | Original scanned width. | `93000` |
| `aperio.Originalheight` | Original scanned height. | `85327` |
| `aperio.ScanScope ID` | Physical scanner identifier. | `SS1293` |
| `aperio.StripeWidth` | Acquisition stripe width. | `1000` |
| `aperio.Time` | Scanning time. | `09:47:59` |
| `aperio.Top` | Vertical origin of scanned region. | `21.941212` |
| `aperio.User` | Scanner session/user identifier. | `UUID` |
| `openslide.associated.macro.height` | Macro image height. | `431` |
| `openslide.associated.macro.width` | Macro image width. | `1280` |
| `openslide.associated.thumbnail.height` | Embedded thumbnail height. | `768` |
| `openslide.associated.thumbnail.width` | Embedded thumbnail width. | `804` |
| `openslide.associated.thumbnail.icc-size` | ICC profile size for thumbnail. | `141992` |
| `openslide.comment` | Complete scanner description string. | `Aperio Image Library...` |
| `openslide.icc-size` | ICC profile size. | `141992` |
| `openslide.level-count` | Number of pyramid levels reported by OpenSlide. | `4` |
| `openslide.level[0].downsample` | Downsample factor at level 0. | `1.0` |
| `openslide.level[0].width` | Level 0 width. | `89295` |
| `openslide.level[0].height` | Level 0 height. | `85227` |
| `openslide.level[0].tile-width` | Tile width. | `256` |
| `openslide.level[0].tile-height` | Tile height. | `256` |
| `openslide.level[1].downsample` | Downsample factor at level 1. | `4.0001` |
| `openslide.level[1].width` | Level 1 width. | `22323` |
| `openslide.level[1].height` | Level 1 height. | `21306` |
| `openslide.level[1].tile-width` | Tile width. | `256` |
| `openslide.level[1].tile-height` | Tile height. | `256` |
| `openslide.level[2].downsample` | Downsample factor at level 2. | `16.0023` |
| `openslide.level[2].width` | Level 2 width. | `5580` |
| `openslide.level[2].height` | Level 2 height. | `5326` |
| `openslide.level[2].tile-width` | Tile width. | `256` |
| `openslide.level[2].tile-height` | Tile height. | `256` |
| `openslide.level[3].downsample` | Downsample factor at level 3. | `32.0047` |
| `openslide.level[3].width` | Level 3 width. | `2790` |
| `openslide.level[3].height` | Level 3 height. | `2663` |
| `openslide.level[3].tile-width` | Tile width. | `256` |
| `openslide.level[3].tile-height` | Tile height. | `256` |
| `openslide.mpp-x` | Microns per pixel (X axis). | `0.25` |
| `openslide.mpp-y` | Microns per pixel (Y axis). | `0.25` |
| `openslide.objective-power` | Objective magnification. | `40` |
| `openslide.quickhash-1` | SHA-1 hash computed by OpenSlide. | `9e3940...` |
| `openslide.vendor` | Scanner vendor. | `aperio` |
| `tiff.ImageDescription` | TIFF image description. | `Aperio Image Library...` |
| `tiff.ResolutionUnit` | TIFF resolution unit. | `inch` |
| `aperio.Title` | Optional slide title. Usually empty. | *(empty)* |

---

## Future Work

The current exploration focuses exclusively on understanding the pathology collections.

Future work includes:

- pathology batch comparison
- metadata completeness analysis
- patient identifier discovery
- linkage with CT imaging datasets
- linkage with pathology reports
- linkage with clinical information
- linkage with survival outcomes
- multimodal dataset construction
- feature extraction
- representation learning
- multimodal machine learning

---

## Project Status

Current stage:

- ✅ Initial pathology exploration
- ✅ Dataset inventory
- ✅ Metadata extraction
- ✅ Thumbnail generation
- ✅ Visual quality inspection
- ⏳ Identifier matching
- ⏳ Clinical integration
- ⏳ CT integration
- ⏳ Multimodal dataset construction

---

## Author

Developed by Lucas Piovani Ferreira, BsC

University of São Paulo (USP)

Institute of Mathematics and Computer Science (ICMC)

São Carlos, SP, Brazil

2026