# BLExplain

[![PyPI version](https://img.shields.io/pypi/v/blexplain)](https://pypi.org/project/blexplain/)
[![Python versions](https://img.shields.io/pypi/pyversions/blexplain)](https://pypi.org/project/blexplain/)
[![License](https://img.shields.io/badge/license-MIT-blue)](https://github.com/oswwwaldo/blexplain/blob/master/LICENSE)

**Human-readable explanations for Bluetooth Low Energy (BLE) data.**

`blexplain` takes the raw bytes a BLE device broadcasts and tells you what they say, one line per field. It currently explains flags and device names, and shows anything else as hex.

<!-- 
`blexplain` turns raw BLE advertising frames, manufacturer company IDs, and GATT UUIDs into clear, structured, human-readable explanations—built for debugging, telemetry, and protocol inspection. 
-->

> **Status:** Early release (`0.1.0`). Explains flags and names. More field types are planned.

## Who It's For

![A BLE payload split into two fields, which blexplain explains as "Flags: discoverable, BLE only" and "Name: VOL-A"](https://raw.githubusercontent.com/oswwwaldo/blexplain/master/docs/payload-diagram.jpg)

BLE devices constantly broadcast small packets that anyone nearby can pick up. `blexplain` is for people who are learning BLE and want to see, in plain English, what a device is revealing. It is meant to be a small library for projects that need a quick way to read incoming packet information and standardize how that information is returned to the terminal.

This is just a project I'm doing for fun and for my own internal work. For production parsing, I'd recommend [`bluetooth-data-tools`](https://pypi.org/project/bluetooth-data-tools/) instead.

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

## What It Does

- **Field splitting:** Reads the length-type-value (LTV) structure of an advertising payload.
- **Flags and names:** Explains flags and complete device names.
- **Safe with bad data:** Shows unknown types as hex and says when a payload was cut off.
- **Zero dependencies:** Pure Python, with nothing else to install.

## Planned

- **More field types:** Short names, TX power, service UUIDs and service data.
- **Company ID lookups:** Turn 16-bit manufacturer IDs into company names.
- **Service and characteristic names:** Turn 16-bit and 128-bit GATT UUIDs into readable names.

## Quick Example

```python
from blexplain import explain

payload = bytes.fromhex("0201060609564f4c2d41")
print(explain(payload))
```

```text
Flags: discoverable, BLE only
Name: VOL-A
```

Or from the terminal:

```bash
blexplain 0201060609564f4c2d41
```

## Development

Clone the repository and set up your local environment with `uv`:

```bash
git clone https://github.com/oswwwaldo/blexplain.git
cd blexplain
uv sync
```

Run tests:

```bash
uv run pytest
```

## Author

Made by [Oswaldo De Los Santos](https://oswwwaldo.com).

Found a bug or have an idea? [Open an issue](https://github.com/oswwwaldo/blexplain/issues).

You can also reach me via email: `hi@oswwwaldo.com`

## License

Released under the MIT License. See the `LICENSE` file for the full text.
