import random


def encode(value):
    high = value >> 8
    low = value & 0xFF
    return (high, low)


def decode(high, low):
    value = (high << 8) | low
    return value


for _ in range(10):
    original = random.randint(0, 4095)
    high, low = encode(original)
    decoded = decode(high, low)
    assert decoded == original, f"Mismatch: {original} != {decoded}"
    print(f"Original: {original} → High: {high}, Low: {low} → Decoded: {decoded} ✓")