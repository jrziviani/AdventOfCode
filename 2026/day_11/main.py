import re
from functools import reduce
from operator import add, gt, lt

RE_ADD = r'acc = acc \+ (?P<imm>-?[0-9]+)(?P<hasif> if acc (?P<op>[<>]) (?P<comp>-?[0-9]+))?'
RE_SUB = r'acc = (?P<imm>-?[0-9]+) - acc(?P<hasif> if acc (?P<op>[<>]) (?P<comp>-?[0-9]+))?'

OPERATIONS = (
    (RE_ADD, add),
    (RE_SUB, lambda acc, imm: imm - acc),
)
COMPARISONS = {'>': gt, '<': lt}

def execute(acc: int, cmd: str) -> int:
    for pattern, operation in OPERATIONS:
        if match := re.match(pattern, cmd):
            imm = int(match['imm'])

            if match['hasif'] and not COMPARISONS[match['op']](acc, int(match['comp'])):
                return acc

            return operation(acc, imm)

    return acc

def first_solution(program: list[str]) -> int:
    return reduce(execute, program, 2026)

def reverse_execute(intervals: list[tuple[int, int]], cmd: str) -> list[tuple[int, int]]:
    for pattern, _ in OPERATIONS:
        if not (match := re.match(pattern, cmd)):
            continue

        imm = int(match['imm'])
        candidates: list[tuple[int, int]] = []
        for low, high in intervals:
            start, end = (
                (low - imm, high - imm)
                if pattern == RE_ADD else (imm - high, imm - low)
            )
            if not match['hasif']:
                candidates.append((start, end))
            else:
                comp = int(match['comp'])
                if match['op'] == '>':
                    candidates.extend((
                        (max(start, comp + 1), end),
                        (low, min(high, comp)),
                    ))
                else:
                    candidates.extend((
                        (start, min(end, comp - 1)),
                        (max(low, comp), high),
                    ))

        # print(candidates)
        merged: list[tuple[int, int]] = []
        for low, high in sorted(candidates):
            if low > high:
                continue
            if merged and low <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], high))
            else:
                merged.append((low, high))
        return merged

    return intervals

def second_solution(program: list[str]) -> int:
    intervals = reduce(reverse_execute, reversed(program), [(2026, 2026)])
    return sum(high - low + 1 for low, high in intervals)

if __name__ == '__main__':
    program: list[str] = []

    with open('input1.txt') as file:
        program = [l.strip() for l in file.readlines()]

    print(first_solution(program))
    print(second_solution(program))