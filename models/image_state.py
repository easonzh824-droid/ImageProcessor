from dataclasses import dataclass
from pathlib import Path

from PIL.Image import Image


@dataclass
class ImageState:
    """Tracks the current image and its source path."""

    image: Image | None = None
    source_path: Path | None = None
