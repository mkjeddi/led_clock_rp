# LED Matrix Clock

A digital clock for a 32×8 LED display made of 4 cascaded 8×8 MAX7219 matrix
modules, driven over SPI from a Raspberry Pi. Shows the time as `HH:MM` with
a colon that blinks once per second.

Tested on a Raspberry Pi 5 running Ubuntu. See
[GPIO_CONNECTIONS.md](GPIO_CONNECTIONS.md) for the wiring.

## Requirements

- SPI enabled (`/dev/spidev0.0` must exist). On Ubuntu the setting lives in
  `/boot/firmware/config.txt` (`dtparam=spi=on`); on Raspberry Pi OS use
  `raspi-config` or `/boot/config.txt`.
- Python 3 with the venv module and development headers. The headers are
  needed because the `spidev` package compiles a C extension:

  ```bash
  sudo apt install python3-venv python3-dev
  ```

- Read/write access to `/dev/spidev0.0` (run as a user with permission on the
  device, or via `sudo`).

## Setup

Create a virtual environment in the project folder and install the
dependencies:

```bash
cd ~/Repos/led_clock_rp-main
python3 -m venv .venv
.venv/bin/pip install luma.led_matrix spidev
```

## Running

```bash
.venv/bin/python led_clock.py
```

Press `Ctrl+C` to stop; the display is cleared on exit.

If the display looks rotated, mirrored, or the modules appear in the wrong
order, adjust the `block_orientation` and `rotate` parameters where the
`max7219` device is created in `led_clock.py`.

## Running on boot (systemd)

To start the clock automatically at boot, create a systemd service.

1. Create `/etc/systemd/system/led-clock.service`:

   ```bash
   sudo tee /etc/systemd/system/led-clock.service > /dev/null <<'EOF'
   [Unit]
   Description=LED matrix clock
   After=multi-user.target

   [Service]
   Type=simple
   User=mehdi
   WorkingDirectory=/home/mehdi/Repos/led_clock_rp-main
   ExecStart=/home/mehdi/Repos/led_clock_rp-main/.venv/bin/python led_clock.py
   Restart=on-failure
   RestartSec=5

   [Install]
   WantedBy=multi-user.target
   EOF
   ```

   Adjust `User`, `WorkingDirectory`, and `ExecStart` if your username or
   project path differ.

2. Enable and start it:

   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable --now led-clock.service
   ```

3. Useful commands:

   ```bash
   systemctl status led-clock     # check it is running
   journalctl -u led-clock -f     # follow the logs
   sudo systemctl stop led-clock  # stop it
   sudo systemctl disable led-clock  # remove it from boot
   ```
