import sys


def downcase_it(words: str = "") -> str:
    """
    convert argument into string in lowercase
    """
    if words != "":
        words_lower = str(words.lower())
    return words_lower


if __name__ == "__main__":
    arguments = sys.argv
    if len(arguments) > 1:
        arguments = arguments[1:]
        for arg in arguments:
            print(f"{downcase_it(str(arg))}")
    else:
        print(None)
