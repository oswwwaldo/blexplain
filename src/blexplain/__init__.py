def main() -> None:
    print("Hello from blexplain!")
    print("This package is still in active development")
    print("Please stand by.")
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
