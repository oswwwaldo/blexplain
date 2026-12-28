def main() -> None:
    print("Hello from blexplain!")
    print("This package is still in active development")
    print("Please stand by.")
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

def explain_field(field_type: int, data: bytes) -> str:
    """Explain one field, based on its type."""
    if field_type == 9:
        return explain_name(data)
    return f"Unknown (type {field_type}): {data.hex(' ')}"

def explain(payload: bytes) -> str:
    """Explain a BLE advertising payload in plain English."""
    lines: list[str] = []

    for field_type, data in split_fields(payload):
        lines.append(explain_field(field_type, data))

    return "\n".join(lines)
