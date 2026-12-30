'''
4. Файл 24-d4.txt состоит из символов R, S, T.
Найдите максимальную длину цепочки, в которой
любые два соседних символа различны.
'''

import time

start_time = time.time()

w = open("24-d4.txt").read().strip()
maxlen = k = 1
for i in range(len(w) - 1):
    if w[i] != w[i + 1]:
        k = k + 1
        maxlen = max(maxlen, k)
    else:
        k = 1
print(maxlen)
end_time = time.time()
execution_time = end_time - start_time
print(f"Время выполнения: {execution_time:.6f} секунд")

for d in set(w):
    w = w.replace(d + d, d + " " + d)
print(max(map(len, w.split())))

end_time = time.time()
execution_time = end_time - start_time
print(f"Время выполнения: {execution_time:.6f} секунд")