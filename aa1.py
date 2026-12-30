d = {"b" : 3, "a": 1, "c" : 2}
sd = dict(sorted(d.items()))
print(sd)

sd2 = dict(sorted(d.items(), key=lambda item: item[1]))
print(sd2)