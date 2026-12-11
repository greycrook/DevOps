def pack_message(text: str) -> bytes:
    data = text.encode("utf-8")
    if len(data) > 65535:
        raise ValueError
    return len(data).to_bytes(2, "big") + data


def unpack_message(packet: bytes) -> str:
    if len(packet) < 2:
        raise ValueError
    length = int.from_bytes(packet[:2], "big")
    data = packet[2:]
    if len(data) != length:
        raise ValueError
    return data.decode("utf-8")
