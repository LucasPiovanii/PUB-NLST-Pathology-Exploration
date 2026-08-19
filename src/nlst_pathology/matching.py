"""
Utilities for matching pathology slides with other NLST datasets.

This module provides helper functions for identifying possible
relationships between pathology slides and other modalities,
such as CT scans and clinical data.

Initially, only generic identifier extraction is implemented.
More advanced matching strategies will be added as the project evolves.
"""

from __future__ import annotations

import re

import pandas as pd