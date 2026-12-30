'''
8. Файл 24-d8.txt состоит из символов U, V, W, X.
Найдите длину самой длинной цепочки,
где нет подстроки UV и нет подстроки UX.
'''

s = open("24-d8.txt", "r").read().strip()

k = maxlen = 1
for i in range(len(s) - 1):
    if not (s[i] + s[i + 1] == "UV" or s[i] + s[i + 1] == "UX"):
        k += 1
        maxlen = max(maxlen, k)
    else:
        k = 1
print(maxlen)

s = s.replace("UV", "U V").replace("UX", "U X")
print(max(map(len, s.split())))
