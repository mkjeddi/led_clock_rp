import datetime
import time
from luma.led_matrix.device import max7219
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas
from PIL import ImageDraw, ImageFont

# --- Configuration ---
# You have 4 cascaded 8x8 matrices
NUM_CASCADED = 4

# Font configuration (optional)
# Using the default simple font - best for LED matrices
font = ImageFont.load_default()

# SPI Configuration (using default pins for Pi SPI0)
serial = spi(port=0, device=0, gpio=noop())

# Initialize the 32x8 matrix display device (4 * 8x8)
# Total resolution: 32x8 pixels (width x height)
device = max7219(serial, cascaded=NUM_CASCADED, block_orientation=-90, rotate=0, invert=False)
# ---------------------

def run_clock():
    print("LED Clock running. Press Ctrl+C to exit.")
    try:
        while True:
            # Get the current time
            now = datetime.datetime.now()
            time_str = now.strftime("%H:%M")  # e.g., "14:35"

            # Use canvas to draw on the device
            with canvas(device) as draw:
                # Draw the time string with the selected font, shifted up by 2 pixels
                draw.text((2, -2), time_str, fill="white", font=font)
                # Blink the colon: on even seconds it stays, on odd seconds
                # black out its pixels so the digits never move
                if now.second % 2:
                    colon_x = 2 + draw.textlength(now.strftime("%H"), font=font)
                    colon_w = draw.textlength(":", font=font)
                    # rectangle() includes both end coordinates, hence the -1
                    draw.rectangle((colon_x, 0, colon_x + colon_w - 1, 7), fill="black")
            
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("Exiting clock program.")
        # Clear the display on exit
        device.clear()

if __name__ == "__main__":
    run_clock()