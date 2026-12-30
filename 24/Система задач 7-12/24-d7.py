'''
7. Файл 24-d7.txt состоит из заглавных букв латинского алфавита.
Найдите длину самой длинной цепочки, в которой нет
 двух соседних букв из множества {Q, R, S}.
'''

s = open("24-d7.txt", "r").read().strip()
k = maxlen = 1
for i in range(len(s) - 1  ):


    if not (s[i] in "QRS" and s[i + 1] in "QRS"):
        k += 1
        maxlen = max(maxlen, k)
    else:
        k = 1
print(maxlen)

for x in "QRS":
    for y in "QRS":
        s = s.replace(x + y, x + " " + y)
print(max(map(len, s.split())))