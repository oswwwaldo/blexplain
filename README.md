# BLExplain

[![PyPI version](https://img.shields.io/pypi/v/blexplain)](https://pypi.org/project/blexplain/)
[![Python versions](https://img.shields.io/pypi/pyversions/blexplain)](https://pypi.org/project/blexplain/)
[![License](https://img.shields.io/badge/license-MIT-blue)](https://github.com/oswwwaldo/blexplain/blob/main/LICENSE)

**Human-readable explanations for Bluetooth Low Energy (BLE) data.**

`blexplain` turns raw BLE advertising frames, manufacturer company IDs, and GATT UUIDs into clear, structured, human-readable explanations—built for debugging, telemetry, and protocol inspection.

> **Status:** Early release (`0.0.1`). Core parsing and lookup APIs are actively in development.

---

## Who It's For

BLE devices constantly broadcast small packets that anyone nearby can pick up. `blexplain` is for people who are learning BLE and want to see, in plain English, what a device is revealing.

This is just a project I'm doing for fun and for my own internal work. For production parsing, I'd recommend [`bluetooth-data-tools`](https://pypi.org/project/bluetooth-data-tools/) instead.

---

## Installation

Requires Python 3.12 or newer.

Using [`uv`](https://astral.sh):

```bash
uv add blexplain
```

Or with `pip`:

```bash
pip install blexplain
```

---

## Planned Features

- **Advertising Data (AD) Breakdown:** Parse length-type-value (LTV) structures and decode standard AD types (Flags, Local Name, TX Power, Service Data, etc.).
- **Company ID Lookups:** Resolve 16-bit Bluetooth SIG Manufacturer Specific Data company identifiers to vendor names.
- **GATT Service & Characteristic Decoding:** Translate standard 16-bit and 128-bit UUIDs into human-readable names and descriptions.
- **Zero-Dependency Core:** Lightweight, pure-Python design that works cleanly alongside libraries like `bleak` or MicroPython packet captures.

---

## Quick Example (Target API)

```python
import blexplain

raw_ad = bytes.fromhex("0201060909424c452d4e6f6465")
report = blexplain.explain_ad(raw_ad)

print(report)
```

---

## Development

Clone the repository and set up your local environment with `uv`:

```bash
git clone https://github.com
cd blexplain
uv sync
```

Run tests:

```bash
uv run pytest
```

---

## License

Released under the MIT License. See the `LICENSE` file for the full text.