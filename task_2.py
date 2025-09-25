import sys, psutil, tracemalloc, time, os

tracemalloc.start()  # 1) стартуем раньше измеряемого кода
t0 = time.perf_counter()

rss_mib = psutil.Process(os.getpid()).memory_info().rss / (1024*1024)

n_s, s = sys.stdin.read().split()
n = int(n_s)

ok = (n % 11 == 0) and all(s.startswith('79', i) for i in range(0, n, 11))
print(1 if ok else 0)

# data = sys.stdin.buffer.read().split()  # список из двух байтовых токенов
# n = int(data[0])
# s = data[1]  # bytes
#
# if n % 11 != 0:
#     print(0)
# else:
#     ok = True
#     SEVEN, NINE = ord('7'), ord('9')
#     for i in range(0, n, 11):
#         if s[i] != SEVEN or s[i + 1] != NINE:
#             ok = False
#             break
#     print(1 if ok else 0)

cur, peak = tracemalloc.get_traced_memory()  # 2) читаем ПЕРЕД stop()
t1 = time.perf_counter()
tracemalloc.stop()  # 3) останавливаем после чтения
print(f"{(t1 - t0) * 1000:.3f} ms", file=sys.stderr)
print(f"peak = {peak} bytes", file=sys.stderr)
print(f"RSS ≈ {rss_mib:.2f} MiB", file=sys.stderr)