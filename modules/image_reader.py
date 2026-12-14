from io import BytesIO

from PIL import Image


def read_image(uploaded_file):
    try:
        image = Image.open(BytesIO(uploaded_file.getvalue()))
        image.load()
        if image.format.lower() not in {"jpeg", "png", "jpg"}:
            raise ValueError("Unsupported image format.")
        return image
    except Exception as exc:
        raise ValueError("The uploaded image could not be opened.") from exc
