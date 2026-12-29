"""A small RFC 5389 Binding Request client (standard library only).

This module discovers the public address/port mapping for one UDP socket. It does
not prove that arbitrary SIP/RTP ports are forwarded or reachable from the Internet.
"""

from __future__ import annotations

import ipaddress
import secrets
import socket
import struct
from dataclasses import dataclass

MAGIC_COOKIE = 0x2112A442
BINDING_REQUEST = 0x0001
BINDING_SUCCESS_RESPONSE = 0x0101
ATTR_MAPPED_ADDRESS = 0x0001
ATTR_XOR_MAPPED_ADDRESS = 0x0020
HEADER_SIZE = 20


class StunError(ValueError):
    """Raised when a STUN response is malformed or does not match the request."""


@dataclass(frozen=True, slots=True)
class StunMapping:
    address: str
    port: int
    attribute: str


def make_binding_request(transaction_id: bytes | None = None) -> tuple[bytes, bytes]:
    """Return a STUN Binding Request and its 96-bit transaction ID."""
    transaction_id = transaction_id or secrets.token_bytes(12)
    if len(transaction_id) != 12:
        raise ValueError("STUN transaction ID must be exactly 12 bytes")
    message = struct.pack("!HHI12s", BINDING_REQUEST, 0, MAGIC_COOKIE, transaction_id)
    return message, transaction_id


def parse_binding_response(data: bytes, expected_transaction_id: bytes) -> StunMapping:
    """Validate a STUN success response and extract its mapped endpoint."""
    if len(expected_transaction_id) != 12:
        raise ValueError("Expected transaction ID must be exactly 12 bytes")
    if len(data) < HEADER_SIZE:
        raise StunError("Response is shorter than the STUN header")

    message_type, message_length, cookie = struct.unpack("!HHI", data[:8])
    transaction_id = data[8:20]
    if message_type != BINDING_SUCCESS_RESPONSE:
        raise StunError(f"Unexpected STUN message type: 0x{message_type:04x}")
    if cookie != MAGIC_COOKIE:
        raise StunError("Response has an invalid STUN magic cookie")
    if transaction_id != expected_transaction_id:
        raise StunError("Response transaction ID does not match the request")
    if message_length % 4 != 0 or HEADER_SIZE + message_length > len(data):
        raise StunError("Response contains an invalid attribute length")

    attributes = data[HEADER_SIZE : HEADER_SIZE + message_length]
    offset = 0
    mapped: StunMapping | None = None
    while offset + 4 <= len(attributes):
        attr_type, attr_length = struct.unpack("!HH", attributes[offset : offset + 4])
        offset += 4
        if offset + attr_length > len(attributes):
            raise StunError("STUN attribute exceeds the response length")
        value = attributes[offset : offset + attr_length]
        padded_length = (attr_length + 3) & ~3
        if offset + padded_length > len(attributes):
            raise StunError("STUN attribute padding exceeds the response length")

        if attr_type in (ATTR_XOR_MAPPED_ADDRESS, ATTR_MAPPED_ADDRESS):
            candidate = _parse_address_attribute(
                value,
                xor=(attr_type == ATTR_XOR_MAPPED_ADDRESS),
                transaction_id=transaction_id,
            )
            if attr_type == ATTR_XOR_MAPPED_ADDRESS:
                return candidate
            mapped = candidate
        offset += padded_length

    if mapped is not None:
        return mapped
    raise StunError("Response did not include MAPPED-ADDRESS or XOR-MAPPED-ADDRESS")


def _parse_address_attribute(
    value: bytes, *, xor: bool, transaction_id: bytes
) -> StunMapping:
    if len(value) < 4:
        raise StunError("Mapped address attribute is too short")
    reserved, family, port = struct.unpack("!BBH", value[:4])
    if reserved != 0:
        raise StunError("Mapped address attribute has a non-zero reserved byte")
    if family == 0x01:
        address_length = 4
        if len(value) != 8:
            raise StunError("IPv4 mapped address attribute has an invalid length")
        address_bytes = value[4:8]
        if xor:
            port ^= MAGIC_COOKIE >> 16
            mask = struct.pack("!I", MAGIC_COOKIE)
            address_bytes = bytes(a ^ b for a, b in zip(address_bytes, mask, strict=True))
    elif family == 0x02:
        address_length = 16
        if len(value) != 20:
            raise StunError("IPv6 mapped address attribute has an invalid length")
        address_bytes = value[4:20]
        if xor:
            port ^= MAGIC_COOKIE >> 16
            mask = struct.pack("!I", MAGIC_COOKIE) + transaction_id
            address_bytes = bytes(a ^ b for a, b in zip(address_bytes, mask, strict=True))
    else:
        raise StunError(f"Unsupported STUN address family: {family}")

    if len(address_bytes) != address_length:
        raise StunError("Mapped address has an invalid byte length")
    if not 1 <= port <= 65535:
        raise StunError("Mapped port is outside the valid range")
    try:
        address = str(ipaddress.ip_address(address_bytes))
    except ValueError as exc:
        raise StunError("Mapped address is invalid") from exc
    return StunMapping(
        address=address,
        port=port,
        attribute="XOR-MAPPED-ADDRESS" if xor else "MAPPED-ADDRESS",
    )


def discover_mapping(
    server: str, port: int = 19302, timeout: float = 3.0
) -> tuple[StunMapping, str]:
    """Query a STUN server and return (public mapping, local socket address)."""
    if not 1 <= port <= 65535:
        raise ValueError("STUN port must be between 1 and 65535")
    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero")

    addresses = socket.getaddrinfo(server, port, type=socket.SOCK_DGRAM)
    last_error: OSError | StunError | None = None
    for family, socktype, proto, _canonname, sockaddr in addresses:
        try:
            with socket.socket(family, socktype, proto) as sock:
                sock.settimeout(timeout)
                request, transaction_id = make_binding_request()
                # Connecting a UDP socket selects the outbound interface without
                # performing a TCP handshake; it also lets getsockname() report
                # the actual local interface address instead of 0.0.0.0.
                sock.connect(sockaddr)
                sock.send(request)
                response = sock.recv(2048)
                mapping = parse_binding_response(response, transaction_id)
                local_address = str(sock.getsockname()[0])
                return mapping, local_address
        except (OSError, StunError) as exc:
            last_error = exc
    if last_error is not None:
        raise last_error
    raise OSError(f"No usable address found for STUN server {server}")
