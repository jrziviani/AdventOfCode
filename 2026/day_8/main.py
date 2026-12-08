from math import isqrt

def first_solution(seed: str, start: int, length: int):
    tmp = seed
    i = 0
    while len(tmp) <= start + length:
        tmp += tmp[i : 2 * i + 1][::-1]
        i += 1

    # assert('abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc' == tmp)
    return tmp[start - 1 : start + length - 1]

def second_solution(seed: str, start: int, length: int):
    result = []
    for p in range(start - 1, start + length - 1):
        while p >= len(seed):
            i = (isqrt(8 * (p - len(seed)) + 1) - 1) // 2
            before = len(seed) + i * (i + 1) // 2
            p = 2 * i - (p - before)
        result.append(seed[p])

    return ''.join(result)

if __name__ == '__main__':
    with open('input1.txt') as file:
        lines = [l.split(':')[1].strip() for l in file.readlines()]

    seed, start, length = lines
    print(first_solution(seed, int(start), int(length)))
    print(second_solution(seed, 100000000000000 + int(start), int(length)))