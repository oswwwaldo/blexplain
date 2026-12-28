from blexplain import explain, explain_field, explain_name, split_fields


def test_splits_two_fields() -> None:
    payload: bytes = bytes.fromhex("0201060609564f4c2d41")
    fields: list[tuple[int, bytes]] = split_fields(payload)
    assert fields == [(0x01, b"\x06"), (0x09, b"VOL-A")]

def test_explains_a_name() -> None:
    assert explain_name(b"VOL-A") == "Name: VOL-A"

def test_bad_text_does_not_crash() -> None:
    assert explain_name(b"\xff").startswith("Name: ")

def test_explains_a_name_field() -> None:
    assert explain_field(9, b"VOL-A") == "Name: VOL-A"

def test_unknown_type_shows_hex() -> None:
    assert explain_field(22, b"\x0a\x18") == "Unknown (type 22): 0a 18"

def test_explains_a_full_payload() -> None:
    payload: bytes = bytes.fromhex("0201060609564f4c2d41")
    assert explain(payload) == "Flags: discoverable, BLE only\nName: VOL-A"