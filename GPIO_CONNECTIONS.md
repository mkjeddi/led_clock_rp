# GPIO Connections for 4x 8x8 LED Matrix (MAX7219)

## Raspberry Pi SPI Hardware Connections

The MAX7219 LED matrix modules use SPI (Serial Peripheral Interface) for communication. Here are the pin connections:

### SPI Pinout (Raspberry Pi to MAX7219 Module)

| Signal | Raspberry Pi GPIO   | MAX7219 Pin      | Description       |
|--------|---------------------|------------------|-------------------|
| MOSI   | GPIO 10 (SPI0 MOSI) | DIN (Data In)    | Serial data input |
| CLK    | GPIO 11 (SPI0 CLK)  | CLK (Clock)      | Serial clock      |
| CS     | GPIO 8 (SPI0 CE0)   | CS (Chip Select) | Chip select       |
| GND    | GND                 | GND              | Ground            |
| VCC    | 5V                  | VCC              | Power supply      |

### Detailed GPIO Pin Reference (Raspberry Pi)

```
Physical Pin Layout (Top View):
  1  2
  3  4
  5  6
  7  8
  9 10
 11 12
 13 14
 15 16
 17 18
 19 20
 21 22
 23 24
 25 26
 27 28
 29 30
 31 32
 33 34
 35 36
 37 38
 39 40

Key Pins for SPI:
- Pin 19 (GPIO 10) = MOSI
- Pin 23 (GPIO 11) = CLK (SCLK)
- Pin 24 (GPIO 8)  = CS (CE0)
- Pin 25 (GND)     = Ground
- Pin 17 (3.3V) or Pin 2 (5V)  = Power
```

### Wiring Diagram

```
Raspberry Pi                    MAX7219 LED Matrix Module (x4 cascaded)
─────────────────              ────────────────────────────────────────

Pin 2  (5V)      ─────────────► VCC
Pin 25 (GND)     ─────────────► GND
Pin 19 (GPIO 10) ─────────────► DIN (Data In)
Pin 23 (GPIO 11) ─────────────► CLK (Clock)
Pin 24 (GPIO 8)  ─────────────► CS (Chip Select)

For cascaded modules:
Module 1 DIN ─┬─► (to Raspberry Pi GPIO 10)
Module 2 DIN ─┼─ Module 1 DOUT
Module 3 DIN ─┼─ Module 2 DOUT
Module 4 DIN ─┴─ Module 3 DOUT

All CLK pins connected together ─► Raspberry Pi GPIO 11
All CS pins connected together  ─► Raspberry Pi GPIO 8
All GND pins connected together ─► Raspberry Pi GND
All VCC pins connected together ─► Raspberry Pi 5V
```

## Cascade Connection Details

For cascaded operation (4 modules as 1 display):
1. **First module**: DIN connects to Raspberry Pi GPIO 10 (MOSI)
2. **Second module**: DIN connects to DOUT of first module
3. **Third module**: DIN connects to DOUT of second module
4. **Fourth module**: DIN connects to DOUT of third module
5. **Clock (CLK)**: All modules share GPIO 11
6. **Chip Select (CS)**: All modules share GPIO 8

## Enable SPI on Raspberry Pi

Before running the code, ensure SPI is enabled:

```bash
sudo raspi-config
# Navigate to: Interfacing Options → SPI → Yes
# Reboot required
```

Or using command line:
```bash
sudo sed -i 's/#dtparam=spi=on/dtparam=spi=on/' /boot/config.txt
sudo reboot
```

## Verify SPI Connection

```bash
# Check if SPI is enabled
ls -la /dev/spidev*

# Should show:
# /dev/spidev0.0
# /dev/spidev0.1
```

## Troubleshooting

- **No display output**: Check SPI is enabled and power supply (5V)
- **Partial display**: Verify all cascade connections are secure
- **Wrong orientation**: Adjust the `rotate` parameter in the code
- **Dim display**: Use a separate 5V power supply for the matrices

## Code Configuration

The Python code uses:
```python
serial = spi(port=0, device=0, gpio=noop())
device = max7219(serial, cascaded=4, block_orientation=0, rotate=0, invert=False)
```

- `port=0`: SPI port 0
- `device=0`: CE0 (Chip Enable 0) - GPIO 8
- `cascaded=4`: 4 modules in cascade
- `block_orientation=0`: Display orientation (0=normal, 1=90°, 2=180°, 3=270°)
