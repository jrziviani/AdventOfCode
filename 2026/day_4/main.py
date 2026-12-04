

def first_solution(filename: str) -> int:
    def dfs(code: str, pattern: list[str]) -> str:
        strpattern = ''.join(pattern)
        lenpat = len(pattern)

        if not code:
            return strpattern

        if lenpat > 0:
            valid = True
            for i, color in enumerate(code):
                if color != '?' and color != pattern[i % lenpat]:
                    valid = False
                    break
                
            if valid:
                return strpattern

        if code[0] == '?':
            return min((dfs(color + code[1:], pattern) for color in 'roygbv'), key=len)

        return dfs(code[1:], pattern + [code[0]])

    total = 0
    with open(filename, 'r') as file:
        for code in file:
            sqi = dfs(code.strip(), [])
            # print(f'{sqi}, len: {len(sqi)}')
            total += len(sqi)

    return total


def second_solution(filename: str) -> int:
    total = 0
    with open(filename, 'r') as file:
        line = file.read().strip().replace('\n', '')
        code = line.strip()
        for length in range(1, len(code) + 1):
            pattern = ['?'] * length
            valid = True
            for i, color in enumerate(code):
                if color == '?':
                    continue

                position = i % length
                if pattern[position] != '?' and pattern[position] != color:
                    valid = False
                    break

                pattern[position] = color

            if valid:
                total += length
                break

    return total


if __name__ == '__main__':
    print(first_solution('input1.txt'))
    print(second_solution('input1.txt'))