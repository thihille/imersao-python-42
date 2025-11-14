import sys


def shrink(val_1: str = "") -> str:
    """
    return the frist eight charecters
    """
    return val_1[:8]


def enlarge(val_2: str = "") -> str:
    """
    return the frist eight charecters adding Z at the end
    """
    return val_2.__add__("ZZZZZZZZ")[:8]


if __name__ == "__main__":
    arguments = sys.argv
    if len(arguments) == 1:
        print("None")
    else:
        arguments = arguments[1:]
        for arg in arguments:
            if int(str.__len__(arg)) > 8:
                print(f"{shrink(arg)}")
            else:
                if int(str.__len__(arg)) < 8:
                    print(f"{enlarge(arg)}")
                else:
                    print(arg)
