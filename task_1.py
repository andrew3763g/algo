# Python 3.9
import tracemalloc,time, sys


def main() -> None:
    a, b, x = map(int, sys.stdin.read().split())
    print(b * (x // a))

if __name__ == "__main__":
    tracemalloc.start()  # 1) стартуем раньше измеряемого кода
    t0 = time.perf_counter()
    main()
    cur, peak = tracemalloc.get_traced_memory()  # 2) читаем ПЕРЕД stop()
    t1 = time.perf_counter()
    tracemalloc.stop()  # 3) останавливаем после чтения

    print(f"{(t1 - t0) * 1000:.3f} ms", file=sys.stderr)
    print(f"peak = {peak} bytes", file=sys.stderr)