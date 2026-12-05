import re

def process(buttons: list[str], result: int = 0) -> int:
    for button in buttons:
        if button.isdigit():
            tmp = 10 * result + int(button)
            result = tmp if tmp < 10000 else result

        elif button.startswith('/'):
            result //= int(button[1:])

        elif button.startswith('*'):
            tmp = result * int(button[1:])
            result = tmp if tmp < 10000 else result

        elif button == 'oct':
            tmp = int(format(result, 'o'))
            result = tmp if tmp < 10000 else result

        elif button == 'bksp':
            result //= 10

        elif button.find('->'):
            a, b = button.split('->')
            tmp = str(result).replace(a, b)
            result = int(tmp)      

    return result

def first_solution(buttons: list[str]) -> int:
    def dfs(pressed_buttons: list[str]):
        value = process(pressed_buttons)
        if value not in results:
            results.add(value)

        if len(pressed_buttons) == 3:
            return

        for button in buttons:
            dfs(pressed_buttons + [button])

    results = set()
    dfs([])

    return sum(results)

def second_solution(buttons: list[str]) -> int:
    visited = {0}
    pending = [0]

    while pending:
        value = pending.pop()

        for button in buttons:
            next_value = process([button], value)

            if next_value not in visited:
                visited.add(next_value)
                pending.append(next_value)

    return sum(visited)

if __name__ == '__main__':
    with open('input1.txt', 'r') as file:
        input = file.read().strip()
    
    buttons = re.findall(r'\[(.*?)\]', input)

    print(first_solution(buttons))
    print(second_solution(buttons))
    