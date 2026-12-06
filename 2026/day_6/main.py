from collections import defaultdict

def first_solution(grid: dict[str, set[str]]):
    queue: list[str] = []
    dists: dict[str, int] = {}
    for node, neighbors in grid.items():
        if len(neighbors) == 2:
            queue.append(node)
            dists[node] = 0

    while queue:
        lamp = queue.pop(0)
 
        for next_lamp in grid[lamp]:
            if next_lamp not in dists:
                dists[next_lamp] = dists[lamp] + 1
                queue.append(next_lamp)

    return max(dists, key=dists.__getitem__)

def second_solution(grid: dict[str, set[str]]) -> str:
    def distances(start: str) -> dict[str, int]:
        queue: list[str] = [start]
        dists: dict[str, int] = {start: 0}

        while queue:
            lamp = queue.pop(0)

            for next_lamp in grid[lamp]:
                if next_lamp not in dists:
                    dists[next_lamp] = dists[lamp] + 1
                    queue.append(next_lamp)

        return dists

    corners = [node for node, neighbors in grid.items() if len(neighbors) == 2]

    a = corners[0]
    dists_a = distances(a)
    b = min((node for node in corners if node != a), key=dists_a.__getitem__)
    dists_b = distances(b)
    length = dists_a[b]

    coords: dict[str, tuple[int, int]] = {}
    for node in grid:
        x = (dists_a[node] - dists_b[node] + length) // 2
        y = dists_a[node] - x
        coords[node] = (x, y)

    anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):
                oriented: dict[str, tuple[int, int]] = {}
                for node, (x, y) in coords.items():
                    if swap:
                        x, y = y, x
                    oriented[node] = (sx * x, sy * y)

                offset_x = anchors['1'][0] - oriented['1'][0]
                offset_y = anchors['1'][1] - oriented['1'][1]
                if all((oriented[node][0] + offset_x, oriented[node][1] + offset_y) == target for node, target in anchors.items()):
                    x, y = oriented['2026']
                    return f'{x + offset_x},{y + offset_y}'

    return 'error'

if __name__ == '__main__':
    grid: dict[str, set[str]] = defaultdict(set[str])

    with open('input1.txt', 'r') as file:
        for line in file:
            a, xs = line.split('-')
            for x in xs.strip().split(','):
                grid[a].add(x)
                grid[x].add(a)

    print(first_solution(grid))
    print(second_solution(grid))