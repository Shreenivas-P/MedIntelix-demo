from PIL import Image

from modules.image_reader import read_image


class UploadedImage:
    name = "report.png"
    size = 100

    def getvalue(self):
        return image_bytes()


def image_bytes():
    from io import BytesIO

    buffer = BytesIO()
    Image.new("RGB", (10, 10), "white").save(buffer, format="PNG")
    return buffer.getvalue()


def test_image_reader():
    image = read_image(UploadedImage())
    assert image.size == (10, 10)
