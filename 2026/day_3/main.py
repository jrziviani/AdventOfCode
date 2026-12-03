def read_table(filename: str) -> list[str]:
    table: list[str] = []
    with open(filename) as file:
        for line in file:
            table.append(line.strip())

    return table

def count_squares(table: list[str]) -> int:
    rows = len(table)
    cols = len(table[0])

    points = [
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if table[r][c] == '#'
    ]

    point_set = set(points)
    count = 0

    for i, a in enumerate(points):
        for j in range(i + 1, len(points)):
            b = points[j]

            height = b[0] - a[0]
            width = b[1] - a[1]

            if height <= 0 or width <= 0 or height != width:
                continue

            c = (a[0], b[1])
            d = (b[0], a[1])

            if c in point_set and d in point_set:
                count += 1

    return count

def count_squares_r(table: list[str]) -> int:
    rows = len(table)
    cols = len(table[0])

    points = [
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if table[r][c] == '#'
    ]

    point_set = set(points)
    count = 0

    def canonical(v: tuple[int, int]) -> tuple[int, int]:
        dr, dc = v
        if dr < 0 or (dr == 0 and dc < 0):
            return (-dr, -dc)
        return v

    for i, a in enumerate(points):
        for b in points[i + 1:]:
            dr = b[0] - a[0]
            dc = b[1] - a[1]

            perpendicular = (-dc, dr)

            if canonical((dr, dc)) >= canonical(perpendicular):
                continue

            for sign in (1, -1):
                c = (
                    a[0] + sign * perpendicular[0],
                    a[1] + sign * perpendicular[1]
                )
                d = (
                    b[0] + sign * perpendicular[0],
                    b[1] + sign * perpendicular[1]
                )

                if c in point_set and d in point_set:
                    if a == min(a, b, c, d):
                        count += 1

    return count

def first_solution(filename: str) -> int:
    return count_squares(read_table(filename))

def second_solution(filename: str) -> int:
    return count_squares_r(read_table(filename))

if __name__ == '__main__':
    print(first_solution('input1.txt'))
    print(second_solution('input1.txt'))