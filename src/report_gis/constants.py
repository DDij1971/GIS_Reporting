"""Shared constants for reporting modules."""

from __future__ import annotations

import re

OUTPUT_FILE_PATTERN = re.compile(r"\{([^{}]+)\}")
WINDOWS_INVALID_FILENAME_CHARS = set('<>:"/\\|?*')
DEFAULT_IMAGE_WIDTH_MM = 70
EXIF_ORIENTATION_TAG = 274
SUPPORTED_IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".bmp",
    ".tif",
    ".tiff",
}
