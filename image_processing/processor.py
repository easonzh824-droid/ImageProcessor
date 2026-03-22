from PIL import Image


def load_image(path: str) -> Image.Image:
    with Image.open(path) as img:
        return img.convert("RGBA")


def rotate_image(image: Image.Image, angle: float) -> Image.Image:
    return image.rotate(-angle, expand=True, resample=Image.Resampling.BICUBIC)


def scale_image(image: Image.Image, factor: float) -> Image.Image:
    if factor <= 0:
        raise ValueError("Scale factor must be greater than 0")

    width, height = image.size
    target_size = (max(1, int(width * factor)), max(1, int(height * factor)))
    return image.resize(target_size, resample=Image.Resampling.LANCZOS)


def crop_image(image: Image.Image, x: int, y: int, width: int, height: int) -> Image.Image:
    if width <= 0 or height <= 0:
        raise ValueError("Crop width and height must be greater than 0")
    if x < 0 or y < 0:
        raise ValueError("Crop x and y must be 0 or greater")

    image_width, image_height = image.size
    right = x + width
    bottom = y + height

    if right > image_width or bottom > image_height:
        raise ValueError(f"Crop area exceeds image bounds ({image_width}x{image_height})")

    return image.crop((x, y, right, bottom))


def save_image(image: Image.Image, path: str) -> None:
    image.save(path)
