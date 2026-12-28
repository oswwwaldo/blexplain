from blexplain import explain, explain_field, explain_flags, explain_name, split_fields


def test_splits_two_fields() -> None:
    payload: bytes = bytes.fromhex("0201060609564f4c2d41")
    fields: list[tuple[int, bytes]] = split_fields(payload)
    assert fields == [(0x01, b"\x06"), (0x09, b"VOL-A")]

def test_explains_a_name() -> None:
    assert explain_name(b"VOL-A") == "Name: VOL-A"

def test_bad_text_does_not_crash() -> None:
    assert explain_name(b"\xff").startswith("Name: ")

def test_explains_flags() -> None:
    assert explain_flags(b"\x06") == "Flags: discoverable, BLE only"

def test_no_flags_set() -> None:
    assert explain_flags(b"\x00") == "Flags: none"

def test_flags_field_without_data() -> None:
    assert explain(bytes.fromhex("0101")) == "Flags: none"

def test_unknown_type_shows_hex() -> None:
    assert explain_field(22, b"\x0a\x18") == "Unknown (type 22): 0a 18"

def test_explains_a_full_payload() -> None:
    payload: bytes = bytes.fromhex("0201060609564f4c2d41")
    assert explain(payload) == "Flags: discoverable, BLE only\nName: VOL-A"

def test_keeps_reading_after_an_unknown_field() -> None:
    payload: bytes = bytes.fromhex("02010603160a180609564f4c2d41")
    assert explain(payload) == (
        "Flags: discoverable, BLE only\nUnknown (type 22): 0a 18\nName: VOL-A"
    )

def test_cut_off_in_the_data() -> None:
    assert explain(bytes.fromhex("0609564f")) == "Cut off: expected 6 bytes, got 3"

def test_cut_off_after_the_length() -> None:
    payload: bytes = bytes.fromhex("02010606")
    assert explain(payload) == (
        "Flags: discoverable, BLE only\nCut off: expected 6 bytes, got 0"
    )

def test_empty_payload() -> None:
    assert explain(b"") == "Empty payload"

def test_ignores_zero_padding() -> None:
    assert explain(bytes.fromhex("020106000000")) == "Flags: discoverable, BLE only"