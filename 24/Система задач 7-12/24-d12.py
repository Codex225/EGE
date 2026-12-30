'''
12. Файл 24-d12.txt состоит из букв X, Y, Z.
Найдите максимальную длину цепочки, в которой нет подстроки XYYZ.
'''

s = open("24-d12.txt").read().strip()

maxlen = 0
w = ""
for i in range(len(s)):
    if "XYYZ" not in w:
        w = w + s[i]

        maxlen = max(maxlen, len(w))
    else:
        w = ""
print(maxlen)

s = open('24-d12.txt').readline().strip()

k = m = 0
for i in range(len(s)-3):
  if s[i:i+4] != 'XYYZ':
    k += 1
    m = max(m,k)
  else:
    k = 0
print(m+3) # мы уже четвёрки обрабатываем!

s = s.replace('XYYZ','XYY YYZ')
print(max(map(len,s.split())))