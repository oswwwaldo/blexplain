"""Explain Bluetooth Low Energy advertising data in plain English."""

import sys
from typing import NamedTuple


class Field(NamedTuple):
    """One field from a BLE ad payload: its type and its data."""

    field_type: int
    data: bytes

FLAGS_TYPE: int = 1
NAME_TYPE: int = 9

__all__ = ["explain"]


def split_fields(payload: bytes) -> list[Field]:
    """Cut the payload into (type, data) pairs.

    Each field is laid out as [length][type][data]. The length counts the
    type byte and the data, but not itself. Stops at the first field that
    is cut off, so every pair returned is complete.
    """
    fields: list[Field] = []
    start: int = 0

    while start < len(payload):
        length: int = payload[start]
        end: int = start + 1 + length

        # A length of 0 means the rest is padding.
        # An end past the payload means this field was cut off.
        if length == 0 or end > len(payload):
            break

        field_type: int = payload[start + 1]
        data: bytes = payload[start + 2 : end]
        fields.append(Field(field_type, data))
        start = end

    return fields

def explain_name(data: bytes) -> str:
    """Explain a device name field (type 0x09).

    data is only the name's bytes, as UTF-8 text. The length and
    type bytes have already been removed.

    >>> explain_name(b"VOL-A")
    'Name: VOL-A'
    """
    # Devices can send invalid text, so replace bad bytes instead of crashing.
    name: str = data.decode("utf-8", errors="replace")
    return f"Name: {name}"

def explain_flags(data: bytes) -> str:
    r"""b"\x06" -> 'Flags: discoverable, BLE only'"""
    if not data:
        return "Flags: none"

    flags: int = data[0]
    parts: list[str] = []

    if flags & 1:
        parts.append("discoverable for a short time")
    if flags & 1:
        parts.append("discoverable for a short time")
    if flags & 2:
        parts.append("discoverable")
    if flags & 4:
        parts.append("BLE only")

    return f"Flags: {', '.join(parts) or 'none'}"
    return f"Flags: {', '.join(parts) or 'none'}"


def explain_field(field_type: int, data: bytes) -> str:
    """Explain one field, based on its type."""
    if field_type == FLAGS_TYPE:
        return explain_flags(data)
    if field_type == NAME_TYPE:
        return explain_name(data)
    return f"Unknown (type {field_type}): {data.hex(' ') or 'no data'}"

class Report:
    def __init__(self) -> None:
        pass

def explain_ad() -> Report:
    """Generate a full multi-line report explaining the advertisement"""
    raise NotImplementedError

def explain(payload: bytes) -> str:
    """Explain a BLE advertising payload in plain English.

    Returns one line per field. If the payload is cut off, the last line
    says how much is missing.

    >>> print(explain(bytes.fromhex("0201060609564f4c2d41")))
    Flags: discoverable, BLE only
    Name: VOL-A
    """
    lines: list[str] = []
    bytes_read: int = 0

    for field_type, data in split_fields(payload):
        lines.append(explain_field(field_type, data))
        bytes_read += 2 + len(data)  # the length byte, the type byte, the data

    leftover: bytes = payload[bytes_read:]
    if leftover and leftover[0] != 0:
        lines.append(f"Cut off: expected {leftover[0]} bytes, got {len(leftover) - 1}")

    if not lines:
        return "Empty payload"

    return "\n".join(lines)


def main() -> None:
    """Run from the terminal: blexplain 0201060609564f4c2d41"""
    if len(sys.argv) != 2:
        sys.exit("Usage: blexplain HEX")

    try:
        payload: bytes = bytes.fromhex(sys.argv[1])
    except ValueError:
        sys.exit("That isn't valid hex. Example: blexplain 0201060609564f4c2d41")

    print(explain(payload))