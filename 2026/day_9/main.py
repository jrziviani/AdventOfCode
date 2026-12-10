from collections import deque

def _solve(grid: list[str], single_loop: bool) -> int:
    connections = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL', '#': ''}
    times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0}
    directions = [(-1, 0, 'U', 'D'), (1, 0, 'D', 'U'), (0, -1, 'L', 'R'), (0, 1, 'R', 'L')]
    
    candidates = {
        (r, c): set('|-F7LJ') if tile == '.' else {tile}
        for r, row in enumerate(grid) for c, tile in enumerate(row)
    }

    def propagate(board: dict[tuple[int, int], set[str]]) -> bool:
        queue = deque(board)
        while True:
            while queue:
                r, c = queue.popleft()
                remaining = board[r, c]
                for dr, dc, direction, opposite in directions:
                    neighbors = board.get((r + dr, c + dc), {'#'})
                    remaining = {
                        shape for shape in remaining
                        if any((direction in connections[shape])
                               == (opposite in connections[neighbor])
                               for neighbor in neighbors)
                    }

                if not remaining:
                    return False
                
                if remaining != board[r, c]:
                    board[r, c] = remaining
                    queue.extend((r + dr, c + dc) for dr, dc, _, _ in directions
                                 if (r + dr, c + dc) in board)
                    
            if not single_loop:
                return True

            forced = {
                (r, c): {
                    (r + dr, c + dc) for dr, dc, direction, _ in directions
                    if all(direction in connections[s] for s in shapes)
                }
                for (r, c), shapes in board.items() if shapes != {'#'}
            }

            components: dict[tuple[int, int], set[tuple[int, int]]] = {}
            for position in forced:
                if position in components:
                    continue
                component: set[tuple[int, int]] = set()
                pending = [position]
                while pending:
                    p = pending.pop()
                    if p not in component:
                        component.add(p)
                        pending.extend(forced[p] - component)

                if len(component) < len(forced) and all(len(forced[p]) == 2 for p in component):
                    return False
                
                components.update((p, component) for p in component)

            for (r, c), shapes in board.items():
                if len(shapes) == 1:
                    continue

                remaining = set()
                for shape in shapes:
                    a, b = [
                        (r + dr, c + dc) for dr, dc, direction, _ in directions
                        if direction in connections[shape]
                    ]

                    component = components[a]
                    if b not in component or (len(component) + ((r, c) not in component) == len(forced)):
                        remaining.add(shape)

                if not remaining:
                    return False
                
                if remaining != shapes:
                    board[r, c] = remaining
                    queue.extend((r + dr, c + dc) for dr, dc, _, _ in directions
                                 if (r + dr, c + dc) in board)
                    
            if not queue:
                return True

    stack = [candidates]
    while stack:
        candidates = stack.pop()
        if not propagate(candidates):
            continue

        if single_loop:
            traces = {p for p, shapes in candidates.items() if shapes != {'#'}}
            if not traces:
                continue

            visited = set()
            queue = [next(iter(traces))]
            while queue:
                r, c = queue.pop()
                if (r, c) in visited:
                    continue
                visited.add((r, c))
                queue.extend(
                    (r + dr, c + dc) for dr, dc, direction, _ in directions
                    if any(direction in connections[s] for s in candidates[r, c])
                    and (r + dr, c + dc) not in visited
                )

            if visited != traces:
                continue

            position = min((p for p in traces if len(candidates[p]) > 1), key=lambda p: len(candidates[p]), default=None)
            if position is not None:
                stack.extend(candidates | {position: {shape}}
                             for shape in sorted(candidates[position]))
                continue

        return sum(
            times[next(iter(shapes))] * (1 + r + 1000 * c)
            for (r, c), shapes in candidates.items() if len(shapes) == 1
        )
    
    raise ValueError('Hmm :-(')


def first_solution(grid: list[str]) -> int:
    return _solve(grid, single_loop=False)


def second_solution(grid: list[str]) -> int:
    return _solve(grid, single_loop=True)

if __name__ == '__main__':
    grid: list[str] = []
    with open('input1.txt', 'r') as file:
        grid = [r.strip() for r in file.readlines()]

    print(first_solution(grid))
    print(second_solution(grid))