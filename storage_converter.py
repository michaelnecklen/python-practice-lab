def bytes_to_kib(byte_count):
    """Convert a byte count into kibibytes (KiB)."""

    # byte_count is the parameter. It receives an argument from the caller.
    # One kibibyte contains 1024 bytes.
    # return sends the converted value back to the caller.
    return byte_count / 1024
