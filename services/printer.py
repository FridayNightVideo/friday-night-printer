import os.path
from PIL import Image
import io
import base64

from helpers.pt710bt.pt710bt import PT710BT
from helpers.pt710bt.enums import AdvancedMode
from config import BLUETOOTH_ADDRESS, BLUETOOTH_CHANNEL

# getting printer status information
def get_printer_status() -> None | int:
    try:
        # connecting to PT710BT-Brother Printer via Bluetooth
        with PT710BT(BLUETOOTH_ADDRESS, BLUETOOTH_CHANNEL) as pt:
            return pt.get_printer_info() # returning printer status information
    except Exception as e:
        print("Failed to get printer information.", e)
        return None

# method to print qr-code given base64 string qr-code image
def print_qr_code(qr_code_b64_image: str):
    filename = save_qr_code_image(qr_code_b64_image) # filename of png file that was created by converting the base64 string qr-code image to a Pillow image
    try:
        # connecting to PT710BT-Brother Printer via Bluetooth
        with PT710BT(BLUETOOTH_ADDRESS, BLUETOOTH_CHANNEL) as pt:
            pt.print_label(filename, AdvancedMode.NO_CHAIN_PRINT) # printing label on printer
            # checking if the png file still exists
            if os.path.exists("images/current-qr-code.png"):
                os.remove("images/current-qr-code.png") # deleting png file, as microservice should not store all the printed qr-codes
    except Exception as e:
        print("Printing Failed. Please Try Again.", e)
    # deleting png file, even if error occurs while printing
    finally:
        if os.path.exists("images/current-qr-code.png"):
            os.remove("images/current-qr-code.png")

    return qr_code_b64_image # returning base64 string qr-code image

# method to convert base64 string qr-code image to a png file that is saved
def save_qr_code_image(qr_code_b64: str) -> str:
    os.makedirs("images", exist_ok=True) # creating a new directory for the image file to be stored in
    filename = os.path.join("images", f"current-qr-code.png") # creating a filename for the image
    qr_code_image = Image.open(io.BytesIO(base64.b64decode(qr_code_b64))) # converting the base64 string qr-code image to a Pillow image
    qr_code_image.save(filename) # saving the image to a png file
    return filename # returning the filename
