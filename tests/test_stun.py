import struct

import pytest

from pbx_doctor.stun import (
    MAGIC_COOKIE,
    StunError,
    make_binding_request,
    parse_binding_response,
)


def _xor_ipv4_response(
    transaction_id: bytes, address: str = "203.0.113.9", port: int = 45678
) -> bytes:
    import ipaddress

    encoded_port = port ^ (MAGIC_COOKIE >> 16)
    address_bytes = ipaddress.ip_address(address).packed
    mask = struct.pack("!I", MAGIC_COOKIE)
    encoded_address = bytes(a ^ b for a, b in zip(address_bytes, mask, strict=True))
    value = b"\x00\x01" + struct.pack("!H", encoded_port) + encoded_address
    attribute = struct.pack("!HH", 0x0020, len(value)) + value
    header = struct.pack("!HHI12s", 0x0101, len(attribute), MAGIC_COOKIE, transaction_id)
    return header + attribute


def _xor_ipv6_response(transaction_id: bytes) -> bytes:
    import ipaddress

    address_bytes = ipaddress.ip_address("2001:db8::42").packed
    mask = struct.pack("!I", MAGIC_COOKIE) + transaction_id
    encoded_address = bytes(a ^ b for a, b in zip(address_bytes, mask, strict=True))
    mapped_port = 34789
    encoded_port = mapped_port ^ (MAGIC_COOKIE >> 16)
    value = b"\x00\x02" + struct.pack("!H", encoded_port) + encoded_address
    attribute = struct.pack("!HH", 0x0020, len(value)) + value
    return struct.pack("!HHI12s", 0x0101, len(attribute), MAGIC_COOKIE, transaction_id) + attribute


def test_make_binding_request_has_valid_header():
    request, transaction_id = make_binding_request(b"abcdefghijkl")
    assert len(request) == 20
    assert len(transaction_id) == 12
    assert struct.unpack("!HHI", request[:8]) == (0x0001, 0, MAGIC_COOKIE)


def test_parse_xor_mapped_ipv4_response():
    transaction_id = b"abcdefghijkl"
    response = _xor_ipv4_response(transaction_id)
    result = parse_binding_response(response, transaction_id)
    assert result.address == "203.0.113.9"
    assert result.port == 45678
    assert result.attribute == "XOR-MAPPED-ADDRESS"


def test_parse_xor_mapped_ipv6_response():
    transaction_id = b"abcdefghijkl"
    result = parse_binding_response(_xor_ipv6_response(transaction_id), transaction_id)
    assert result.address == "2001:db8::42"
    assert result.port == 34789
    assert result.attribute == "XOR-MAPPED-ADDRESS"


def test_parse_rejects_wrong_transaction_id():
    response = _xor_ipv4_response(b"abcdefghijkl")
    with pytest.raises(StunError, match="transaction ID"):
        parse_binding_response(response, b"mnopqrstuvwx")


def test_parse_rejects_truncated_header():
    with pytest.raises(StunError, match="shorter"):
        parse_binding_response(b"short", b"abcdefghijkl")


def test_parse_rejects_unexpected_message_type():
    response = bytearray(_xor_ipv4_response(b"abcdefghijkl"))
    response[1] = 0x02
    with pytest.raises(StunError, match="message type"):
        parse_binding_response(bytes(response), b"abcdefghijkl")
