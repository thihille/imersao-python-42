import sys


if __name__ == "__main__":
    argument = sys.argv[1]
    print(f"São maíusculas? {str.isupper(argument)}")
    print(f"É numérico? {str.isnumeric(argument)}")
    print(f"É ascii? {str.isascii(argument)}")
    print(f"É alfanumérico? {str.isalnum(argument)}")
