'''6. Файл 24-d6.txt состоит из цифр 0–9.
Найдите максимальную длину цепочки цифр,
расположенных в строго возрастающем порядке.'''

s = open("24-d6").read().strip()

# k = maxlen = 1
# for i in range(len(s) - 1):
#     if s[i + 1] > s[i]:
#         #print(s[i], s[i + 1])
#         k += 1
#         maxlen = max(maxlen, k)
#     else:
#         k = 1
# print(maxlen)

for x in "0123456789":
    for y in "0123456789":
        if x >= y:
            #print(x, y)
            s = s.replace(x + y, x + " " + y)
print(max(map(len, s.split())))

# for x in '0123456789':
#   for y in '0123456789':
#     if x <= y: # обратное условие
#         print(x + y)
#         s = s.replace(x+y, x+' '+y)
# print(max(map(len, s.split())))

# k = m = 0
# for x, y in zip(s, s[1:]):
#     if x < y: # условие возрастания
#         k += 1
#         m = max(m, k)
#     else:
#         k = 0
# print(m + 1) # помним, что m+1
#
# for x in range(10):
#   for y in range(0,x+1): # заложили условие в перебор
#     s = s.replace(f'{x}{y}', f'{x} {y}')
# print(max(map(len, s.split())))