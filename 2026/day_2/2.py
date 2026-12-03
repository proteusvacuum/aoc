from collections import Counter

def get_lines(filename):
    with open(filename, "r") as f:
        lines = f.read().splitlines()

    return lines

def solve_1(program:str) -> int:
    path = "roygbv"
    current_index =  0

    for move in program:
        # which index are we going to
        move_value = path.index(move)
        # go to the next instance
        distance = move_value - (current_index % len(path))
        if distance <= 0:
            distance += len(path)
        current_index += distance

    return current_index


def solve_2(program:str) -> int:
    counts = Counter(program)
    # always prioritize current colour, or go to the previous one
    rearranged = ""
    for item in "rvbgyo":
        rearranged += item * counts[item]

    # could also have just sorted by the index in "rvbgyo"
    # solve_1(sorted(program, lamdba x: "rvbgyo".index(x)))
    return solve_1(rearranged)



program = get_lines("input.txt")[0]

assert solve_1("roygbv") == 11
assert solve_1("vbgyor") == 30
assert solve_1("vvvvvv") == 35

solve_1(program)

assert solve_2("vrvbvg") == 33
assert solve_2("groovyyoyo") == 55
assert solve_2("roygbvroygbvroygbv") == 103
solve_2(program)
