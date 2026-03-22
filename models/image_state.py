from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from PIL.Image import Image


@dataclass
class ImageState:
    """Tracks the current image and its source path."""

    image: Optional[Image] = None
    source_path: Optional[Path] = None
