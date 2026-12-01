from collections import Counter

def get_lines(filename):
    with open(filename, "r") as f:
        lines = f.read().splitlines()

    return lines

def solve_1(filename:str):
    lines = get_lines(filename)
    total = 1
    for n in Counter(lines).most_common(3):
        total *= int(n[0])
    return total


def solve_2(filename:str):
    lines = get_lines(filename)
    total = 1
    for n in Counter(lines).most_common()[:-3-1:-1]:
        total *= int(n[0])
    return total

if __name__ == "__main__":
    assert solve_1("test.txt") == 186276
    print(solve_1("input.txt"))

    assert solve_2("test.txt") == 193050
    print(solve_2("input.txt"))
