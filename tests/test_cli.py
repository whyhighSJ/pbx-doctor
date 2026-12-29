import argparse

import pytest

from pbx_doctor.cli import _parse_host_port, _parse_port


def test_parse_port_accepts_valid_value():
    assert _parse_port("5061") == 5061


@pytest.mark.parametrize("value", ["0", "65536", "abc"])
def test_parse_port_rejects_invalid_value(value):
    with pytest.raises(argparse.ArgumentTypeError):
        _parse_port(value)


def test_parse_host_port_supports_hostname():
    assert _parse_host_port("stun.example.com:3478") == ("stun.example.com", 3478)


def test_parse_host_port_supports_bracketed_ipv6():
    assert _parse_host_port("[2001:db8::1]:3478") == ("2001:db8::1", 3478)
