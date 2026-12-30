'''11. Файл 24-d11.txt содержит строчные и заглавные буквы, а также цифры.
Найдите самую длинную
непрерывную подпоследовательность,
убывающую по кодам ASCII. Если таких несколько, укажите первую.'''

s = open("24-d11.txt").read().strip()

w = s[0]
res = []
for i in range(len(s) - 1):
    if ord(s[i + 1]) < ord(s[i]):
        w = w + s[i + 1]
        res.append(w)
    else:

        w = s[i + 1]
maxlen =(max(len(x) for x in res))
for x in res:
    if len(x) == maxlen:
        print(x)
        break