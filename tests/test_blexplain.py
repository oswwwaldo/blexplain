from blexplain import split_fields


def test_splits_two_fields() -> None:
    payload: bytes = bytes.fromhex("0201060609564f4c2d41")
    fields: list[tuple[int, bytes]] = split_fields(payload)
    assert fields == [(0x01, b"\x06"), (0x09, b"VOL-A")]

from blexplain import explain_name


def test_explains_a_name() -> None:
    assert explain_name(b"VOL-A") == "Name: VOL-A"


def test_bad_text_does_not_crash() -> None:
    assert explain_name(b"\xff").startswith("Name: ")