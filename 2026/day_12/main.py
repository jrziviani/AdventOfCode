import re
from functools import cache
from heapq import heappop, heappush

Position = tuple[int, int]
Graph = dict[Position, dict[Position, int]]
Rooms = dict[str, tuple[list[str], list[str]]]

def parse_rooms(text: str) -> Rooms:
    rooms: Rooms = {}
    blocks = re.split(r'Room "(.)":', text)[1:]
    for name, diagrams in zip(blocks[::2], blocks[1::2]):
        rows = [line.strip() for line in diagrams.splitlines() if line.strip()]
        if not rows:
            raise ValueError(f'Missing diagrams for room "{name}"')

        size = len(rows[0])
        recursive, mundane = rows[:size], rows[size:]
        if (
            len(recursive) != size
            or any(len(row) != size for row in recursive)
            or not mundane
            or any(len(row) != len(mundane) for row in mundane)
            or any(cell not in '.#' for row in mundane for cell in row)
        ):
            raise ValueError(f'Invalid diagrams for room "{name}"')

        rooms[name] = recursive, mundane
    if not rooms:
        raise ValueError('No room definitions found')
    return rooms

def connect(graph: Graph, start: Position, end: Position, distance: int) -> None:
    neighbors = graph.setdefault(start, {})
    neighbors[end] = min(neighbors.get(end, distance), distance)
    neighbors = graph.setdefault(end, {})
    neighbors[start] = min(neighbors.get(start, distance), distance)

def boundary_distances(graph: Graph, size: int) -> Graph:
    boundary = {
        (r, c) for r, c in graph
        if r in (0, size - 1) or c in (0, size - 1)
    }
    result: Graph = {}
    for start in boundary:
        distances = {start: 0}
        pending = [(0, start)]
        while pending:
            distance, position = heappop(pending)
            if distance != distances[position]:
                continue

            if position in boundary and position != start:
                connect(result, start, position, distance)

            for neighbor, steps in graph[position].items():
                next_distance = distance + steps
                if neighbor in distances and distances[neighbor] <= next_distance:
                    continue

                distances[neighbor] = next_distance
                heappush(pending, (next_distance, neighbor))

        if start[0] in (0, size - 1) and start[1] in (0, size - 1):
            result.setdefault(start, {})

    return result

def first_solution(rooms: Rooms, expansions: int = 8) -> int:
    if expansions < 0:
        raise ValueError('The number of expansions cannot be negative')

    @cache
    def expand(name: str, depth: int) -> tuple[int, Graph]:
        recursive, mundane = rooms[name]
        graph: Graph = {}
        if depth == 0:
            size = len(mundane)
            for r, row in enumerate(mundane):
                for c, cell in enumerate(row):
                    if cell != '.':
                        continue

                    graph.setdefault((r, c), {})
                    for nr, nc in ((r + 1, c), (r, c + 1)):
                        if nr < size and nc < size and mundane[nr][nc] == '.':
                            connect(graph, (r, c), (nr, nc), 1)
        else:
            child_size, _ = expand(recursive[0][0], depth - 1)
            size = len(recursive) * child_size
            for r, row in enumerate(recursive):
                for c, child in enumerate(row):
                    current_size, child_graph = expand(child, depth - 1)
                    if current_size != child_size:
                        raise ValueError('Rooms at the same depth must have equal sizes')

                    for (sr, sc), neighbors in child_graph.items():
                        start = (r * child_size + sr, c * child_size + sc)
                        graph.setdefault(start, {})
                        for (er, ec), distance in neighbors.items():
                            end = (r * child_size + er, c * child_size + ec)
                            connect(graph, start, end, distance)

            for r, c in graph:
                for neighbor in ((r + 1, c), (r, c + 1)):
                    if neighbor in graph:
                        connect(graph, (r, c), neighbor, 1)

        return size, boundary_distances(graph, size)

    size, graph = expand('T', expansions + 1)
    distances = [
        distance
        for (_, c), neighbors in graph.items() if c == 0
        for (_, nc), distance in neighbors.items() if nc == size - 1
    ]
    if not distances:
        raise ValueError('No path connects the left and right sides')
    return min(distances)

if __name__ == '__main__':
    with open('input1.txt') as file:
        rooms = parse_rooms(file.read())

    print(first_solution(rooms))
