import sys, psutil, tracemalloc, time, os

tracemalloc.start()  # 1) стартуем раньше измеряемого кода
t0 = time.perf_counter()

rss_mib = psutil.Process(os.getpid()).memory_info().rss / (1024*1024)

a, b, c = map(int, sys.stdin.read().split())
s2 = a * b * c * (a + b + c)
print(s2, s2)

cur, peak = tracemalloc.get_traced_memory()  # 2) читаем ПЕРЕД stop()
t1 = time.perf_counter()
tracemalloc.stop()  # 3) останавливаем после чтения
print(f"{(t1 - t0) * 1000:.3f} ms", file=sys.stderr)
print(f"peak = {peak} bytes", file=sys.stderr)
print(f"RSS ≈ {rss_mib:.2f} MiB", file=sys.stderr)