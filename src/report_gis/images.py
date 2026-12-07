"""Image validation and EXIF auto-orientation helpers."""

from __future__ import annotations

import hashlib
import tempfile
from pathlib import Path
from typing import Callable

try:
    from PIL import Image, ImageOps
except ImportError:
    Image = None
    ImageOps = None

from .constants import EXIF_ORIENTATION_TAG, SUPPORTED_IMAGE_EXTENSIONS

LogFn = Callable[[str], None]


class ImageProcessor:
    """Prepare images for insertion in templates."""

    def __init__(self) -> None:
        self._cache: dict[str, str] = {}
        self._pil_unavailable_warned = False

    def validate_image_path(self, image_path: str | Path) -> tuple[bool, str]:
        """Validate existence and supported extension."""
        path_obj = Path(str(image_path))
        if not path_obj.exists():
            return False, f"Attachment does not exist: {path_obj}"
        if not path_obj.is_file():
            return False, f"Attachment is not a file: {path_obj}"
        if path_obj.suffix.lower() not in SUPPORTED_IMAGE_EXTENSIONS:
            return False, f"Attachment is not a supported image: {path_obj}"
        return True, ""

    def get_upright_image_path(self, image_path: Path, log: LogFn) -> Path:
        """Return a corrected image path when EXIF orientation indicates rotation."""
        if Image is None or ImageOps is None:
            if not self._pil_unavailable_warned:
                log("Pillow not available: image auto-orientation disabled.")
                self._pil_unavailable_warned = True
            return image_path

        try:
            resolved_path = image_path.resolve()
            cache_key = str(resolved_path)
            cached_path = self._cache.get(cache_key)
            if cached_path and Path(cached_path).is_file():
                return Path(cached_path)

            with Image.open(resolved_path) as image_obj:
                exif = image_obj.getexif()
                orientation = exif.get(EXIF_ORIENTATION_TAG, 1) if exif else 1

                if orientation not in {2, 3, 4, 5, 6, 7, 8}:
                    return resolved_path

                corrected = ImageOps.exif_transpose(image_obj)
                suffix = resolved_path.suffix if resolved_path.suffix else ".jpg"
                hash_part = hashlib.md5(cache_key.encode("utf-8")).hexdigest()[:12]
                temp_name = f"upright_{resolved_path.stem}_{hash_part}{suffix}"
                temp_path = Path(tempfile.gettempdir()) / temp_name

                save_kwargs: dict[str, object] = {}
                if suffix.lower() in {".jpg", ".jpeg"}:
                    save_kwargs["quality"] = 95

                corrected.save(temp_path, **save_kwargs)
                self._cache[cache_key] = str(temp_path)
                return temp_path

        except Exception as exc:
            log(f"Image auto-orientation failed for {image_path}: {exc}")
            return image_path
