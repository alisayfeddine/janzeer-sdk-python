"""SSD1306 128x64 over I2C. The only file here that imports a display library.

Wiring is in the README: VCC to pin 1 (3V3), GND to pin 6, SDA to pin 3 (GPIO2), SCL to pin 5 (GPIO3),
address 0x3C. ``luma.oled`` and ``smbus2`` are dependencies of this example only.
"""

from __future__ import annotations

from luma.core.interface.serial import i2c  # type: ignore[import-untyped]
from luma.core.render import canvas  # type: ignore[import-untyped]
from luma.oled.device import ssd1306  # type: ignore[import-untyped]


class Ssd1306Renderer:
    """Draws the same five lines on the panel that the terminal prints."""

    def __init__(self, port: int = 1, address: int = 0x3C) -> None:
        self._device = ssd1306(i2c(port=port, address=address))

    def show(self, height: int, hash_prefix: str, txs: int, since: float | None) -> None:
        gap = "+-" if since is None else f"+{since:.1f}s"
        lines = ["JANZEER", f"#{height}", hash_prefix, f"txs {txs}", gap]
        with canvas(self._device) as draw:
            for i, line in enumerate(lines):
                draw.text((0, i * 12), line, fill="white")

    def show_state(self, text: str) -> None:
        with canvas(self._device) as draw:
            draw.text((0, 0), text[:16], fill="white")

    def close(self) -> None:
        self._device.cleanup()
