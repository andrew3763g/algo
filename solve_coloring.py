def generate_valid_rows(W, K):
    """
    Генерирует все валидные строки длины W,
    где нет K подряд белых клеток (нулей).
    Возвращает список битовых масок.
    """
    valid_rows = []

    for mask in range(1 << W):
        is_valid = True
        consecutive_whites = 0

        for col in range(W):
            if mask & (1 << col):
                consecutive_whites = 0
            else:
                consecutive_whites += 1
                if consecutive_whites >= K:
                    is_valid = False
                    break

        if is_valid:
            valid_rows.append(mask)

    return valid_rows


def check_new_vertical_windows(grid, K, W, depth):
    """
    Проверяет только вертикальные окна, которые заканчиваются на строке depth.
    Это намного эффективнее, чем проверять все окна.
    """
    if depth < K - 1:
        return True

    start_row = depth - K + 1

    for col in range(W):
        has_black = False
        for row in range(start_row, depth + 1):
            if grid[row] & (1 << col):
                has_black = True
                break

        if not has_black:
            return False

    return True


def count_black_cells(grid, W):
    """
    Подсчитывает общее количество черных клеток в сетке.
    """
    total = 0
    for row_mask in grid:
        total += bin(row_mask).count('1')
    return total


def backtrack(depth, current_grid, black_count, W, H, K, limit, valid_rows, solutions, progress_info):
    """
    Рекурсивный backtracking для построения всех валидных раскрасок.
    """
    if depth == H:
        if black_count < limit:
            solutions.append(current_grid[:])
        return

    if depth == 0:
        progress_info['total_at_depth_0'] = len(valid_rows)
        progress_info['processed_at_depth_0'] = 0

    for row_mask in valid_rows:
        if depth == 0:
            progress_info['processed_at_depth_0'] += 1
            print(f"Progress: {progress_info['processed_at_depth_0']}/{progress_info['total_at_depth_0']} at depth 0, solutions found: {len(solutions)}")

        row_black = bin(row_mask).count('1')
        new_black = black_count + row_black

        if new_black >= limit:
            continue

        current_grid.append(row_mask)

        if not check_new_vertical_windows(current_grid, K, W, depth):
            current_grid.pop()
            continue

        backtrack(depth + 1, current_grid, new_black, W, H, K, limit, valid_rows, solutions, progress_info)
        current_grid.pop()


def print_solution(grid, W, H, use_cyrillic=False):
    """
    Печатает раскраску в формате ASCII.
    'ч' - черная клетка, '.' - белая клетка.
    """
    for row_mask in grid:
        row_str = ""
        for col in range(W):
            if row_mask & (1 << col):
                if use_cyrillic:
                    try:
                        print("\u0447", end="")
                    except:
                        print("X", end="")
                else:
                    print("X", end="")
            else:
                print(".", end="")
        print()


def solve_rectangle(W, H, K):
    """
    Решает задачу о раскраске прямоугольника W×H.
    """
    total_cells = W * H
    limit = (total_cells + 2) // 3

    print(f"Solution for parameters W={W}, H={H}, K={K}")
    print(f"Total cells: {total_cells}")
    print(f"Max black cells (< 1/3): {total_cells / 3:.2f}")
    print(f"Black cells limit: < {limit}")
    print()

    valid_rows = generate_valid_rows(W, K)
    print(f"Valid rows count: {len(valid_rows)}")
    print(f"Example valid rows (first 5):")
    for i, row in enumerate(valid_rows[:5]):
        row_str = ""
        for col in range(W):
            if row & (1 << col):
                row_str += "X"
            else:
                row_str += "."
        blacks = bin(row).count('1')
        print(f"  {row_str} (blacks: {blacks})")
    print()

    solutions = []
    progress_info = {}
    print("Starting backtracking search...")
    backtrack(0, [], 0, W, H, K, limit, valid_rows, solutions, progress_info)
    print("Backtracking complete!")

    print(f"Solutions found: {len(solutions)}")
    print()

    if len(solutions) <= 10:
        for i, solution in enumerate(solutions):
            print_solution(solution, W, H)
            if i < len(solutions) - 1:
                print()
    else:
        print("(Too many solutions to print all)")
        print()
        print("First solution:")
        if solutions:
            print_solution(solutions[0], W, H)
        print()

    return len(solutions)


if __name__ == "__main__":
    import time

    print("=" * 60)
    print("Test for (7, 5, 3)")
    print("=" * 60)
    start = time.time()
    count_7_5_3 = solve_rectangle(7, 5, 3)
    elapsed = time.time() - start
    print(f"Execution time: {elapsed:.2f} seconds")
    print()

    print("=" * 60)
    print("Final calculation for (9, 7, 5)")
    print("=" * 60)
    start = time.time()
    count_9_7_5 = solve_rectangle(9, 7, 5)
    elapsed = time.time() - start
    print(f"Execution time: {elapsed:.2f} seconds")
    print()

    print("=" * 60)
    print(f"ANSWER for (9, 7, 5): {count_9_7_5}")
    print("=" * 60)
