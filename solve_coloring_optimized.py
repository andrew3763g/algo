def generate_valid_rows(W, K):
    """
    Генерирует все валидные строки длины W,
    где нет K подряд белых клеток (нулей).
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


def check_vertical_constraint_fast(last_k_rows, K, W):
    """
    Быстрая проверка вертикальных ограничений для последних K строк.
    Использует битовые операции для ускорения.
    """
    for col in range(W):
        has_black = False
        for row_mask in last_k_rows:
            if row_mask & (1 << col):
                has_black = True
                break
        if not has_black:
            return False
    return True


def solve_rectangle_optimized(W, H, K):
    """
    Оптимизированное решение с мемоизацией и ранним отсечением.
    """
    total_cells = W * H
    limit = (total_cells + 2) // 3

    print(f"Solution for W={W}, H={H}, K={K}")
    print(f"Total cells: {total_cells}, Black limit: < {limit}")

    valid_rows = generate_valid_rows(W, K)
    print(f"Valid rows: {len(valid_rows)}")

    # Предвычисляем количество черных в каждой строке
    row_blacks = {row: bin(row).count('1') for row in valid_rows}

    # Фильтруем строки, которые точно не подойдут
    min_blacks_needed = (W + K - 1) // K
    max_blacks_allowed = limit // H

    filtered_rows = [r for r in valid_rows
                     if row_blacks[r] >= min_blacks_needed and row_blacks[r] <= max_blacks_allowed]

    print(f"Filtered rows (after bounds check): {len(filtered_rows)}")

    if not filtered_rows:
        print("No valid rows after filtering!")
        return 0

    solutions = []
    memo = {}

    def backtrack_memo(depth, last_rows, black_count):
        """
        Backtracking с мемоизацией состояний.
        """
        if depth == H:
            if black_count < limit:
                return 1
            return 0

        # Проверка минимального/максимального количества черных для оставшихся строк
        remaining_rows = H - depth
        min_remaining = remaining_rows * min_blacks_needed
        max_remaining = remaining_rows * max_blacks_allowed

        if black_count + min_remaining >= limit:
            return 0
        if black_count + max_remaining < limit // 3:
            return 0

        # Создаем ключ для мемоизации
        state_key = (depth, tuple(last_rows), black_count)
        if state_key in memo:
            return memo[state_key]

        count = 0
        for row_mask in filtered_rows:
            new_black = black_count + row_blacks[row_mask]

            if new_black >= limit:
                continue

            new_last_rows = last_rows + (row_mask,)
            if len(new_last_rows) > K:
                new_last_rows = new_last_rows[-K:]

            if len(new_last_rows) >= K:
                if not check_vertical_constraint_fast(new_last_rows, K, W):
                    continue

            count += backtrack_memo(depth + 1, new_last_rows, new_black)

            if depth == 0:
                print(f"Progress at depth 0: {len(last_rows)+1}/{len(filtered_rows)}, found: {count}")

        memo[state_key] = count
        return count

    print("Starting search...")
    total_solutions = backtrack_memo(0, (), 0)

    print(f"Solutions found: {total_solutions}")
    return total_solutions


if __name__ == "__main__":
    import time

    print("=" * 60)
    print("Test for (7, 5, 3)")
    print("=" * 60)
    start = time.time()
    count_7_5_3 = solve_rectangle_optimized(7, 5, 3)
    elapsed = time.time() - start
    print(f"Execution time: {elapsed:.2f} seconds")
    print()

    print("=" * 60)
    print("Final calculation for (9, 7, 5)")
    print("=" * 60)
    start = time.time()
    count_9_7_5 = solve_rectangle_optimized(9, 7, 5)
    elapsed = time.time() - start
    print(f"Execution time: {elapsed:.2f} seconds")
    print()

    print("=" * 60)
    print(f"ANSWER for (9, 7, 5): {count_9_7_5}")
    print("=" * 60)
