# Latest-block ticker for a Raspberry Pi

Shows each newly final block on a small screen next to the board: height, the
first characters of the hash, the transaction count and the seconds since the
previous block. It runs against mainnet and reconnects by itself when the
WebSocket drops.

The example has two outputs behind one `Renderer` interface:

- `--display terminal` (default) — prints to the terminal, no hardware needed.
- `--display oled` — a 128x64 SSD1306 OLED on I2C.

## Terminal (no hardware)

```bash
pip install "janzeer-sdk[ws]"
JANZEER_WS_URL=wss://onion.janzeer.org python ticker.py --count 5
```

```
connecting to wss://onion.janzeer.org/rpc/ws
subscribed 6f1c…; 5 block(s)
block 1041  3a9f02c1de  txs 2  +12.4s
```

`--count 0` runs until Ctrl-C.

## OLED wiring

SSD1306, 128x64, I2C. Power the Pi with the display **disconnected**.

| OLED | Raspberry Pi |
| --- | --- |
| `VCC` | pin 1 (3V3) |
| `GND` | pin 6 (GND) |
| `SDA` | pin 3 (GPIO2 / SDA1) |
| `SCL` | pin 5 (GPIO3 / SCL1) |

Enable I2C (`sudo raspi-config` → Interface Options → I2C) and confirm the panel
answers on the bus:

```bash
sudo apt install -y i2c-tools
i2cdetect -y 1        # the panel's address, usually 3c
```

Install the example-only display dependencies and run:

```bash
pip install smbus2 luma.oled
python ticker.py --display oled --i2c-address 0x3c
```

`luma.oled` and `smbus2` are dependencies of this example only; the SDK does not
import them.

## Configuration

`JANZEER_NODE_URL` and `JANZEER_WS_URL` are read like in the other examples. The
ticker only needs the WebSocket; point `JANZEER_WS_URL` at the node's
`/rpc/ws` endpoint.

## Run it at boot (systemd)

`/etc/systemd/system/janzeer-ticker.service`, adjusted for your checkout and
Python:

```ini
[Unit]
Description=Janzeer latest-block ticker
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/janzeer-sdk-python/examples/pi_ticker
Environment=JANZEER_WS_URL=wss://onion.janzeer.org
ExecStart=/home/pi/janzeer-sdk-python/.venv/bin/python ticker.py --display oled --count 0
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now janzeer-ticker
journalctl -u janzeer-ticker -f
```
