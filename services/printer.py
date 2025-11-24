import os.path
from PIL import Image
import io
import base64

from helpers.pt710bt.pt710bt import PT710BT
from helpers.pt710bt.enums import AdvancedMode
from config import BLUETOOTH_ADDRESS, BLUETOOTH_CHANNEL

def get_printer_status() -> None | int:
    try:
        with PT710BT(BLUETOOTH_ADDRESS, BLUETOOTH_CHANNEL) as pt:
            return pt.get_printer_info()
    except Exception as e:
        print("Failed to get printer information.", e)
        return None

def print_qr_code(qr_code_b64_image: str):
    filename = save_qr_code_image(qr_code_b64_image)
    try:
        with PT710BT(BLUETOOTH_ADDRESS, BLUETOOTH_CHANNEL) as pt:
            pt.print_label(filename, AdvancedMode.NO_CHAIN_PRINT)
            if os.path.exists("images/current-qr-code.png"):
                os.remove("images/current-qr-code.png")
    except Exception as e:
        print("Printing Failed. Please Try Again.", e)
    finally:
        if os.path.exists("images/current-qr-code.png"):
            os.remove("images/current-qr-code.png")

    return qr_code_b64_image

def save_qr_code_image(qr_code_b64: str) -> str:
    os.makedirs("images", exist_ok=True)
    filename = os.path.join("images", f"current-qr-code.png")
    qr_code_image = Image.open(io.BytesIO(base64.b64decode(qr_code_b64)))
    qr_code_image.save(filename)
    return filename
