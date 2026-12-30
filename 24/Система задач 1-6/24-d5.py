'''
5. Файл 24-d5.txt состоит из символов L, M, N, O.
Найдите максимальную длину цепочки, в которой символы
идут в неубывающем алфавитном порядке.
'''


w = open("24-d5.txt").read().strip()
k= maxlen = 1

for i in range(1, len(w)):
    if w[i] <= w[i - 1]:
        k = k + 1
        maxlen = max(maxlen, k)
    else:
        k = 0
print(maxlen)

for x in "LMNO":
    for y in "LMNO":
        if x > y:
            w = w.replace(x+y, x + " " + y)
print(max(map(len, w.split())))