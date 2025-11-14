import sys


def convert_int(number: str) -> int:
    """
    Convert string to int
    """
    return int(number)


def is_positive(n: int = 0) -> bool:
    """Return true to positive numbers"""
    if n > 0:
        return True
    else:
        return False


if __name__ == "__main__":
    number_converted = convert_int(sys.argv[1])
    print(f"{is_positive(number_converted)}")
