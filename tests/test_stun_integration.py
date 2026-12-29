"""Local-only integration test for the STUN request/response path."""

import ipaddress
import socket
import struct
import threading

from pbx_doctor.stun import MAGIC_COOKIE, discover_mapping


def _success_response(transaction_id: bytes) -> bytes:
    mapped_ip = ipaddress.ip_address("198.51.100.27").packed
    mapped_port = 52000
    mask = struct.pack("!I", MAGIC_COOKIE)
    encoded_ip = bytes(a ^ b for a, b in zip(mapped_ip, mask, strict=True))
    encoded_port = mapped_port ^ (MAGIC_COOKIE >> 16)
    value = b"\x00\x01" + struct.pack("!H", encoded_port) + encoded_ip
    attribute = struct.pack("!HH", 0x0020, len(value)) + value
    return struct.pack("!HHI12s", 0x0101, len(attribute), MAGIC_COOKIE, transaction_id) + attribute


def test_discover_mapping_against_local_mock_server():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
        server.bind(("127.0.0.1", 0))
        server_port = server.getsockname()[1]

        def serve_once():
            request, client = server.recvfrom(512)
            transaction_id = request[8:20]
            server.sendto(_success_response(transaction_id), client)

        worker = threading.Thread(target=serve_once, daemon=True)
        worker.start()
        mapping, local_address = discover_mapping("127.0.0.1", server_port, timeout=1.0)
        worker.join(timeout=1.0)

    assert mapping.address == "198.51.100.27"
    assert mapping.port == 52000
    assert local_address == "127.0.0.1"
