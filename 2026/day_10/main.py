from collections import deque
from concurrent.futures import ProcessPoolExecutor
from heapq import heappop, heappush

def parse_grids(text: str) -> list[list[str]]:
    grids: list[list[str]] = []
    grid: list[str] = []
    for line in text.splitlines():
        row = line.strip()
        if row:
            grid.append(row)
        elif grid:
            grids.append(grid)
            grid = []
    if grid:
        grids.append(grid)
    return grids

def first_solution(grid: list[str]) -> int:
    nrows = len(grid)
    ncols = len(grid[0])
    robots = [(r, c) for r in range(nrows) for c in range(ncols) if grid[r][c] == '@']

    def bfs(start_r: int, start_c: int) -> int:
        visited = {(start_r, start_c)}
        nodes = deque([(start_r, start_c, 0)])
        while nodes:
            r, c, dist = nodes.popleft()

            if grid[r][c] == 'S':
                return dist

            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if not (0 <= nr < len(grid) and 0 <= nc < len(grid[nr])):
                    continue

                if grid[nr][nc] == '#' or (nr, nc) in visited:
                    continue
                
                visited.add((nr, nc))
                nodes.append((nr, nc, dist + 1))

        return -1

    return sum([bfs(r, c) for r, c in robots])

def second_solution(grid: list[str]) -> int:
    nrows = len(grid)
    ncols = len(grid[0])

    cells = [(r, c) for r in range(nrows) for c in range(ncols) if grid[r][c] != '#']
    cell_ids = {cell: i for i, cell in enumerate(cells)}
    robots = tuple(i for i, (r, c) in enumerate(cells) if grid[r][c] == '@')
    shelters = {i for i, (r, c) in enumerate(cells) if grid[r][c] == 'S'}
    moves = [
        tuple(cell_ids.get((r + dr, c + dc), i) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        for i, (r, c) in enumerate(cells)
    ]

    distances = {cell: 0 for cell in shelters}
    nodes = deque(shelters)
    while nodes:
        cell = nodes.popleft()
        for neighbor in moves[cell]:
            if neighbor not in distances:
                distances[neighbor] = distances[cell] + 1
                nodes.append(neighbor)
   
    pending = [(max(distances[robot] for robot in robots), 0, robots)]
    best = {robots: 0}
    while pending:
        _, steps, state = heappop(pending)
        if steps != best[state]:
            continue

        if all(robot in shelters for robot in state):
            return steps

        for direction in range(4):
            next_state = tuple(moves[robot][direction] for robot in state)
            next_steps = steps + 1
            if next_state in best and best[next_state] <= next_steps:
                continue

            best[next_state] = next_steps
            remaining = max(distances[robot] for robot in next_state)
            heappush(pending, (next_steps + remaining, next_steps, next_state))

    return -1

if __name__ == '__main__':
    with open('input1.txt') as file:
        grids = parse_grids(file.read())

    with ProcessPoolExecutor() as executor:
        total = 1
        for distances in executor.map(first_solution, grids):
            total *= distances
        print(f'Part 1: {total}')

        total = 1
        for region, instructions in enumerate(executor.map(second_solution, grids), start=1):
            total *= instructions

        print(f'Part 2: {total}')

