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
