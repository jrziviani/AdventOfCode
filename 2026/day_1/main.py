from collections import defaultdict

def base(filename: str) -> list[tuple[int, int]]:
    counter = defaultdict(int)
    with open(filename, 'r') as file:
        for line in file:
            counter[int(line)] += 1

    return sorted([(v, k) for k, v in counter.items()])

def first_solution(filename: str) -> int:
    tpls = base(filename)

    result = 1
    for _, id in tpls[-3:]:
        result *= id

    return result

def second_solution(filename: str) -> int:
    tpls = base(filename)

    result = 1
    for _, id in tpls[:3]:
        result *= id

    return result

if __name__ == '__main__':
    print(first_solution('input1.txt'))
    print(second_solution('input1.txt'))