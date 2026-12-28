"""Explain Bluetooth Low Energy advertising data in plain English."""

import sys

FLAGS_TYPE: int = 1
NAME_TYPE: int = 9

__all__ = ["explain"]


def split_fields(payload: bytes) -> list[tuple[int, bytes]]:
    """Cut the payload into (type, data) pairs."""
    fields: list[tuple[int, bytes]] = []
    start: int = 0

    while start < len(payload):
        print("start is", start)
        length: int = payload[start]
        field_type: int = payload[start + 1]
        end: int = start + 1 + length
        data: bytes = payload[start + 2 : end]
        fields.append((field_type, data))
        start = end

    return fields


def explain_name(data: bytes) -> str:
    """Explain a device name field (type 0x09).

    data is only the name's bytes, as UTF-8 text. The length and
    type bytes have already been removed.

    >>> explain_name(b"VOL-A")
    'Name: VOL-A'
    """
    name: str = data.decode("utf-8", errors="replace")
    return f'Name: {name}'

def explain_flags(data: bytes) -> str:
    """Explain a flags field (type 0x01).
    
    b"\\x06" -> 'Flags: discoverable, BLE only
    """
    flags: int = data[0]
    parts: list[str] = []

    if flags & 2:
        parts.append("discoverable")
    if flags & 4:
        parts.append("BLE only")

    return f"Flags: {', '.join(parts)}"


def explain_field(field_type: int, data: bytes) -> str:
    """Explain one field, based on its type."""
    if field_type == 1:
        return explain_flags(data)
    if field_type == 9:
        return explain_name(data)
    return f"Unknown (type {field_type}): {data.hex(' ')}"

class Report:
    def __init__(self) -> None:
        pass

def explain_ad() -> Report:
    """Generate a full multi-line report explaining the advertisement"""
    raise NotImplementedError

def explain(payload: bytes) -> str:
    """Explain a BLE advertising payload in plain English."""
    lines: list[str] = []

    for field_type, data in split_fields(payload):
        lines.append(explain_field(field_type, data))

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