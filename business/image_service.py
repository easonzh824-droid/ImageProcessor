from pathlib import Path

from PIL import Image

from image_processing.processor import (
    crop_image,
    load_image,
    rotate_image,
    save_image,
    scale_image,
)
from models.image_state import ImageState


class ImageService:
    def __init__(self) -> None:
        self.state = ImageState()

    def load(self, path: str) -> Image.Image:
        image = load_image(path)
        self.state.image = image
        self.state.source_path = Path(path)
        return image

    def rotate(self, angle: float) -> Image.Image:
        image = self._require_image()
        updated = rotate_image(image, angle)
        self.state.image = updated
        return updated

    def scale(self, factor: float) -> Image.Image:
        image = self._require_image()
        updated = scale_image(image, factor)
        self.state.image = updated
        return updated

    def crop(self, x: int, y: int, width: int, height: int) -> Image.Image:
        image = self._require_image()
        updated = crop_image(image, x, y, width, height)
        self.state.image = updated
        return updated

    def save(self, path: str) -> None:
        image = self._require_image()
        save_image(image, path)

    def _require_image(self) -> Image.Image:
        if self.state.image is None:
            raise ValueError("Please load an image first")
        return self.state.image
