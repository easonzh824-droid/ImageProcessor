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


def save_image(image: Image.Image, path: str) -> None:
    image.save(path)
