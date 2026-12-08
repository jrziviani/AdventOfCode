from functools import cache, reduce
from math import gcd

def calculate_middle(coord_a: tuple[int, int], coord_b: tuple[int, int]) -> tuple[int, int]:
    ax, ay = coord_a
    bx, by = coord_b

    max_x, min_x = (ax, bx) if ax >= bx else (bx, ax)
    max_y, min_y = (ay, by) if ay >= by else (by, ay)

    return (min_x + ((max_x - min_x) // 2), min_y + ((max_y - min_y) // 2))

def first_solution(instructions: dict[str, list[str]]) -> str:
    @cache
    def resolve(name: str) -> tuple[int, int]:
        match instructions[name]:
            case ['at', coordinates]:
                x, y = map(int, coordinates.split(','))
                return x, y
            case [offset, 'from', reference]:
                x, y = resolve(reference)
                dx, dy = map(int, offset.split(','))
                return x + dx, y + dy
            case ['between', reference_a, 'and', reference_b]:
                return calculate_middle(resolve(reference_a), resolve(reference_b))

    x, y = resolve('SHOVEL')
    return f'{x},{y}'

def second_solution(instructions: list[tuple[str, list[str]]]) -> str:
    equations: dict[str, tuple[dict[str, int], int, int]] = {}

    for name, instruction in instructions:
        match instruction:
            case ['at', coordinates]:
                terms = [(name, 1)]
                x, y = map(int, coordinates.split(','))
            case [offset, 'from', reference]:
                terms = [(name, 1), (reference, -1)]
                x, y = map(int, offset.split(','))
            case ['between', reference_a, 'and', reference_b]:
                terms = [(name, 2), (reference_a, -1), (reference_b, -1)]
                x = y = 0

        # recursive solution got stuck here, gaussian elimination is necessary to solve system of equations.
        # for the future me: https://medium.com/@rajkiranvs/solving-linear-equations-the-gaussian-way-with-python-f102c4abea38
        coefficients: dict[str, int] = {}
        for location, coefficient in terms:
            coefficients[location] = coefficients.get(location, 0) + coefficient
        coefficients = {location: value for location, value in coefficients.items() if value}

        while coefficients:
            pivot = min(coefficients, key=lambda location: (location == 'X', location))
            if pivot not in equations:
                equations[pivot] = coefficients, x, y
                break

            other, other_x, other_y = equations[pivot]
            scale, other_scale = other[pivot], coefficients[pivot]
            common = gcd(scale, other_scale)
            scale //= common
            other_scale //= common

            coefficients = {
                location: scale * coefficients.get(location, 0) - other_scale * other.get(location, 0)
                for location in coefficients.keys() | other.keys()
            }
            coefficients = {location: value for location, value in coefficients.items() if value}
            x, y = scale * x - other_scale * other_x, scale * y - other_scale * other_y

            common = reduce(gcd, (*coefficients.values(), x, y))
            if common:
                coefficients = {location: value // common for location, value in coefficients.items()}
                x //= common
                y //= common

    coefficients, x, y = equations['X']
    x, _ = divmod(x, coefficients['X'])
    y, _ = divmod(y, coefficients['X'])
    return f'{x},{y}'

if __name__ == '__main__':
    instructions: list[tuple[str, list[str]]] = []
    with open('input1.txt', 'r') as file:
        for line in file:
            name, instruction = line.strip().split(' is ', 1)
            instructions.append((name, instruction.split()))

    print(first_solution(dict(instructions)))
    print(second_solution(instructions))
