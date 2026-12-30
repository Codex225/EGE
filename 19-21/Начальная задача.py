#x текущее количество камней в куче
# n сколько сыграно ходов
def f(x, n):
    if x >= 165 or n > 2:
        return n == 2
    h = [f(x + 1, n + 1), f(x * 2, n + 1)]
    print(h)
    if n %  2 == 0:
        return all(h) #ходит П
    return any(h) #ходит В

for x in range(82, 83):
    if f(x, 0):
        print(x)
        break
# print([s for s in range(1, 165) if f(s, 0)])

