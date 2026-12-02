
# . r o y g b v
# r 6 1 2 3 4 5
# o 5 6 1 2 3 4
# y 4 5 6 1 2 3
# g 3 4 5 6 1 2
# b 2 3 4 5 6 1
# v 1 2 3 4 5 6
distances = [
    [6, 1, 2, 3, 4, 5],
    [5, 6, 1, 2, 3, 4],
    [4, 5, 6, 1, 2, 3],
    [3, 4, 5, 6, 1, 2],
    [2, 3, 4, 5, 6, 1],
    [1, 2, 3, 4, 5, 6]
]

idxs = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
order = {'r': 0, 'o': 5, 'y': 4, 'g': 3, 'b': 2, 'v': 1}

def calc_distance(program: str) -> int:
    total = 0
    current = idxs['r']
    for cmd in program:
        total += distances[current][idxs[cmd]]
        current = idxs[cmd]
    return total

def first_solution(filename: str) -> int:
    with open(filename, 'r') as file:
        program = file.read()

    return calc_distance(program)

def second_solution(filename: str) -> int:
    with open(filename, 'r') as file:
        program = file.read()

    program = sorted(program, key=lambda t: order[t])
    return calc_distance(program)


if __name__ == '__main__':
    print(first_solution('input1.txt'))
    print(second_solution('input1.txt'))