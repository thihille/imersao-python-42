import sys


def square_even_numbers(numbers: list[int]) -> list[int]:
    """
    return a square list with only even numbers
    """
    return [n**2 for n in numbers if n % 2 == 0 ]


if __name__ == "__main__":
    list_filter: list[int] = []
    even_list = [x for x in str.split(sys.argv[1], " ")]
    for y in even_list:
        if y.isnumeric():
            list_filter.append(int(y))
    print(f"Squared evens: {square_even_numbers(list_filter)}")
